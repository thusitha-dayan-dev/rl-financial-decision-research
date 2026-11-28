"""Native SB3 reset-sequence backward test, fixed weights and generated tensors."""
import os
os.environ['CUBLAS_WORKSPACE_CONFIG']=':4096:8'
import argparse,gc,json,time
from pathlib import Path
import torch,psutil
from sb3_contrib.common.recurrent.policies import RecurrentActorCriticPolicy

def main():
    ap=argparse.ArgumentParser();ap.add_argument('backend',choices=['cudnn','native']);args=ap.parse_args()
    dest=Path(__file__).parent/'generated'/('sequence_memory_'+args.backend+'.json')
    if dest.exists():raise RuntimeError('Existing evidence')
    torch.set_num_threads(1);torch.manual_seed(42);torch.use_deterministic_algorithms(True)
    torch.backends.cudnn.enabled=args.backend=='cudnn'
    torch.backends.cudnn.benchmark=False;torch.backends.cudnn.deterministic=True
    torch.backends.cudnn.allow_tf32=False;torch.backends.cuda.matmul.allow_tf32=False
    models=[torch.nn.LSTM(128,128).cuda() for _ in range(2)]
    x=torch.randn(2048,128,device='cuda');starts=torch.zeros(2048,device='cuda');starts[0]=starts[1024]=1
    init=(torch.zeros(1,2,128,device='cuda'),torch.zeros(1,2,128,device='cuda'))
    proc=psutil.Process();rows=[];start=time.monotonic()
    for i in range(33):
        for m in models:
            m.zero_grad(set_to_none=True)
            out,state=RecurrentActorCriticPolicy._process_sequence(x,init,starts,m)
            loss=out.square().mean();loss.backward();del out,state,loss
        torch.cuda.synchronize()
        if i%4==0:
            mem=proc.memory_info();rows.append(dict(iteration=i,private=mem.private,rss=mem.rss,cuda_allocated=torch.cuda.memory_allocated(),elapsed=time.monotonic()-start))
            print(rows[-1],flush=True)
    before=proc.memory_info().private;gc.collect();torch.cuda.empty_cache();after=proc.memory_info().private
    result=dict(backend=args.backend,rows=rows,cleanup_private_before=before,cleanup_private_after=after,
                post_warmup_private_growth=rows[-1]['private']-rows[1]['private'],
                generated_backward_calls=66,env_transitions=0,adam=0,
                scope='Native reset-sequence fixed-weight generated backward; no parameter update')
    dest.write_text(json.dumps(result,indent=2)+'\n')

if __name__=='__main__':main()
