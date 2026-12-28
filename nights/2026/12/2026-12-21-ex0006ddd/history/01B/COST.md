# Accounting and reproduction

Float64, one BLAS thread, NumPy 2.3.5. Scalar counts include canceled last bias. Adam holds two moment arrays per trainable scalar in addition to each model. E adds 192 frozen projection scalars at training. No episodic replay. Training fixture contains 2,048 × 4 × 16 doubles (1,048,576 bytes). Endpoint arms consume only starting and final states. Cost charges generation of all training traces to each method (6144 teacher steps). Common test generation, process startup, disk, development and post hoc analysis excluded. No peak RAM claim.

| Arm | Steps | Scalars | Model bytes | Adam bytes | Forward MAC per query | tanh values per query |
|---|---:|---:|---:|---:|---:|---:|
| A |1|21264|170112|340224|41984|512|
| B,D,E |3|21264|170112|340224|125952|1536|
| C |3|63792|510336|1020672|125952|1536|
| F |1|1024|8192|0|256|0|
| G |3|1024|8192|16384|768|48|

Neural block counts both the input and zero branch, each 20×128 + 128×128 + 128×16. Add 256 gain multiplies per block. Forward and backward per case = 120832 dense MACs per block plus 2048 for each noninitial input adjoint. For 512 batches of 64 this gives 3,959,422,976 MACs for A and 12,012,486,656 for B/C/D/E. E also pays four 16×12 projections per training example (25,165,824 MACs overall), plus covariance and eigensolve once. Excludes optimizer elementwise operations, biases and scalar reductions. G has three forward and two input-adjoint 16×16 products plus three per-step matrix gradients accumulated using four-way one-hot einsum. F solves four least squares problems. Actual training CPU times include all updates, tensor contractions and solver work.

Per-world JSON in seconds: labels + fit + check + q64 = total. Check includes separate arm replay and counts on full evaluation panel, excluding common teacher recheck. Q64 inference is average of 20 balanced batches of 64. Medians reported separately, no sum of medians. CPU samples are machine-specific. For C the same number of training examples is paired with three times the storage, so its comparison with B cannot isolate parameter count from sharing.

Check original integrity using sha256sum -c MANIFEST.sha256. Then python verify.py 5101 5102 6101 6102 6103 6104 6105 6106 6107 6108. Use python report.py and python diagnostic.py for summaries. To retrain run python run.py in a disposable copy. Outputs replace JSON and NPZ. NPZ keys train and test contain rule × case × time × coordinate. Keys Apred through Gpred are predictions and letter-plus-index arrays contain model parameters. U and P belong to the teacher. They are available to the checker only during evaluation. The fitting functions never receive teacher matrices.
