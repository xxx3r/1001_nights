# Replaying The Surf School

Start with NIGHT_CARD.md and FREEZE.md. Run from this directory with Python 3.12, NumPy 2.3.5, pandas 2.2.3, SciPy and Matplotlib. Use a working copy since scripts regenerate outputs. Verify the packaged files first.

```sh
sha256sum -c MANIFEST.sha256
for x in freeze parents relevant repeats teach; do sha256sum -c "$x.sha256"; done
export OPENBLAS_NUM_THREADS=1
python instrument.py parents
python relevant.py parents
python repeats.py parents
python teach.py parents
python report.py > summary.txt
python audit.py parents
python stress.py parents
python replay_stress.py parents
python witness.py parents
python figure.py
```

The frozen parents and selection are included. NPZ compression metadata, timing and numerical libraries may change file hashes on regeneration. Compare counts. The initial teaching launch encountered an eight-method versus five-strategy shape mismatch. The corrected script slices the five fixed strategies before scoring. initial_error.log and initial_teach.sha256 document the failed launch. The latter is historical and applies to the superseded script. No gate changed.

Each bank stores starts and outcome labels. Each school file holds fitted heads, sampling and primary decisions. The repeat files preserve fresh-noise labels. Instrument, curriculum (curr), mask and brave CSVs give per-world scores. The regime order is the Cartesian product (sphere,cap) × (1,3) × (16,8) × (.20,.05), last axis fastest, numbered from zero. Strategy order is wait, overwrite, quarter, half, variance. Tape 1 is primary. audit.py and replay_stress.py supply internal arithmetic and replay checks. stress.csv gives all 53 selected admissions. witness.npy contains their featured example’s 256 × 48 normalized errors. Raw data allow analyses beyond the frozen gates. Label these exploratory.

Observation payload counts float64 values only. It excludes indexing, policy evaluation, offline simulation and training. Wall times in seconds for instrument, relevance, repeats, teaching, audit and stress were approximately 36.3, 12.5, 14.8, 2.9, 8.2 and 6.8 respectively with local multiprocessing. These omit setup, other diagnostics, reporting and prior training. No lifecycle advantage claimed.
