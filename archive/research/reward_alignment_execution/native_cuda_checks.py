"""One generated CUDA compatibility check under remaining readiness allowance."""
import os
os.environ['CUBLAS_WORKSPACE_CONFIG']=':4096:8'
import gc,json,sys,traceback
from pathlib import Path
from unittest.mock import patch
import numpy as np
import torch
from research.reward_alignment_execution import adapter as a,runner as r,study as s,common as c
from research.reward_alignment_execution.checks import fixture,GAECheck

def main():
    dest=c.HERE/'generated/native_cuda';dest.mkdir(exist_ok=False)
    counts=dict(transitions=0,adam=0);result=dict(passed=False,scope='Generated CUDA compatibility, not market efficacy or full-batch VRAM certification')
    original=a.MandateEnv.step;original_sha=c.sha
    def counted(env,action):
        counts['transitions']+=1
        assert counts['transitions']+1582<=2048
        return original(env,action)
    def audit(event,args):
        if event=='open' and isinstance(args[0],(str,bytes)):
            p=Path(args[0]).resolve()
            if p.is_relative_to(c.ROOT) and p.suffix.lower() in ('.parquet','.zip','.pkl','.pt','.pth'):
                assert p.is_relative_to(dest),'Unexpected payload'
    sys.addaudithook(audit)
    try:
        c.resource_check(pre=True);r.setup_device();initials=[]
        with patch.object(a.MandateEnv,'step',counted):
            for arm in ('D','U'):
                env=a.make_vec(fixture(40),42,True,8,horizon=4)
                model=r.new_model(env,42,arm,True);initials.append(s.weights(model))
                assert model.device.type=='cuda' and not torch.backends.cudnn.enabled
                def adam(*args):
                    counts['adam']+=1;assert counts['adam']+24<=64
                hook=model.policy.optimizer.register_step_post_hook(adam)
                model.learn(total_timesteps=64,callback=GAECheck());hook.remove()
                assert model.num_timesteps==64 and model.update_count==1
                with patch.object(c,'sha',side_effect=lambda p:'generated-cuda-only' if Path(p).name=='manifest.json' else original_sha(p)):
                    s.pair(dest,arm,model,env,dict(seed=42,arm=arm))
                paths=[]
                for repeat in range(2):
                    v=a.make_vec(fixture(5),normalizer=dest/(arm+'.pkl'),horizon=4)
                    loaded=r.ObservedPPO.load(dest/(arm+'.zip'),env=v,device='cuda:0')
                    assert s.weights(loaded)==s.weights(model)
                    obs=v.reset();state=None;starts=np.ones(1,bool);rows=[]
                    for t in range(4):
                        action,state=loaded.predict(obs,state=state,episode_start=starts,deterministic=True)
                        obs,reward,done,info=v.step(action);starts=done;rows.append((action.copy(),reward.copy()))
                    assert done[0] and not info[0]['TimeLimit.truncated']
                    paths.append(rows);v.close();del loaded,v
                assert all(np.array_equal(x,y) for p,q in zip(*paths) for x,y in zip(p,q))
                env.close();del model,env;gc.collect();torch.cuda.empty_cache()
        assert initials[0]==initials[1]
        result.update(passed=True,device=torch.cuda.get_device_name(0),torch=torch.__version__,cuda=torch.version.cuda,
            initial_weights=initials,peak_cuda_allocated=torch.cuda.max_memory_allocated(),
            checks=['CUDA forward/backward/native PPO','gamma-specific native GAE','paired GPU initial tensors','GPU pair save RNG preservation','GPU reload and exact deterministic repeats','no CPU fallback','TF32 disabled and deterministic settings'])
    except BaseException as exc:
        result.update(error=repr(exc),traceback=traceback.format_exc());raise
    finally:
        result.update(counts,cumulative_generated=dict(transitions=1582+counts['transitions'],adam=24+counts['adam']))
        (dest/'result.json').write_text(json.dumps(result,indent=2)+'\n');print(json.dumps(result,indent=2))

if __name__=='__main__':main()
