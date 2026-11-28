"""Date-matched BTC development experiment. Use isolated Python (-I)."""
import argparse
import copy
import json
import os
from pathlib import Path
import sys
import time
import traceback

HERE = Path(__file__).resolve().parent
sys.path[:0] = [str(HERE/"runtime"), str(HERE)]
os.environ.setdefault("CUBLAS_WORKSPACE_CONFIG", ":4096:8")

import numpy as np
import pandas as pd
import torch
from agent import Buffer, QNet, targets, update
from research_access import require_access
from research.ppo_calendar_history.candles import CalendarHistory
from research.ppo_calendar_history.experiment import classify
from research.ppo_quarter_hour_detail import jobs
from research.reward_alignment_execution import study
from research.reward_alignment_execution.common import read, save, sha

DATA = HERE.parents[1]/"data/btc_hourly"
ROOT = HERE.parents[3]
OUT = HERE/"run"
SEEDS = (42,43,44)
END = 1_000_000


def identities():
    manifest = read(HERE/"inputs.json")
    require_access(ROOT/manifest["source"], "development", ROOT/"research/data_use_registry.json")
    for name,digest in manifest["runtime"].items():
        assert sha(HERE/"runtime"/name)==digest, name
    for name,digest in manifest["files"].items():
        assert sha(DATA/name)==digest, name
    assert Path(jobs.__file__).is_relative_to(HERE/"runtime")
    assert torch.cuda.is_available()
    return {p.name:sha(p) for p in (HERE/"agent.py",Path(__file__),HERE/"inputs.json",HERE/"README.md")}


def partition(block):
    name = f"dev{block}" if block else "fit"
    frame=pd.read_parquet(DATA/f"{name}.parquet")
    with np.load(DATA/f"{name}.npz") as file:
        view=CalendarHistory(pd.to_datetime(file["days"],utc=True),file["features"],file["available"])
    assert jobs.identity(view,"hourly",frame.index)==read(HERE/"inputs.json")["tables"][str(block)]["hourly"]
    assert view.available[view.day_indices(frame.index)].all()
    return frame,view


class Clock:
    def boundary(self):
        pass


def check():
    pins=identities()
    torch.manual_seed(1020)
    frame,view=partition(0)
    env=jobs.environment(frame.iloc[:1050],view,42,False,0,horizon=32)
    try:
        net=QNet(env.observation_space,view)
        obs=env.reset()
        initial=torch.zeros(1,1,128,device="cuda")
        z=torch.as_tensor(np.repeat(obs[:,None],4,axis=1),device="cuda")
        with torch.inference_mode():
            mask=np.array([[True,False,True,False]])
            q,_=net(z,(initial,initial),mask)
            short,_=net(z[:,:2],(initial,initial),mask[:,:2])
            torch.testing.assert_close(q[:,2:],short)
        online=torch.tensor([[[9.,1.,0.],[3.,1.,2.]]])
        tgt=torch.tensor([[[2.,9.,3.],[5.,3.,7.]]])
        torch.testing.assert_close(targets(online,tgt,torch.tensor([[1.,-4.]]),
                                   torch.tensor([[False,True]])),torch.tensor([[2.998,-4.]]))
        summary,arrays,trades=study.evaluate_mandate(env,None,frame,0,0,Clock(),32)
        arrays["execution"]=np.array(env.trace,dtype=int)
        jobs.verify_trace(summary,arrays,trades,0)
        assert summary["net"]==0 and not trades
        # Synthetic tensors verify wraparound, lane continuity, optimizer and bootstrap gradients.
        buf=Buffer(lanes=8,times=40)
        for t in range(58):
            fake=np.repeat(obs,8,axis=0)
            fake[:,0]=t
            fake[:,1]=np.arange(8)
            buf.add(fake,np.zeros((8,2,128),np.float32),np.full(8,t%11==0),np.arange(8)%3,
                    np.arange(8)*.01,np.full(8,t%11==10))
        rng=np.random.default_rng(21)
        sampled,_,starts,_,_,ends=buf.sample(rng)
        np.testing.assert_array_equal(np.diff(sampled[:,:,0].cpu().numpy(),axis=1),1)
        np.testing.assert_array_equal(np.diff(sampled[:,:,1].cpu().numpy(),axis=1),0)
        np.testing.assert_array_equal(starts[:,1:],ends[:,:-1].cpu())
        target=copy.deepcopy(net).requires_grad_(False)
        before=net.head[-1].weight.detach().clone()
        loss=update(net,target,torch.optim.Adam(net.parameters(),lr=.0001),buf,rng)
        assert np.isfinite(loss) and not torch.equal(before,net.head[-1].weight)
    finally:
        env.close()
    for b in (1,2,3):
        partition(b)
    save(HERE/"readiness.json",dict(passed=True,pins=pins,device=torch.cuda.get_device_name(),
         checks=["partition identities","native zero-cash HOLD and delayed trace","LSTM reset",
                 "online selection/target evaluation","terminal mask","FIFO wrap/lane parity","generated Adam update"]))
    print("PASS | BTC partitions, native execution, recurrent resets and Double DQN checks", flush=True)


def checkpoint(folder,model,env,steps,final=False):
    name="final" if final else f"step_{steps}"
    torch.save(model.state_dict(),folder/f"{name}.pt")
    env.normalizer.save(folder/f"{name}.pkl")
    save(folder/f"{name}.json",dict(steps=steps,model=sha(folder/f"{name}.pt"),scaler=sha(folder/f"{name}.pkl")))


def fit(seed,folder):
    frame,view=partition(0)
    env=jobs.environment(frame,view,seed,True,0)
    try:
        model=QNet(env.observation_space,view)
        target=copy.deepcopy(model).requires_grad_(False)
        opt=torch.optim.Adam(model.parameters(),lr=.0001)
        rng=np.random.default_rng(seed)
        buf=Buffer()
        obs=env.reset()
        state=tuple(torch.zeros(1,8,128,device="cuda") for _ in range(2))
        start=np.ones(8,bool)
        updates=eligible=entries=0
        unique=set()
        began=time.monotonic()
        loss=None
        for step in range(8,END+1,8):
            before=torch.stack(state,dim=2)[0].cpu().numpy()
            greedy,state=model.predict(obs,state,start)
            epsilon=max(.10,1-.90*((step-8)/200_000))
            a=np.where(rng.random(8)<epsilon,rng.integers(3,size=8),greedy)
            nxt,r,done,infos=env.step(a)
            assert all(not i["TimeLimit.truncated"] for i in infos)
            buf.add(obs,before,start,a,r,done)
            obs,start=nxt,done
            for info in infos:
                op=info["opportunity"]
                if op["eligible"]:
                    eligible+=1
                    unique.add(op["step"])
                entries+=int(op["opened"])
            if step>=8192 and step%256==0:
                loss=update(model,target,opt,buf,rng)
                updates+=1
                if updates%100==0:
                    target.load_state_dict(model.state_dict())
            if step in (256,8192,END) or step%4096==0:
                stat=dict(state="training",seed=seed,steps=step,updates=updates,loss=loss,
                          entries=entries,eligible=eligible,unique_eligible=len(unique),
                          seconds=round(time.monotonic()-began,2))
                save(OUT/"status.json",stat)
                print(f"BTC {seed} | {step:,}/{END:,} | updates {updates} | eligible {eligible} | "
                      f"trades {entries} | {stat['seconds']}s",flush=True)
            if step%250000==0:
                checkpoint(folder,model,env,step,final=step==END)
        assert updates==3875 and buf.t*8==END
        save(folder/"fit.json",stat)
    finally:
        env.close()


def evaluate(seed,folder):
    pair=read(folder/"final.json")
    assert pair==dict(steps=END,model=sha(folder/"final.pt"),scaler=sha(folder/"final.pkl"))
    for b in (1,2,3):
        frame,view=partition(b)
        for cost in (0,1):
            env=jobs.environment(frame,view,seed,False,cost,folder/"final.pkl")
            try:
                net=QNet(env.observation_space,view)
                net.load_state_dict(torch.load(folder/"final.pt",map_location="cuda",weights_only=True))
                assert not env.normalizer.training
                before=copy.deepcopy(env.normalizer.obs_rms)
                summaries=[]
                for i in range(19):
                    save(OUT/"status.json",dict(state="evaluation",seed=seed,block=b,cost=cost,mandate=i+1))
                    summary,arrays,trades=study.evaluate_mandate(env,net,frame,i*1024,0,Clock())
                    arrays["execution"]=np.array(env.trace,dtype=np.int64)
                    jobs.verify_trace(summary,arrays,trades,i*1024)
                    stem=f"b{b}_c{cost}_m{i:02d}"
                    np.savez_compressed(folder/f"{stem}.npz",**arrays)
                    save(folder/f"{stem}.json",dict(summary=summary,trades=trades))
                    summaries.append(summary)
                save(folder/f"block{b}_cost{cost}.json",study.aggregate(summaries))
                assert all(np.array_equal(getattr(before,k),getattr(env.normalizer.obs_rms,k))
                           for k in ("mean","var","count"))
                print(f"BTC {seed} | evaluated block {b} cost {cost}",flush=True)
            finally:
                env.close()


def results():
    ppo=read(DATA/"ppo.json")
    rows={}
    counts={}
    for r in ppo["rows"]:
        s,b,c=r["seed"],r["block"],r["cost"]
        folder=OUT/str(s)
        counts[s,"current"]=ppo["fit"][str(s)]
        counts[s,"daily"]=read(folder/"fit.json")["eligible"]
        rows[s,b,c]=dict(current=r["btc"],daily=jobs.saved_stream(folder,b,c))
    return dict(decision=classify(rows,counts),rows=[dict(seed=s,block=b,cost=c,ppo=v["current"],
                dqn=v["daily"]) for (s,b,c),v in rows.items()])


def run():
    pins=identities()
    ready=read(HERE/"readiness.json")
    assert ready["passed"] and ready["pins"]==pins
    OUT.mkdir(exist_ok=False)
    save(OUT/"launch.json",dict(pid=os.getpid(),seeds=SEEDS,steps_per_seed=END,pins=pins,
         readiness_sha=sha(HERE/"readiness.json"),gpu=torch.cuda.get_device_name()))
    try:
        for seed in SEEDS:
            folder=OUT/str(seed)
            folder.mkdir()
            torch.manual_seed(seed)
            print(f"BTCUSDT Double DQN | seed {seed} | GPU {torch.cuda.get_device_name()}",flush=True)
            fit(seed,folder)
            evaluate(seed,folder)
        result=results()
        save(OUT/"result.json",result)
        save(OUT/"status.json",dict(state="complete",decision=result["decision"]))
        print(result["decision"],flush=True)
    except BaseException:
        save(OUT/"failure.json",dict(traceback=traceback.format_exc()))
        raise


if __name__=="__main__":
    parser=argparse.ArgumentParser()
    parser.add_argument("command",choices=("check","run"))
    args=parser.parse_args()
    torch.set_num_threads(1)
    # Use the same native CUDA LSTM backend as the BTC reference. The encoder
    # stays in evaluation mode, including when computing replay gradients.
    torch.backends.cudnn.enabled=False
    torch.backends.cudnn.benchmark=False
    (check if args.command=="check" else run)()
