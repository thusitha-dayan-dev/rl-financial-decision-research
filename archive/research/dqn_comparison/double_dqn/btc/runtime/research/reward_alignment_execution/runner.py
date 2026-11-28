"""Research model factory and fixed job plan."""
import argparse
import json
import os
os.environ.setdefault('CUBLAS_WORKSPACE_CONFIG', ':4096:8')
import torch
from sb3_contrib import RecurrentPPO
from custom_networks import CryptoSotaFeatureExtractor
from research.reward_alignment_execution.adapter import verify_sources

CELLS=[(42,'D'),(42,'U'),(43,'U'),(43,'D'),(44,'D'),(44,'U')]
FIT_STEPS=1048576

def setup_device():
    if not torch.cuda.is_available():raise RuntimeError('Registered CUDA device unavailable; no CPU fallback')
    if os.environ.get('CUBLAS_WORKSPACE_CONFIG')!=':4096:8':raise RuntimeError('Unexpected CUDA deterministic workspace')
    torch.set_num_threads(1)
    if torch.get_num_interop_threads()!=1:torch.set_num_interop_threads(1)
    torch.use_deterministic_algorithms(True)
    torch.backends.cuda.matmul.allow_tf32=False
    torch.backends.cudnn.allow_tf32=False
    torch.backends.cudnn.benchmark=False
    torch.backends.cudnn.deterministic=True
    # cuDNN 9.10.0.2 on this Windows runtime retains host memory during
    # SB3's reset-aware LSTM backward path. Native CUDA keeps the same LSTM
    # equations and weights; generated regression evidence accompanies this fix.
    torch.backends.cudnn.enabled=False

class ObservedPPO(RecurrentPPO):
    def _excluded_save_params(self):
        return super()._excluded_save_params()+['observer']
    def train(self):
        super().train()
        self.update_count=getattr(self,'update_count',0)+1
        if getattr(self,'observer',None):self.observer.completed_update()

def model_kwargs(arm,mechanical=False):
    if arm not in ('D','U'):raise ValueError('Unknown arm')
    return dict(seed=None,device='cuda:0',n_steps=8 if mechanical else 2048,
        batch_size=8 if mechanical else 2048,n_epochs=1 if mechanical else 10,
        learning_rate=3e-5,gamma=.999 if arm=='D' else 1.,gae_lambda=.95,
        clip_range=.15,ent_coef=.03,vf_coef=.5,max_grad_norm=.5,target_kl=.05,
        policy_kwargs=dict(features_extractor_class=CryptoSotaFeatureExtractor,
          features_extractor_kwargs=dict(n_market_features=60,n_account_features=22,n_time_features=4,features_dim=128,use_attention=False),
          net_arch=dict(pi=[128,128],vf=[128,128]),
          optimizer_kwargs=dict(weight_decay=1e-4,eps=1e-8,betas=(.9,.999)),
          lstm_hidden_size=128,n_lstm_layers=1,shared_lstm=False,enable_critic_lstm=True))

def new_model(env,seed,arm,mechanical=False):
    kwargs=model_kwargs(arm,mechanical);kwargs['seed']=seed
    return ObservedPPO('MlpLstmPolicy',env,**kwargs)

def jobs():
    out=[dict(kind='fit',seed=s,arm=a) for s,a in CELLS]
    for seed,arm in CELLS:
        for block in (1,2,3):
            for cost in (0,1):
                for mode in (0,1):
                    job=dict(kind='eval',seed=seed,arm=arm,block=block,cost=cost,mode=mode)
                    out.append(job)
                    if cost==mode==0:out.append(dict(job,kind='repeat',original=len(out)-1))
    out.extend(dict(kind='hold',block=b,cost=c) for b in (1,2,3) for c in (0,1))
    return [dict(j,index=i) for i,j in enumerate(out)]

if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('command',choices=['plan','run']);a=p.parse_args()
    verify_sources()
    if a.command=='run':
        from research.reward_alignment_execution.controller import run
        run()
    else:print(json.dumps(jobs(),indent=2))
