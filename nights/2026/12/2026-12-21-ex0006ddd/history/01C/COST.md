# Timing and reproduction

CPU process time, float64. Median milliseconds across eight worlds. The total is the median of per-world totals. Label cost includes generation of 2048 training starts' responses for one transition in A, three elsewhere. Starting input sampling excluded. Independent check charges one forward replay and scoring per fitted arm. Batch is 64 queries (16/rule), mean of 20 measurements. Total excludes disk, test generation, shared teacher checks, diagnostics and development. Times are environment-specific.

| Arm | Fit | Batch | Total |
|---|---:|---:|---:|
| A |1.88|0.029|8.64|
| B |307.57|0.041|316.39|
| C |335.78|0.024|344.11|
| D |664.53|0.024|672.46|
| E |353.78|0.027|363.92|
| F |42.16|0.024|50.42|
| G |321.05|0.027|328.54|

All arms deploy four 16×16 matrices, 1024 doubles (8192 bytes), three updates, 768 forward MACs and 48 tanh evaluations per query. Adam stores another 16384 bytes of moments. Each Adam arm sees 32768 training cases including repeats, three forward and backward steps per case. E adds a training-only projection of 192 doubles. D uses 16384 additional state coordinates and as many dual coordinates per rule solved sequentially, excluding solver workspaces. Across 32 blind rules D used 3531 function/gradient calls vs 1019 for F, each on 512 cases. D's logs also include continuation checks and executed rollouts at the end of each stage. Training CPU times include these computations. No matching of wall time claimed. A and endpoints have equal counts of observed target vectors at different horizons. C/E have three times the observations. Raw per-world costs and termination messages in JSON. Stored shooting variables are scaled by 16 to recover states.

From an extracted copy run:
```sh
sha256sum -c MANIFEST.sha256
python verify.py 7101 7102 8101 8102 8103 8104 8105 8106 8107 8108
python audit.py
python report.py
```
The report script regenerates paired.csv. Retraining with python run.py in a separate disposable copy replaces original NPZ and JSON outputs. Timing and numerical rounding vary. NPZ keys x,tr,test,true are inputs and full traces. U and P specify teacher coefficients. A through G contain fitted operators. Letter + pred holds scored paths. See freeze and code for exact inputs used for each fit.
