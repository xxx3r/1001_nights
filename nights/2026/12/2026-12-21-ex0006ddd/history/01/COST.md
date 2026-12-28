# CPU accounting and reproduction
Float64, NumPy 2.3.5, single OpenBLAS thread. Per query, excluding bias adds and routing. Counts for neural arms are dense forward MACs (including both zero branches), tanh evaluations, and stored model scalars. All except T are fitted. Model bytes = 8 × scalars. Adam first and second moments add 16 × scalars during training for A/B/Pad/C/Ct/D. E optimizes one expert at a time (16 × 20752 bytes for live moments). No replay buffer. Dataset storage 2048 × 33 × 8 training bytes per world incl. float rule index, 1024 × 33 × 8 for blind evaluation. Solver scratch, interpreter overhead and peak RSS unmeasured.

| arm | MAC | tanh | scalars | median fit ms | median batch 64 µs | median scoped Q64 ms |
|---|---:|---:|---:|---:|---:|---:|
|A compact|41984|512|21264|393.48|241.55|415.70|
|B gain|41984|512|21264|397.90|263.78|421.14|
|Pad|106496|512|53520|730.05|487.41|753.79|
|C linear|432|0|432|32.34|9.13|53.30|
|Ct nonlinear|432|12|432|33.11|11.23|52.18|
|D basis|1296|0|1040|42.69|20.69|66.52|
|E experts|40960|512|83008|395.53|308.89|420.85|
|F least squares|256|0|1024|1.11|25.81|20.28|
|R ridge|768|32|3072|0.82|57.29|20.34|
|T privileged|768|48|1024|0.02|71.99|3.01|

One direct prediction per fitted arm. T uses three recurrent steps. B adds 256 gain multiplies per request and C/Ct add 12. A/B MACs match, elapsed batch times differ. Q64 scope defined in FREEZE.md. Training data charge includes generating all 2048 teacher labels (6144 recurrent steps), not 2048 calls per epoch. Test panel generation common to all (1024 labels). T has direct operator access. Solver times include numerical fitting, no claim of matching solver FLOPs. Per-world JSON contains train/test errors, timings in CPU seconds, Jacobian variation and swap counts. NPZ contains x, y, rule in tr/test, matrices, predictions and hits.

Verify with sha256sum -c MANIFEST.sha256 then python verify.py 3101 3102 4101 4102 4103 4104 4105 4106 4107 4108. Run python report.py and python overlap.py for summaries. In a disposable copy python run.py regenerates fixtures, fits and scored outputs, replacing JSON and NPZ. Times vary. Use original hash receipt before regenerating.
