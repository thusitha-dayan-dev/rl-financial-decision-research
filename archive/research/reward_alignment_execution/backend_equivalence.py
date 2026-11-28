"""Generated policy output/gradient and launcher regression checks; no fits."""
import json,random
from pathlib import Path
from unittest.mock import patch
import numpy as np
import torch
from sb3_contrib.common.recurrent.type_aliases import RNNStates
from research.reward_alignment_execution import runner as r,adapter as a,common as c
from research.reward_alignment_execution.checks import fixture
from research.reward_alignment_execution.launch import is_background_diff,REVISION

def main():
    dest=c.HERE/'generated/backend_equivalence.json'
    if dest.exists():raise RuntimeError('Existing evidence')
    r.setup_device();env=a.make_vec(fixture(20),horizon=4)
    try:
        model=r.new_model(env,42,'D',True);policy=model.policy;policy.set_training_mode(True)
        obs=torch.randn(64,82,device='cuda');actions=torch.arange(64,device='cuda')%3
        starts=torch.zeros(64,device='cuda');starts[[0,11,32,53]]=1
        states=RNNStates((torch.randn(1,2,128,device='cuda'),torch.randn(1,2,128,device='cuda')),
                         (torch.randn(1,2,128,device='cuda'),torch.randn(1,2,128,device='cuda')))
        snapshots=[];feature_outputs=[]
        handle=policy.features_extractor.register_forward_hook(lambda module, inputs, output: feature_outputs.append(output.detach().clone()))
        for cudnn in (True,False):
            torch.backends.cudnn.enabled=cudnn;policy.zero_grad(set_to_none=True)
            random.seed(123);np.random.seed(123);torch.manual_seed(123)
            values,logs,entropy=policy.evaluate_actions(obs,actions,states,starts)
            (values.square().mean()-logs.mean()-.03*entropy.mean()).backward()
            snapshots.append(dict(outputs=[v.detach().clone() for v in (values,logs,entropy)],
                gradients={k:v.grad.detach().clone() for k,v in policy.named_parameters() if v.grad is not None}))
        handle.remove()
        print('FEATURE ERROR',float((feature_outputs[0]-feature_outputs[1]).abs().max()),flush=True)
        print('OUTPUT ERRORS',[float((x-y).abs().max()) for x,y in zip(snapshots[0]['outputs'],snapshots[1]['outputs'])],flush=True)
        output_error=0.;gradient_error=0.
        for x,y in zip(snapshots[0]['outputs'],snapshots[1]['outputs']):
            output_error=max(output_error,float((x-y).abs().max()))
            assert torch.allclose(x,y,atol=1e-5,rtol=1e-4)
        assert snapshots[0]['gradients'].keys()==snapshots[1]['gradients'].keys()
        for k,x in snapshots[0]['gradients'].items():
            y=snapshots[1]['gradients'][k];gradient_error=max(gradient_error,float((x-y).abs().max()))
            assert torch.allclose(x,y,atol=1e-5,rtol=1e-4),k
        assert [k for k in r.model_kwargs('D') if r.model_kwargs('D')[k]!=r.model_kwargs('U')[k]]==['gamma']
        assert is_background_diff('git.exe',f'git diff --no-ext-diff --no-textconv {REVISION} --numstat')
        for name,cmd in [('git.exe','git commit'),('git.exe','git fetch'),('python.exe',REVISION),('git.exe','git diff --numstat other-repository')]:
            assert not is_background_diff(name,cmd)
        with patch('research.reward_alignment_execution.controller.launch_contract',return_value='test'),patch.object(Path,'exists',return_value=True):
            from research.reward_alignment_execution import launch
            try:launch.main()
            except RuntimeError as exc:assert 'already exists' in str(exc)
            else:raise AssertionError('Existing run not refused')
        c.save(dest,dict(passed=True,max_output_absolute_difference=output_error,
            max_parameter_gradient_absolute_difference=gradient_error,tolerance=dict(atol=1e-5,rtol=1e-4),
            env_transitions=0,adam=0,generated_policy_backward_calls=2,
            checks=['same generated dropout RNG and initial recurrent states','mixed episode resets',
                    'full policy output and all parameter gradient equivalence within tolerance',
                    'only gamma differs between arms','Git helper excludes write operations and other revisions',
                    'launcher refuses existing run'],
            scope='Numerical tolerance equivalence, not bitwise trajectory equality or future economic evidence'))
        print(json.dumps(c.read(dest),indent=2))
    finally:env.close()

if __name__=='__main__':main()
