# Frozen checkpoint path diagnostic

Question approved by the user: where does cue discrimination weaken along the
custom extractor, recurrent actor and action output, compared with successful
custom and flat checkpoints? This is a bounded extension of the existing
synthetic diagnostic flow, not a new training recipe.

Freeze before inference: all six v4.77 final signal model/normalizer pairs,
seeds42/43/44, custom_signal and flat_signal, exactly65,536 training steps.
Require v4.77 completion/source/artifact hashes before deserialization. No null
model fitting, model updates, optimizer clones, market reads or protected data.
The prior full learning gate remains failed regardless of these findings.

Inputs: RNG780100,128 time steps x24 streams (8 nuisance replicas x3 cues),
77 features matching CueEnv's distribution. At each time/nuisance replica,
randomly permute the three cues across its streams, with identical noise/time/
account features within that triplet. This balances classes at each time and
avoids predictable cyclic labels. Noise N(0,.1) on indices3:56, independently
uniform phases on56:60, account60:62=1, cue one-hot amplitude2. Save all raw
inputs/labels. Freeze each checkpoint's observation normalization; oracle must
decode all cue labels from the first3 normalized features.

Two recurrent contexts: carry state with32-step episode resets; reset state
every step as a diagnostic intervention. Two modes: eval once; train mode with
four fixed Torch seeds780200..780203. These change dropout behavior, not weights.
Same inputs/context/seeds for each model. Total60 traces,3072 observations each,
184,320 inference observations. Training-mode inference is a sensitivity test,
not a replay of padded PPO training minibatches or proof of dropout causality.

Hooks on the actual installed policy path save extractor outputs, actor LSTM
outputs and actor MLP outputs, plus probabilities and reset flags. Validate
hooked forward versus unhooked forward on a synthetic fixture including RNG
restoration. Preserve model parameters/buffers/optimizer state and normalizer
statistics; verify unchanged after all traces. Remove hooks and restore modes.

No learned neural probe. Descriptive nearest-class-centroid readouts use the
first64 steps (two complete episodes) for reference centroids and the last64
for held-out scoring; Euclidean distance without rescaling. Report accuracy,
per-class recall, target probability and probability margin at action output;
centroid accuracy at each stage; independent balanced shuffled-label centroid
controls (RNG780300) must stay below.45 or invalidate interpretation. Each
half includes512 examples/class. The control is common across traces, fixed
before inference. Readouts are descriptive and coordinate-dependent: centroid
failure does not prove information loss; success does not prove PPO uses it.

Save full stage arrays for arithmetic verification. Four stochastic traces are
technical repetitions, not independent trained seeds. Summarize all masks and
all seeds; do not select favorable masks or pass new promotion gates. Compare
carried and reset modes separately. Counterfactual matched-noise streams differ
from the original v4.77 evaluation; preserve its original scores unchanged.

Maximum30 active minutes including loading, inference, hashing and saved-array
verification. Check at each vector step and before/after local loads, trace
summaries, saves and file/state hashes. The inherited pinned source-chain
validator is one indivisible unit (internally it checks multiple old files);
v4.77 artifacts are then checked file by file without writing parent receipts.
Interruption remains incomplete with at most one declared unit of overshoot
and saved completed traces. No hidden resume or overwrite. This cap is below
the5h cooling interval. CPU one Torch thread.

Standalone verify checks exact manifest membership, parent pins, artifact
hashes, elapsed cap and the completed arithmetic receipt, with no extra numeric
replay. Main-run saved-array arithmetic stays inside the original active clock.

Decision: localization supports a separately frozen one-variable comparison
only if a repeatable mechanism emerges. A stronger readout than policy output
is not alone evidence for changing the head, critic, dropout or learning rate.
If results do not isolate a mechanism, state the limit and use the passed flat
reference for the next separately specified economic learning control.
