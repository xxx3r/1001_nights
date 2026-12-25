# Reproduction and costs

Python, NumPy 2.3.5, SciPy import retained in shared generator, single BLAS thread. In a copy of the archive:
```sh
sha256sum -c MANIFEST.sha256
sha256sum -c freeze.sha256
python verify.py 9101 9102 10101 10102 10103 10104 10105 10106 10107 10108
python report.py
python diagnostic.py
python interaction.py
```
For retraining in a separate disposable copy run python run.py. It replaces checkpoints and times. NPZ keys X,Y,test,truth are starts and targets. u,P are teacher-only; M is reference recovery. Cell plus rate index (0=.003,1=.01) followed by parameter 0–4 gives U,L,W,G,V, suffixes pred,z,hits give outputs. The 28 development student fits and two solver references consumed about 8.72 CPU seconds of fitting. No test selection.

Each student has 3968 float64 scalars (31744 bytes, Adam moments 63488 more). No replay reservoir. X and Y per world 2048×4×16 doubles together. Training labels charge 6144 teacher steps per arm even though shared. One input encoding, three transitions, three decoded readouts = 11392 dense MACs and 288 tanh values per scored student example, 288 gain products when applicable. Reference 1024 scalars, 768 MACs, 48 tanh. All student fits use 32768 training examples counting repeats, all three transitions and full backpropagation. Times include the different target encoding work. Median scoped CPU ms including training traces, fit, arm forward replay and one 64-example batch are B 308.87, D 303.03, E 348.67, R 10.04. Excludes common generation of test data, independent teacher recheck, diagnostics, disk and development. Benchmarks are machine-specific, not a compression result. See summary and JSON for per-cell breakdowns.
