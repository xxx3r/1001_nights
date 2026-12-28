# EX0006DD · The Surfer Wakes Twice

**December 21 close · DD-00 FAIL. DD-01 through DD-04 NOT RUN.** The [December 20 protocol](PROTOCOL.md) remains the prospective snapshot. [Night Card](evidence/NIGHT_CARD.md) · [results](evidence/results.json) · [paired diagnostic](evidence/diagnostic.txt).

We gave the learner the name of each movement. Even then, it rarely reproduced the movement precisely. Each hit required normalized error ≤0.15. The first hurdle was 205 of 256 hits in each world.

| World | Initial | First four trained | Old after stage two | New after stage two |
|---|---:|---:|---:|---:|
|701|0/256|14/256|0/256|9/256|
|702|0/256|26/256|1/256|11/256|

Stage-one median errors fell from 0.6062 to 0.1993 and 0.6040 to 0.1983. Training hits were only 236/2048 and 299/2048. In a post hoc comparison 505/512 old errors rose and none of the 40 hits survived. The later hit came from a different case. Acquisition never qualified. No inference about replay efficacy or general forgetting. No blind data generated, no accepted writes or retuning.

## Custody and replay

EX0006DD_Qualification.zip SHA-256 647d066bd1d39dbed665b0a8eed7ee3df20e364ea618b3b76cd482dd2acbc725. All 26 extracted members retained including the manifest. Original freeze names verify.py at its pre-correction digest, now verify_original.py. Only the separate checker's broadcast indexing changed. Same assistant, separate calculations. From a disposable copy of evidence with Python 3.12 and NumPy 2.3.5 run

```sh
sha256sum -c MANIFEST.sha256
sed 's/  verify.py$/  verify_original.py/' freeze.sha256 | sha256sum -c -
python verify.py | diff - replay.txt
python diagnostic.py | diff - diagnostic.txt
```

All 25 manifest entries passed and both reports reproduced. The historical DD failure motivates a fresh comparison of conditioning mechanisms. [D remains closed separately](../2026-12-17-ex0006d/README.md).
