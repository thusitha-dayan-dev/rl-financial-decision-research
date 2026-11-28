"""Read-only independent arithmetic implementation; same-agent internal review."""
from pathlib import Path
import csv, hashlib, json, math
from collections import defaultdict
HERE=Path(__file__).resolve().parent
ROOT=HERE.parents[4]
def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()
def read(p):return json.loads(p.read_text())
def rows(p):
    with p.open(newline='') as f:return list(csv.DictReader(f))
def key(r):return tuple(int(r[k]) for k in ['seed','block','cost','mandate','fill'])
def close(a,b):assert math.isclose(float(a),float(b),rel_tol=1e-10,abs_tol=1e-8),(a,b)
receipt=read(HERE/'completion.json');assert receipt['state']=='complete'
for name,digest in receipt['files'].items():assert sha(HERE/name)==digest,name
for name,digest in read(HERE/'selection.json')['inputs'].items():assert sha(ROOT/name)==digest,name
membership=rows(HERE/'membership.csv');groups=defaultdict(list)
for r in membership:
    assert int(r['request'])+1==int(r['fill'])
    assert int(r['fill'])+96<=(int(r['mandate'])+1)*1024
    groups[key(r)[:4]].append(r)
selected={}
for group,rs in groups.items():
    waits=[r for r in rs if r['stratum']=='wait']
    for r in waits:
        raw='eligible-wait-v1|'+'|'.join(map(str,group))+'|'+r['request']
        assert hashlib.sha256(raw.encode('ascii')).hexdigest()==r['hash']
    target={int(r['fill']) for r in sorted(waits,key=lambda r:(r['hash'],int(r['request'])))[:32]}
    for r in rs:
        keep=r['stratum']=='entry' or int(r['fill']) in target
        assert (r['selected']=='True')==keep
        if keep:
            selected[key(r)]=r
            close(r['weight'],len(waits)/len(target) if r['stratum']=='wait' else 1)
out=[r for p in sorted(HERE.glob('outcomes_*.csv')) for r in rows(p)]
assert len(out)==len(selected)==len({key(r) for r in out})
cells=defaultdict(list)
for r in out:
    assert key(r) in selected
    close(r['weight'],selected[key(r)]['weight'])
    for side in ['long','short']:
        close(r[side+'_bps'],10000*float(r[side+'_cash'])/float(r[side+'_starting_equity']))
        assert abs(float(r[side+'_cash'])-float(r[side+'_pnl']))<=.005
        assert abs(float(r[side+'_gross_pnl'])-float(r[side+'_fees'])-float(r[side+'_funding'])-float(r[side+'_pnl']))<=.005
        assert int(r[side+'_entry_step'])==int(r['fill'])
        assert int(r['fill'])<int(r[side+'_step'])<=int(r['fill'])+96
    cells[key(r)[:3]+(r['stratum'],)].append(r)
for cell in rows(HERE/'cells.csv'):
    k=tuple(int(cell[x]) for x in ['seed','block','cost'])+(cell['stratum'],)
    rs=cells[k];w=math.fsum(float(r['weight']) for r in rs)
    close(w,cell['population']);assert len(rs)==int(cell['sample_rows'])
    def mean(fn):return math.fsum(float(r['weight'])*fn(r) for r in rs)/w
    close(cell['long_mean_bps'],mean(lambda r:float(r['long_bps'])))
    close(cell['short_mean_bps'],mean(lambda r:float(r['short_bps'])))
    close(cell['both_loss_fraction'],mean(lambda r:float(r['long_bps'])<=0 and float(r['short_bps'])<=0))
    close(cell['hindsight_mean_bps'],mean(lambda r:max(0,float(r['long_bps']),float(r['short_bps']))))
assert receipt['budget']['replay_steps']==350208 and receipt['budget']['branch_steps']<=2590272
result=dict(passed=True,scope='Same-agent saved review using CSV/math.fsum implementation; not independent reviewer',rows=len(out),cells=len(cells),checked=['completion/source hashes','hash sampling and weights','membership/horizon coverage','cash/fees/funding identities','weighted means and hindsight','fixed step budgets'],verification_source_sha256=sha(Path(__file__)))
(HERE/'saved_review.json').write_text(json.dumps(result,indent=2)+'\n')
print(json.dumps(result))
