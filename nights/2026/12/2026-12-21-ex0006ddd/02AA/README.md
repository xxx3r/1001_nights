# The Interpreter

[Decision](NIGHT_CARD.md) · [Protocol](FREEZE.md) · [Costs and keys](COST.md) · [Paired outcomes](paired.csv) · [Geometry](geometry.txt)

The original EX0006DDD_02AA_The_Interpreter.zip SHA-256 is dcac3f347d3a554664af9ad384407277b2e7998c950b55810637d2f75d8714ee. Both 02A and 02AA preserve the original text and array digests. The original raw archives remain with the owner. In each directory use a fresh disposable copy, Python 3.12.16, NumPy 2.3.5 and SciPy. Verify text before rebuilding since timings will change.

```sh
grep -v '\.npz$' MANIFEST.sha256 | sha256sum -c -
sha256sum -c freeze.sha256
python run.py
grep '\.npz$' MANIFEST.sha256 | sha256sum -c -
```

Check any mismatch before interpreting results. Floating point implementations can differ. See [02A audit](../02A/AUDIT.md) for its secondary analyses.