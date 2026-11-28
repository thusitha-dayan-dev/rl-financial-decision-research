# Reproducibility and publication boundaries

## What can be reproduced publicly

1. Verify published source/report byte identities with `python scripts/verify_export.py`.
2. Read and verify the structured headline evidence with `python portfolio/research_summary.py --verify`.
3. Run the feature/environment tests and a bounded generated-data PPO demonstration described in the root README.
4. Rebuild the BTC comparison chart from the included saved aggregate result using `python scripts/plot_results.py` after installing `python -m pip install -e ".[charts]"`.

## What requires the private research environment

Full replication of the historical market fits and evaluations requires the original permitted datasets, access registry, prepared history tables, source contracts, model/normalizer bindings, runtime configuration and run artifacts. Those are not all public. The exported aggregate reports support inspection of reported conclusions; they are not a complete raw-data replication package.

The manifest maps exported working-tree bytes to original paths. It is not a claim that every file came from the same Git commit. Historical pinned runtime files are preserved under their original nested path. Original relative links may point to intentionally excluded files. No private repository history was imported.

## Evidence levels

| Evidence | What it supports | What it does not support |
|---|---|---|
| SHA-256 equality | Export matches its published hash; original hashes are retained for translated files | Correct economics or scientific independence |
| Unit / smoke checks | Tested software behavior on generated inputs | Reproduction of historical market performance |
| Saved market readouts | Reported development outcomes under the recorded recipe | Untouched out-of-sample confirmation |
| Synthetic learning controls | Ability to learn the supplied artificial structure | Existence of a real-market edge |
| Counterfactual branches | Conditional trade outcomes in recorded states | A causally selected sequential trading strategy |

## Environment and validation

The validation receipt in [provenance/public_validation.json](../provenance/public_validation.json) records the actual local package versions, commands and outcomes. Dependency ranges in `pyproject.toml` permit installation on other hosts; they are not an assertion of bit-identical training across every permitted package version. The workflow defines Linux/Python 3.12 checks; its live GitHub run is the authority on remote CI status.

Generated runs store their own dependency versions and checkpoint digest. CPU training uses a fixed seed and a fixed transition budget. No cooling schedule, background collector or automatic scientific retry is part of the public demo. Historical archived runners may describe superseded operating schedules; they are not invoked by the public commands.

## Data and licensing

No raw/processed market datasets, private model binaries, credentials or environment files are part of the public package. The original reserved-data gates are unchanged. Public availability of source does not by itself grant a reuse license; this release has no open-source license file. The repository owner can choose a license separately.

## English translation update

Five historical approval passages were translated into English on 28 November 2026. The source manifest records `original_sha256` for their original private-file identities and `sha256` for the current public bytes. All other original exports remain unchanged. See [translation record](../provenance/english_translation.json). No scientific result, gate or Python implementation changed.
