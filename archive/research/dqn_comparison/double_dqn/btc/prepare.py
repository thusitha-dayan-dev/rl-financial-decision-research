"""Export just the four permitted, date-matched BTC partitions and frozen runtime."""
from pathlib import Path
import json
import shutil
import numpy as np
import pandas as pd
from research_access import require_access
from research.ppo_eth_sol import train as matched
from research.ppo_quarter_hour_detail import jobs
from research.reward_alignment_execution.common import DATA, ROOT, sha, read

HERE = Path(__file__).resolve().parent
DATA_DIR = HERE.parents[1] / "data/btc_hourly"


def main():
    record = require_access(DATA, "development")
    assert record["role"]=="train"
    ref=matched.market_root("BTCUSDT")
    plan=read(matched.OUT/"plan.json")
    assert sha(ref/"sources.json")==plan["contracts"]["BTCUSDT"]
    assert sha(ref/"tables.json")==plan["tables"]["BTCUSDT"]
    assert read(ref/"sources.json")["sources"]==matched.sources()
    results=matched.readout(plan)
    assert results==read(matched.OUT/"result.json")
    vendor=HERE/"runtime"
    vendor.mkdir(exist_ok=False)
    DATA_DIR.mkdir(exist_ok=False)
    names = ["config.py","trading_env.py","custom_networks.py","selective_normalization.py","research_access.py",
             "research/ppo_close_comparison/io_publish.py"]
    for pkg, stems in {"ppo_quarter_hour_detail":["jobs","policy","inputs","timing"],
                       "ppo_calendar_history":["experiment","policy","candles"],
                       "reward_alignment_execution":["execution_base","adapter","common","study","runner"]}.items():
        names.extend(f"research/{pkg}/{stem}.py" for stem in stems)
    for name in names:
        dest=vendor/name
        dest.parent.mkdir(parents=True, exist_ok=True)
        shutil.copyfile(ROOT/name,dest)
        assert sha(dest)==sha(ROOT/name)
    tables=read(ref/"tables.json")
    for i,label in enumerate(matched.LABELS):
        frame,view=matched.partition("BTCUSDT",label,"hourly")
        assert jobs.identity(view,"hourly",frame.index)==tables[str(i)]["hourly"]
        frame.to_parquet(DATA_DIR/f"{label}.parquet")
        pd.testing.assert_frame_equal(pd.read_parquet(DATA_DIR/f"{label}.parquet"),frame,check_freq=False)
        np.savez_compressed(DATA_DIR/f"{label}.npz",days=view.days.as_unit("ns").asi8,
                            available=view.available,features=view.features)
        print(label,len(frame),frame.index[0],frame.index[-1],flush=True)
    btc=dict(fit=results["fit_eligible"]["BTCUSDT"],rows=[dict(seed=r["seed"],block=r["block"],
             cost=r["cost"],btc=r["BTCUSDT"]) for r in results["rows"]])
    (DATA_DIR/"ppo.json").write_text(json.dumps(btc,indent=2))
    manifest=dict(source=DATA.relative_to(ROOT).as_posix(), source_hash=sha(DATA),tables=tables,
                  comparator_sha=sha(matched.OUT/"result.json"),
                  runtime={n:sha(vendor/n) for n in names},files={p.name:sha(p) for p in DATA_DIR.iterdir()})
    (HERE/"inputs.json").write_text(json.dumps(manifest,indent=2))


if __name__=="__main__":
    main()
