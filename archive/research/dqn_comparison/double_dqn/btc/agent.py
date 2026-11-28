"""Recurrent Q learner with legal episode resets and uniform contiguous sequence replay."""
import numpy as np
import torch
from torch import nn
from torch.nn import functional as F
from research.ppo_quarter_hour_detail.policy import QuarterExtractor

BURN, LENGTH, BATCH = 16, 16, 16


class QNet(nn.Module):
    def __init__(self, space, view):
        super().__init__()
        self.encoder = QuarterExtractor(space,n_market_features=60,n_account_features=22,
            n_time_features=4,features_dim=128,use_attention=False)
        nn.init.zeros_(self.encoder.pending.weight)
        nn.init.zeros_(self.encoder.calendar.weight)
        self.lstm = nn.LSTM(128,128,batch_first=True)
        self.head = nn.Sequential(nn.Linear(128,128),nn.Tanh(),nn.Linear(128,128),nn.Tanh(),nn.Linear(128,3))
        self.cuda().eval()
        self.encoder.bind(view)

    def forward(self, obs, state, starts):
        batch,length,_ = obs.shape
        enc=self.encoder(obs.flatten(0,1)).reshape(batch,length,-1)
        cuts=np.flatnonzero(starts.any(axis=0))
        outputs=[]
        begin=0
        for cut in cuts:
            if cut>begin:
                z,state=self.lstm(enc[:,begin:cut],state)
                outputs.append(z)
            keep=torch.as_tensor(~starts[:,cut],device=obs.device)[None,:,None]
            state=tuple(s*keep for s in state)
            begin=cut
        z,state=self.lstm(enc[:,begin:],state)
        outputs.append(z)
        return self.head(torch.cat(outputs,dim=1)),state

    @torch.no_grad()
    def predict(self,obs,state=None,episode_start=None,deterministic=True):
        assert deterministic
        if state is None:
            state=tuple(torch.zeros(1,len(obs),128,device="cuda") for _ in range(2))
        q,state=self(torch.as_tensor(obs,device="cuda")[:,None],state,episode_start[:,None])
        return q[:,0].argmax(1).cpu().numpy(),state


class Buffer:
    def __init__(self, lanes=8, times=8192):
        self.times,self.lanes,self.t=times,lanes,0
        shape=(times,lanes)
        self.obs=np.empty((*shape,86),np.float32)
        self.state=np.empty((*shape,2,128),np.float32)
        self.start=np.empty(shape,bool)
        self.action=np.empty(shape,np.int64)
        self.reward=np.empty(shape,np.float32)
        self.done=np.empty(shape,bool)

    def add(self,obs,state,start,a,r,done):
        k=self.t%self.times
        self.obs[k],self.state[k],self.start[k]=obs,state,start
        self.action[k],self.reward[k],self.done[k]=a,r,done
        self.t+=1

    def sample(self,rng):
        width=BURN+LENGTH+1
        first=rng.integers(max(0,self.t-self.times),self.t-width+1,BATCH)
        lanes=rng.integers(self.lanes,size=(BATCH,1))
        idx=(first[:,None]+np.arange(width))%self.times
        def tensor(buf):
            return torch.as_tensor(buf[idx,lanes],device="cuda")
        state=torch.as_tensor(self.state[first%self.times,lanes[:,0]],device="cuda")
        return (tensor(self.obs),tuple(state[:,i,:][None].contiguous() for i in (0,1)),
                self.start[idx,lanes],tensor(self.action),tensor(self.reward),tensor(self.done))


def targets(next_online,next_target,rewards,done):
    selected=next_online.argmax(-1,keepdim=True)
    return rewards + .999*(~done)*next_target.gather(-1,selected).squeeze(-1)


def update(model,target,opt,buf,rng):
    obs,state,starts,a,r,done=buf.sample(rng)
    with torch.no_grad():
        _,s=model(obs[:,:BURN],state,starts[:,:BURN])
        _,ts=target(obs[:,:BURN],state,starts[:,:BURN])
        tq,_=target(obs[:,BURN:],ts,starts[:,BURN:])
    q,_=model(obs[:,BURN:],s,starts[:,BURN:])
    valid=slice(BURN,-1)
    y=targets(q[:,1:].detach(),tq[:,1:],r[:,valid],done[:,valid])
    pred=q[:,:-1].gather(-1,a[:,valid,None]).squeeze(-1)
    loss=F.smooth_l1_loss(pred,y)
    opt.zero_grad(set_to_none=True)
    loss.backward()
    nn.utils.clip_grad_norm_(model.parameters(),1.,error_if_nonfinite=True)
    opt.step()
    return float(loss.detach())
