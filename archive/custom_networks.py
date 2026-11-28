import torch
import torch.nn as nn
from stable_baselines3.common.torch_layers import BaseFeaturesExtractor


class GatedResidualBlock(nn.Module):
    """
    A Gated Residual Block (similar to Gated Residual Networks in TFT).
    Provides non-linear processing with Swish (SiLU), LayerNorm, and a gating mechanism.

    v1.4 fix: Explicitly handles both 2D [batch, features] and 3D [batch, seq, features]
    inputs by reshaping before linear layers and restoring shape after.
    This prevents ambiguous LayerNorm behavior on 3D inputs in frame-stacked scenarios.
    """
    def __init__(self, input_dim, hidden_dim, dropout=0.2):
        super().__init__()
        self.fc1 = nn.Linear(input_dim, hidden_dim)
        self.elu = nn.SiLU()
        self.fc2 = nn.Linear(hidden_dim, hidden_dim)
        self.dropout = nn.Dropout(dropout)

        # GLU (Gated Linear Unit) mapping
        self.gate = nn.Linear(hidden_dim, hidden_dim * 2)

        # Skip connection projection if dimensions don't match
        if input_dim != hidden_dim:
            self.skip_proj = nn.Linear(input_dim, hidden_dim)
        else:
            self.skip_proj = nn.Identity()

        self.layer_norm = nn.LayerNorm(hidden_dim)

    def forward(self, x):
        # LOW-2 FIX: Removed redundant 3D reshaping. nn.Linear and nn.LayerNorm both
        # natively operate on the last dimension of N-dimensional tensors, so manually
        # collapsing [batch, seq, feat] → [batch*seq, feat] and restoring is unnecessary
        # boilerplate that added confusion without any functional benefit.
        residual = self.skip_proj(x)

        out = self.fc1(x)
        out = self.elu(out)
        out = self.fc2(out)
        out = self.dropout(out)

        # Gating
        gate_out = self.gate(out)
        gate_val, gate_sig = gate_out.chunk(2, dim=-1)
        out = gate_val * torch.sigmoid(gate_sig)

        return self.layer_norm(out + residual)


class Time2Vec(nn.Module):
    """
    Time2Vec cyclical embedding for time features.
    v1.4 fix: Corrected parameter shapes from (in_features, out_features)
    to explicit 4D form that avoids silent broadcasting errors.
    Original bug: w0/b0 shape (in_features, 1) and w/b shape (in_features, out-1)
    caused ambiguous broadcasting when tau was unsqueezed to 4D. PyTorch broadcast
    silently produced wrong per-feature results instead of failing.
    Fix: Use (1, 1, in_features, 1) and (1, 1, in_features, out-1) — explicit
    shapes that broadcast correctly over [batch, seq, in_features] inputs.
    """
    def __init__(self, in_features, out_features):
        super().__init__()
        self.in_features = in_features
        self.out_features = out_features

        # Linear non-periodic component: one scalar weight and bias per time feature
        # Shape: (1, 1, in_features, 1) — broadcasts cleanly over [B, S, F, 1]
        self.w0 = nn.Parameter(torch.randn(1, 1, in_features, 1))
        self.b0 = nn.Parameter(torch.zeros(1, 1, in_features, 1))

        # Periodic component (sine): out_features-1 frequencies per time feature
        # Shape: (1, 1, in_features, out_features-1)
        self.w = nn.Parameter(torch.randn(1, 1, in_features, out_features - 1) * 0.1)
        self.b = nn.Parameter(torch.zeros(1, 1, in_features, out_features - 1))

    def forward(self, tau):
        """
        Args:
            tau: [batch, in_features] or [batch, seq, in_features]
        Returns:
            [batch, in_features * out_features] or [batch, seq, in_features * out_features]
        """
        # v1.4 fix: save original batch size BEFORE unsqueeze so reshape is correct
        original_batch = tau.shape[0]
        is_2d = tau.dim() == 2

        if is_2d:
            tau = tau.unsqueeze(1)  # [batch, 1, in_features]

        seq_len = tau.shape[1]

        # Expand to 4D for matmul: [batch, seq, in_features, 1]
        tau_4d = tau.unsqueeze(-1)

        # Linear term: [batch, seq, in_features, 1]
        v1 = tau_4d * self.w0 + self.b0

        # Periodic term: [batch, seq, in_features, out_features-1]
        v2 = torch.sin(tau_4d * self.w + self.b)

        # Concatenate: [batch, seq, in_features, out_features]
        out = torch.cat([v1, v2], dim=-1)

        # Flatten last two dims: [batch, seq, in_features * out_features]
        out = out.reshape(original_batch, seq_len, self.in_features * self.out_features)

        if is_2d:
            # Return [batch, in_features * out_features]
            return out.squeeze(1)
        return out


class CryptoSotaFeatureExtractor(BaseFeaturesExtractor):

    def __init__(self, observation_space, features_dim=128,
                 n_market_features=60, n_account_features=16,
                 n_time_features=4, use_attention=True):
        super().__init__(observation_space, features_dim)
        self.n_market_features = n_market_features
        self.n_account_features = n_account_features
        self.n_time_features = n_time_features
        self.use_attention = use_attention
        if not 0 < self.n_time_features < self.n_market_features:
            raise ValueError(
                "n_time_features must be between 1 and n_market_features - 1"
            )
        self.n_quant_features = n_market_features - self.n_time_features
        # Time2Vec Embeddings
        self.time_dim = 8
        self.time2vec = Time2Vec(self.n_time_features, self.time_dim)
        time_embed_dim = self.n_time_features * self.time_dim
        # Quantitative Market Feature Processing via GRN
        self.quant_grn = nn.Sequential(
            GatedResidualBlock(self.n_quant_features, 64),
            GatedResidualBlock(64, 64)
        )

        # Market fusion (quantitative: 64 + time embedding: 48 = 112)
        market_fusion_dim = 64 + time_embed_dim
        self.market_fusion_grn = GatedResidualBlock(market_fusion_dim, 128)

        # v1.4: Only create attention layers when actually used (saves GPU memory)
        if use_attention:
            self.attention = nn.MultiheadAttention(128, num_heads=4, batch_first=True)
            self.attention_norm = nn.LayerNorm(128)

        # Account Risk State Processing
        self.account_grn = nn.Sequential(
            GatedResidualBlock(n_account_features, 32),
            GatedResidualBlock(32, 32)
        )

        # Final Fusion layer to combine Market state + Risk state
        self.final_fusion = nn.Sequential(
            nn.Linear(128 + 32, features_dim),
            nn.LayerNorm(features_dim),
            nn.SiLU(),
            nn.Linear(features_dim, features_dim),
            nn.LayerNorm(features_dim),
            nn.SiLU(),
        )

    def forward(self, observations):
        batch_size = observations.shape[0]
        obs_dim = self.n_market_features + self.n_account_features

        # Detect and handle VecFrameStack output.
        # Bug #1 corrected fix: SB3's VecFrameStack flattens stacked frames into a 2D tensor
        # of shape [batch, n_stack * obs_dim]. The previous fix checked dim()==3 which is NEVER
        # true for VecFrameStack output, so it always fell through to unsqueeze(1) and produced
        # a broken [batch, 1, n_stack*obs_dim] tensor that fed wrong-sized data into account_grn.
        # Correct approach: detect an oversized 2D tensor and reshape it properly.
        if observations.dim() == 2 and observations.shape[1] > obs_dim:
            # VecFrameStack: [batch, n_stack * obs_dim] → [batch, n_stack, obs_dim]
            n_stack = observations.shape[1] // obs_dim
            observations = observations.view(batch_size, n_stack, obs_dim)
        else:
            # Standard 2D observation [batch, obs_dim] → add seq dim
            observations = observations.unsqueeze(1)  # [batch, 1, obs_dim]

        # Split market and account features
        market = observations[:, :, :self.n_market_features]   # [batch, seq, n_market]
        account = observations[:, :, self.n_market_features:]  # [batch, seq, n_account]

        # Split market into quantitative and time features
        quant = market[:, :, :self.n_quant_features]           # [batch, seq, n_quant]
        time_feats = market[:, :, self.n_quant_features:]      # [batch, seq, n_time_features]

        # Process Time features via Time2Vec
        # Time2Vec handles 3D input -> [batch, seq, n_time_features * time_dim].
        time_embed = self.time2vec(time_feats)                 # [batch, seq, n_time_features * time_dim]

        # Process Quant features via GRN (3D-aware in v1.4)
        quant_out = self.quant_grn(quant)                      # [batch, seq, 64]

        # Fuse market features: [batch, seq, 112]
        market_combined = torch.cat([quant_out, time_embed], dim=-1)
        market_out = self.market_fusion_grn(market_combined)   # [batch, seq, 128]

        # Apply temporal cross-frame attention if requested
        if self.use_attention:
            attn_out, _ = self.attention(market_out, market_out, market_out)
            market_out = self.attention_norm(market_out + attn_out)

        # Take the most recent frame for the final state representation
        market_out_final = market_out[:, -1, :]               # [batch, 128]

        # Process Account features — aggregate temporal history for TQC frame-stack mode.
        account_out = self.account_grn(account)               # [batch, seq, 32]
        # HIGH-6 FIX: Old code sliced only the last frame: account_out[:, -1, :]
        # discarding ALL historical account state (equity trajectory, prior sizing, hold duration).
        # When using VecFrameStack with 8 frames, this meant the agent had no memory of
        # past account states, preventing it from learning temporal risk patterns.
        # Fix: aggregate across ALL frames using mean pooling before final fusion.
        account_out_final = account_out.mean(dim=1)           # [batch, 32]

        # Final Fusion: [batch, 160] -> [batch, features_dim]
        fused = torch.cat([market_out_final, account_out_final], dim=1)
        return self.final_fusion(fused)
