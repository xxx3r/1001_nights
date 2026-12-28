# The Roads Not Taken · Reproduction
[Decision](NIGHT_CARD.md) · [Protocol](FREEZE.md) · [Per-rule rollouts](echo.csv) · [Readouts](change.csv) · [Codecs](codec.csv) · [Aggregate](summary.txt) · [Boundary crossings](flips.csv)

See #14 for the trained parents, #16 for development evidence, #10 for future paired memory and #15 for the map. Scope frozen in the first commit. Local program hashes precede scoring. No independent external timestamp or laboratory replication. Python 3.12.16, NumPy 2.3.5, pandas 2.2.3 and SciPy. Use a disposable copy, assertions enabled.

```sh
sha256sum -c MANIFEST.sha256
sha256sum -c freeze.sha256
python parents.py
python experiment.py parents
python report.py
python audit.py parents
sha256sum -c MANIFEST.sha256
```

parents.py retrains only selected 02AA test-world checkpoints using frozen development choices and checks raw hashes before slicing. The recorded evaluation reused existing slices with the same hashes. parent.sha256 is the upstream manifest. The 02B generator in original.py restores the old starts. selective.csv has zero-based within-world indices. The same assistant independently recomputed schedules, ridge solutions by augmented least squares, and serialized mixed, identity and PCA12 messages in audit.py. The other subspace controls share the main evaluator. Platform differences can change byte digests. Do not promote a failed replay.

## Budget and interpretation
The initial external timer was unavailable before execution. Shell timing in cost.log covers the successful experiment including data, training pairs, eigendecompositions, inference and CSV writes. Excludes upstream fits, audit and reporting. One BLAS thread. No lifecycle savings claimed.

- 01 uses actual prefix, suffix and reset suffix at every horizon. No parameter changes. Counts in echo.csv are out of 256. The dot column uses decoded prefix error and subsequent error increment. Lower is a directional prediction, not a measure of human style.
- 02 trains on 512 pairs per source and fork, generated once per student. Each fitted arm solves two 32 by 32 systems with 16 right-hand sides per source. Each readout stores 4 × 32 × 32 float64 entries, 32,768 bytes, and costs 1,024 multiply-accumulates per query beyond both original rollouts. Sum and difference residual targets have weights (1,1), (1,3) or (0,2) for endpoint, joint and difference objectives with ridge one. The untrained common correction is zero for difference only.
- 03 costs 128 bytes per full message. PCA12 uses 12 float32, a shared 1,536-byte basis and 384 dense multiply-accumulates for projection and reconstruction. Mixed uses 8 float32 and 8 signed int16 rounded at scale 1024, a shared 2,048-byte basis and 512 multiply-accumulates plus rounding. Identity can skip both matrices though the benchmark executes them. Scale and schema are fixed. No saturation observed. The wire savings exclude shared metadata. Per world, student and fork the training matrix has 2,048 rows. Supervision uses the leading eigenvectors of (ZᵀT)(ZᵀT)ᵀ. Witness weighting adds the uncentered second moment of the old failures to the ordinary second moment. The ordinary-row foil adds the same number of examples. Witness archive size is reported by wc -c selective.csv, plus access to the parent and deterministic generator. These are equal-message comparisons only.
