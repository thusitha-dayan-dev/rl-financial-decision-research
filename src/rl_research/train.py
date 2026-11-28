"""Bounded CPU recurrent PPO demo. No exchange APIs or historical market data."""
import argparse
import hashlib
import importlib.metadata
import json
from pathlib import Path
import numpy as np
import torch
from sb3_contrib import RecurrentPPO
from .environment import DelayedTradingEnv
from .features import engineer_features, synthetic_candles


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--steps', type=int, default=2048)
    parser.add_argument('--seed', type=int, default=42)
    parser.add_argument('--output', type=Path, default=Path('outputs/demo'))
    args = parser.parse_args()
    if args.steps < 64 or args.steps > 65536 or args.steps % 64:
        parser.error('--steps must be a multiple of 64 in [64, 65536]')
    args.output.mkdir(parents=True, exist_ok=False)
    torch.set_num_threads(1)
    frame = engineer_features(synthetic_candles(seed=args.seed))
    env = DelayedTradingEnv(frame)
    model = RecurrentPPO('MlpLstmPolicy', env, device='cpu', seed=args.seed,
                         n_steps=64, batch_size=64, n_epochs=2,
                         policy_kwargs=dict(lstm_hidden_size=32, net_arch=dict(pi=[32], vf=[32])), verbose=0)
    model.learn(total_timesteps=args.steps)
    model_path = args.output/'model.zip'
    model.save(model_path)
    # Evaluate the saved artifact on a different generated path with fresh state.
    loaded = RecurrentPPO.load(model_path, device='cpu')
    evaluation = DelayedTradingEnv(engineer_features(synthetic_candles(seed=args.seed+10000)))
    obs, _ = evaluation.reset()
    state = None
    starts = np.ones(1, dtype=bool)
    ledger = []
    for _ in range(evaluation.horizon):
        action, state = loaded.predict(obs, state=state, episode_start=starts, deterministic=True)
        obs, _, terminated, truncated, info = evaluation.step(int(action))
        ledger.append(info)
        starts[:] = terminated or truncated
        if starts[0]: break
    report = dict(kind='synthetic_software_smoke_not_market_evidence', seed=args.seed,
                  training_steps=model.num_timesteps, evaluation_steps=len(ledger),
                  initial_equity=10000, final_equity=evaluation.equity,
                  net=evaluation.equity-10000, model_sha256=hashlib.sha256(model_path.read_bytes()).hexdigest(),
                  versions={k:importlib.metadata.version(k) for k in ['numpy','pandas','torch','gymnasium','stable-baselines3','sb3-contrib']}, ledger=ledger)
    (args.output/'report.json').write_text(json.dumps(report, indent=2)+'\n', encoding='utf-8')
    env.close()
    evaluation.close()
    print(f'Synthetic demo completed: {model.num_timesteps} training steps, {len(ledger)} evaluation steps.')
    print(f'Artifacts: {args.output.resolve()} (not evidence of market profitability)')


if __name__ == '__main__':
    main()
