from pathlib import Path
import hashlib
import importlib.util
import json
import time
import numpy as np
import pandas as pd
from sklearn.preprocessing import StandardScaler
from sklearn.linear_model import Ridge

HERE = Path(__file__).resolve().parent
BTC = HERE.parent
ROOT = HERE.parents[4]

def sha(p):
    return hashlib.sha256(p.read_bytes()).hexdigest()

def save(name, obj):
    (HERE / name).write_text(json.dumps(obj, indent=2, allow_nan=False) + '\n', encoding='utf-8')

def main():
    start = time.monotonic()
    resume = (HERE / 'models.json').exists()
    assert not (HERE / 'verification.json').exists(), 'Completed study exists'
    previous = HERE / 'previous_documents'
    previous.mkdir(exist_ok=resume)
    mapping = []
    for name in ['research_status.md', 'README.md', 'research/dqn_comparison/double_dqn/btc/progress.md']:
        source = ROOT / name
        target = previous / source.name
        if not resume:
            target.write_bytes(source.read_bytes())
        assert sha(source) == sha(target)
        mapping.append(dict(source=name, preserved=target.relative_to(ROOT).as_posix(), sha256=sha(source)))
    save('previous_documents/mapping.json', mapping)
    spec = importlib.util.spec_from_file_location('prior_screen', BTC / 'feature_outcomes/analyze.py')
    old = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(old)
    manifest = json.loads((BTC / 'inputs.json').read_text())
    old.require_access(ROOT / manifest['source'], 'development', ROOT / 'research/data_use_registry.json')
    for name, expected in manifest['runtime'].items():
        assert old.pin(BTC / 'runtime' / name) == expected
    for path in [BTC / 'inputs.json', BTC / 'feature_outcomes/analyze.py', HERE / 'plan.md', HERE / 'run.py', ROOT / 'research/data_use_registry.json']:
        old.pin(path)
    models, frozen = {}, {}
    if resume:
        payload = json.loads((HERE / 'models.json').read_text())
        frozen = payload['models']
        for name, digest in payload['inputs_before_later'].items():
            source = HERE / 'run_initial.py' if name == (HERE / 'run.py').relative_to(ROOT).as_posix() else ROOT / name
            assert sha(source) == digest
        for seed in old.SEEDS:
            f = frozen[str(seed)]
            scaler, model = StandardScaler(), Ridge(alpha=100)
            scaler.mean_, scaler.scale_ = np.array(f['mean']), np.array(f['scale'])
            scaler.n_features_in_ = model.n_features_in_ = len(f['features'])
            scaler.feature_names_in_ = np.array(f['features'], dtype=object)
            model.coef_, model.intercept_ = np.array(f['coef'], dtype=np.float32), np.array(f['intercept'], dtype=np.float32)
            models[seed] = (scaler, model)
        old.pin(HERE / 'run_initial.py')
    else:
        groups = old.load_block(1, manifest)
        for seed in old.SEEDS:
            x, y = groups[seed, 0]
            scaler = StandardScaler().fit(x)
            model = Ridge(alpha=100).fit(scaler.transform(x), y[['long', 'short']])
            models[seed] = (scaler, model)
            frozen[str(seed)] = dict(features=list(x.columns), mean=scaler.mean_.tolist(), scale=scaler.scale_.tolist(), coef=model.coef_.tolist(), intercept=model.intercept_.tolist(), fit_rows=len(x))
        save('models.json', dict(alpha=100, models=frozen, inputs_before_later=dict(old.INPUTS)))
    frozen_sha = sha(HERE / 'models.json')
    cells, decisions = [], []
    for block in (2, 3):
        assert time.monotonic() - start < 600, 'Budget exhausted'
        groups = old.load_block(block, manifest)
        for (seed, cost), (x, y) in groups.items():
            scaler, model = models[seed]
            pred = model.predict(scaler.transform(x))
            f = frozen[str(seed)]
            explicit = ((x.to_numpy() - f['mean']) / f['scale']) @ np.array(f['coef']).T + f['intercept']
            np.testing.assert_allclose(pred, explicit, rtol=2e-5, atol=2e-5)
            action = np.where(pred.max(axis=1) > 0, pred.argmax(axis=1) + 1, 0)
            np.testing.assert_array_equal(action, np.where(explicit.max(axis=1)>0, explicit.argmax(axis=1)+1, 0))
            cash = np.where(action == 1, y.long, np.where(action == 2, y.short, 0.))
            out = y[['seed','block','cost','mandate','request','request_time','long','short','chosen']].copy()
            out['pred_long'], out['pred_short'] = pred[:,0], pred[:,1]
            out['action'], out['cash'] = action, cash
            decisions.append(out)
            random_cash = sum((g.action.eq(1).sum() * g.long.mean() + g.action.eq(2).sum() * g.short.mean()) for _, g in out.groupby('mandate'))
            n = int((action > 0).sum())
            total = float(cash.sum())
            row = dict(seed=seed, block=block, cost=cost, rows=len(y), entered=n, longs=int((action==1).sum()), shorts=int((action==2).sum()), cash=total, mean_selected=float(total/n) if n else 0., original_cash=float(y.chosen.sum()), always_long=float(y.long.sum()), always_short=float(y.short.sum()), matched_random=float(random_cash), support=n>=30, positive=total>0, beats_constants=total>max(y.long.sum(), y.short.sum()), beats_random=total>random_cash)
            row['passed'] = all(row[k] for k in ['support','positive','beats_constants','beats_random'])
            cells.append(row)
    results = pd.DataFrame(cells)
    results.to_csv(HERE / 'cells.csv', index=False)
    pd.concat(decisions).to_csv(HERE / 'decisions.csv', index=False)
    saved = pd.read_csv(HERE / 'decisions.csv')
    for row in results.itertuples():
        part = saved[(saved.seed==row.seed)&(saved.block==row.block)&(saved.cost==row.cost)]
        recomputed = [r.long if r.action==1 else r.short if r.action==2 else 0. for r in part.itertuples()]
        np.testing.assert_allclose(sum(recomputed), row.cash, atol=1e-8)
        np.testing.assert_allclose(recomputed, part.cash, atol=1e-8)
    assert len(saved)==1677 and len(results)==12
    assert sha(HERE / 'models.json')==frozen_sha
    for name, digest in old.INPUTS.items():
        assert sha(ROOT / name)==digest
    summary = {k:int(results[k].sum()) for k in ['support','positive','beats_constants','beats_random','passed']}
    save('verification.json', dict(passed=True, scope='Internal matrix-prediction, source identity, causal joins and saved-cash verification; independent review pending before promotion', rows=len(saved), cells=12, models_sha256=frozen_sha, elapsed_seconds=time.monotonic()-start, inputs=old.INPUTS, joins=old.JOIN_CHECKS, summary=summary))
    lines = ['# Joint-feature cash screen', '', 'Fixed 60-feature Ridge(alpha=100), fitted on base block 1 separately per seed; positive predicted best-side cash triggers entry, otherwise WAIT. No tuning.', '', f"Later cells: positive cash {summary['positive']}/12; full screen {summary['passed']}/12.", '', '| Seed | Block | Cost | Entries | Selected cash | Matched random | Original cash | Pass |', '|---|---|---|---:|---:|---:|---:|---|']
    for r in results.itertuples():
        lines.append(f"| {r.seed} | {r.block} | {['Base','Stress'][r.cost]} | {r.entered} | {r.cash:.2f} | {r.matched_random:.2f} | {r.original_cash:.2f} | {r.passed} |")
    lines += ['', 'Decision: ' + ('Candidate requires independent review and a separately frozen sequential study.' if summary['passed']==12 else 'Close this exact additive predictor. No new RL fit or promotion is justified.'), '', 'New evidence tests joint additive prediction of net cash, unlike the earlier univariate screen. It does not test nonlinear interactions, hourly history, original WAIT states or model feature use. This conditional reused-development sample cannot establish absence of market signal. Shared timestamps and overlapping horizons make cells dependent. Cash uses isolated branches at original account sizes, not an executable equity curve. No held-out confirmation or causal attribution.', '', 'Internal source, timing, frozen-matrix and saved arithmetic checks passed. Independent review remains pending before any promotion; it was not performed.', '', '[Protocol](plan.md) · [Cells](cells.csv) · [Frozen models](models.json) · [Verification](verification.json) · [Predecessor mapping](previous_documents/mapping.json)']
    (HERE / 'report.md').write_text('\n'.join(lines)+'\n', encoding='utf-8')
    print(json.dumps(summary))
    print(results.to_string(index=False))

if __name__ == '__main__':
    main()
