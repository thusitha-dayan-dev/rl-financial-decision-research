# BTC hourly versus quarter-hour execution

The user approved market launch on 8 November 2026. Controller 28592 started at 02:10:50 Asia/Colombo. First worker 26148 reached 16,384 transitions in the hourly seed 42 cell at the launch check. Preparation registered all eight calendar bindings. The read-only [terminal](watch.ps1) follows the current worker and phase.

The controller advances through the six registered fits and 36 evaluation streams. Assess the incremental value of 15-minute detail after all six fits and the saved-ledger readout. [Live state](run/status.json), [protocol](README.md) and [pre-launch root documents](launch_baseline/mapping.json).

8 November power interruption. Last live record at 04:28:28 local: 1,015,808 transitions; 61/64 completed PPO updates. Windows booted at 04:55:49. The prior controller and worker were absent. No model zip, normalizer, completed cell or evaluation exists for this comparison. The runner saves the model only at the fit endpoint. All 22 source identities and the table mapping still match. Exact continuation is unavailable. Pending decision: rerun the first fit from its registered seed with one extra fit allocation. The interrupted work remains charged. [Preserved pre-interruption state](interruption_baseline/mapping.json).

**Recovery launched at 09:38:15 Asia/Colombo.** User approved one replacement fit costing up to 1,048,576 additional transitions. Cumulative work ceiling 8,040,448 including interruption and all evaluations. The interruption counts as spent work. No further retry is included. The six scientific endpoints and gates stay as registered. The machine had gone over five hours without training. The new controller applies the five-active-hour cooling schedule to the new stretch. Archived [interrupted attempt](interrupted_20261108_0428/0/live.json); sources and calendar table files are byte-identical to the originals. Controller 3612, initial worker 10252, read-only monitor 8576. [New live state](run/status.json).

**Final saved comparison: NO_CONSISTENT_IMPROVEMENT.** [Report](comparison_readout.md).
