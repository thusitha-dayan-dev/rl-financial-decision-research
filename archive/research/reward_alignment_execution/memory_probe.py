"""Generated tensor-only backend diagnosis: no market, env, optimizer or fit."""
import os
os.environ['CUBLAS_WORKSPACE_CONFIG']=':4096:8'
import argparse,gc,json,time
from pathlib import Path
import psutil,torch

def main():
    ap=argparse.ArgumentParser();ap.add_argument('backend',choices=['cudnn','native']);args=ap.parse_args()
    dest=Path(__file__).parent/'generated'/('memory_'+args.backend+'.json')
    if dest.exists():raise RuntimeError('Evidence already exists; no repeat')
    torch.set_num_threads(1);torch.manual_seed(42)
    torch.use_deterministic_algorithms(True)
    torch.backends.cudnn.enabled=args.backend=='cudnn'
    torch.backends.cudnn.benchmark=False
    torch.backends.cudnn.deterministic=True
    torch.backends.cudnn.allow_tf32=False;torch.backends.cuda.matmul.allow_tf32=False
    models=[torch.nn.LSTM(128,128).cuda() for _ in range(2)]
    x=torch.randn(1024,2,128,device='cuda')
    proc=psutil.Process();rows=[];start=time.monotonic()
    for i in range(65):
        for m in models:
            m.zero_grad(set_to_none=True)
            out,state=m(x);loss=out.square().mean();loss.backward()
            del out,state,loss
        torch.cuda.synchronize()
        if i%8==0:
            gc.collect();mem=proc.memory_info()
            rows.append(dict(iteration=i,private=mem.private,rss=mem.rss,
                             cuda_allocated=torch.cuda.memory_allocated(),elapsed=time.monotonic()-start))
            print(rows[-1],flush=True)
    result=dict(backend=args.backend,torch=torch.__version__,cudnn=torch.backends.cudnn.version(),
                shape=list(x.shape),iterations=65,backward_calls=130,env_transitions=0,adam=0,
                scope='Two fixed-weight LSTMs on generated input; no PPO efficacy evidence',rows=rows)
    result['post_warmup_private_growth']=rows[-1]['private']-rows[1]['private']
    dest.write_text(json.dumps(result,indent=2)+'\n')

if __name__=='__main__':main()
