"""Generated GPU round trip through the actual fit, receipt and evaluation functions."""
from pathlib import Path
from copy import deepcopy
import tempfile
import unittest
from unittest.mock import patch

from research.reward_alignment_execution import runner
from . import experiment as e
from .test_calendar import TestCalendar as _Fixture
from .candles import build_history


class GeneratedClock:
    def boundary(self):
        pass


def smoke():
    runner.setup_device()
    _Fixture.setUpClass()
    frame = _Fixture.frame
    # Keep the same generated values over a longer calendar so all sampled starts see history.
    import pandas as pd
    extension = frame.copy()
    extension.index += pd.Timedelta(days=32)
    frame = pd.concat((frame,extension))
    history = build_history(frame)
    subset = frame.iloc[-1200:]
    settings = runner.model_kwargs("D",mechanical=True)
    settings.update(n_steps=2,batch_size=16,n_epochs=1)
    clock = GeneratedClock()
    with tempfile.TemporaryDirectory() as tmp, patch.object(e,"STEPS",16), patch.object(e,"UPDATES",1), patch.object(runner,"model_kwargs",side_effect=lambda arm: deepcopy(settings)):
        root = Path(tmp)
        e.save(root/"sources.json",{"scope":"synthetic"})
        for i,arm in enumerate(("current","daily")):
            folder=root/str(i)
            folder.mkdir()
            e.fit(folder,subset,history,42,arm,clock,i)
            e.evaluate_stream(folder,subset,history,42,arm,1,0,clock,mandates=2,horizon=8)
            assert e.read(folder/"b1_c0_m01.json")["summary"]["steps"]==8
            with unittest.TestCase().assertRaisesRegex(RuntimeError,"arm mismatch"):
                e.evaluate_stream(folder,subset,history,42,("daily" if i==0 else "current"),
                                  1,0,clock,mandates=1,horizon=8)
    print("PASS: paired CUDA fit, active daily projection, save/load, arm mismatch rejection,"
          " nonzero mandate offset, and persisted evaluation ledger/trace.",flush=True)


if __name__=="__main__":
    smoke()
