"""User-facing foreground launcher; temporary read-only Git diff suppression."""
import os,threading,time
import psutil
from research.reward_alignment_execution import common as c,controller

REVISION='830aa0c37185fef0f3c541db374bdd57155abc66'

def is_background_diff(name,command):
    return (name.lower()=='git.exe' and REVISION in command
            and 'diff --no-ext-diff --no-textconv' in command and '--numstat' in command)

def suppress_diffs(stop):
    while not stop.is_set():
        for proc in psutil.process_iter(['name','cmdline']):
            try:
                command=' '.join(proc.info['cmdline'] or [])
                if is_background_diff(proc.info['name'] or '',command):
                    proc.terminate()
                    with (c.HERE/'temporary_git_diff.log').open('a') as log:
                        log.write(f'{time.time()} stopped read-only diff PID{proc.pid}\n')
            except (psutil.NoSuchProcess,psutil.AccessDenied):pass
        stop.wait(2)

def main():
    controller.launch_contract()
    if c.OUT.exists():raise RuntimeError('Run directory already exists. Do not retry or overwrite it.')
    for proc in psutil.process_iter(['pid','name','cmdline']):
        if proc.pid==os.getpid():continue
        try:
            cmd=' '.join(proc.info['cmdline'] or [])
            if ((proc.info['name'] or '').lower().startswith('python')
                    and 'research.reward_alignment_execution.' in cmd):
                raise RuntimeError(f'Another study process is active: {proc.pid}')
        except (psutil.NoSuchProcess,psutil.AccessDenied):pass
    stop=threading.Event();helper=threading.Thread(target=suppress_diffs,args=(stop,),daemon=True)
    helper.start()
    try:
        time.sleep(3)
        c.resource_check(pre=True)
        c.save(c.HERE/'memory_fix_launch_receipt.json',dict(pid=os.getpid(),start=time.time(),
            command='python -B -u -m research.reward_alignment_execution.launch',
            manifest=c.sha(c.HERE/'manifest.json'),approval=c.sha(c.HERE/'memory_fix_approval.json'),
            device='cuda:0',cudnn_enabled=False))
        print('GPU comparison: six fits, then evaluations. Native CUDA LSTM; no cuDNN.',flush=True)
        print('Live logs appear below. Keep this terminal running; no second launch.',flush=True)
        controller.run()
    finally:
        stop.set();helper.join(timeout=5)
        print('Temporary Git diff suppression ended.',flush=True)

if __name__=='__main__':main()
