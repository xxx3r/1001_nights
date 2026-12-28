# EX0006DD • The Surfer Wakes Twice • 21 December 2026
DD-00 qualification FAIL. DD-01 through DD-04 NOT RUN. Closed without tuning. Assistance D, AI-only practice. No blind fixtures generated. No accepted writes. Training and process probes took 4.44 s including startup, excluding independent checks. Full session duration unrecorded.

Can a shared network preserve four nonlinear rules while acquiring four more? First require successful acquisition with the true rule given. See PLAN.md for prediction and interpretation. A hit requires Euclidean output error divided by max(1, target norm) at most 0.15. 64 validation singles per rule. No missing outputs.

| World | Initial first four | First four after training | Old after stage two | New after stage two | Combined |
|---|---:|---:|---:|---:|---:|
|701|0/256|14/256|0/256|9/256|9/512|
|702|0/256|26/256|1/256|11/256|12/512|

Both miss 205/256 already at stage one. Initial medians 0.6062 and 0.6040 fell to 0.1993 and 0.1983. The model learned approximate outputs. Even the original training rows yielded only 236 and 299 hits out of 2048 respectively. Generalization alone cannot account for low precision. Descriptive paired audit (post hoc): old errors rose on 505/512 validation inputs after stage two. None of 40 earlier hits survived. The one later hit was a different input. These are repeated observations in two development worlds. Acquisition was insufficient for the planned retention claim. No causal replay comparison, inference-from-examples test, lifecycle result or demonstration of impossibility.

Exact zero, clean subprocess prediction, reversed order, interrupted staging, byte and output rollback passed on development shadows. This tests process separation without OS sandboxing. The trainer can access development arrays. No production isolation claim. Gradient directional discrepancies below 4e-12. Independent scalar teacher checked 1024 distinct validation entries. Separate forward and scorer reproduced all counts and trained predictions within 1e-8. Same assistant. Original checker stopped on context bias broadcasting. Only checker indexing changed from W[16+j].T to W[16+j][:,None]. No model, seed, threshold or result change. freeze.sha256 refers to the pre-run version retained as verify_original.py. Local hashes have no external timestamp.

Python 3.12.16, NumPy 2.3.5 CPU double, single OpenBLAS thread. Run sha256sum -c MANIFEST.sha256, python verify.py and python diagnostic.py in extracted directory. To reproduce training in a disposable copy run python qualify.py > results.json then python verify.py. Timings and process IDs vary. Fixtures store x, target and rule in that order. Predictions use validation order. No optimizer state saved.

Future question only: under a matched budget, can explicit multiplicative interaction between rule and input improve first-stage precision over concatenation? Hold oracle information and accuracy threshold fixed. No new night authorized or run.
