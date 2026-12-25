# EX0006DDD-01C · The Broken Choreography
December 22, 2026 · AI-only practice D · CLOSED primary PASS. No DDD-02, DDD-03, memory or planning mission run. Local freeze, no external timestamp. Total session minutes unrecorded.

**Can endpoint-only fitting recover the actual transformations?** Yes, given the correct equation, number of iterations, rule identifiers and clean observations in these worlds. [Frozen rules](FREEZE.md) · [worlds](paired.csv) · [diagnostics](summary.txt) · [accounting](COST.md).

Four rules in each of eight blind worlds. Full-vector normalized L2 error ≤0.15, ≥820/1024 in every world, ≥52 more hits for a comparative advantage. B and G had identical zero initialization, batches, targets, Adam settings and 512 updates except learning rate .001 versus .01. G gained 362–436 hits per world over B. Eight worlds are the replication units. No invalid outputs in 57,344 scored arm-queries. All scoring used actual trajectories starting at the input. No training/evaluation overlap within rule.

| Arm | Endpoint hits /8192 | Worst rule /256 | Max relative matrix error | Matrices within 1% /32 |
|---|---:|---:|---:|---:|
| A inverse tanh + least squares on first transition |8192|256|3.63e−15 or less|32|
| B endpoint Adam .001 |5138|137|0.41681|0|
| C full intermediate supervision .001 |5295|139|0.41250|0|
| D multiple shooting |8192|256|4.17e−6 or less|32|
| E 12D projected intermediate supervision .001 |5013|134|0.41968|0|
| F endpoint L-BFGS |8192|256|4.85e−7 or less|32|
| G endpoint Adam .01 |8192|256|0.000718 or less|32|

A used privileged first steps. No saturation exclusions. All input designs full rank, maximum condition 1.423 or below. G and F pass the acquisition, operator and comparative criteria. C improved on B by 13–26 hits per world, short of 52. E trailed C everywhere. E is fixed PCA, not learned JEPA. D tied F at the accuracy ceiling and cost more. 123/128 D subproblems hit their iteration budget. Retained all subproblems. D's worst final training consistency RMS was 1.53e−7 or less. No claim of convergence from hitting the cap. Matrix fidelity exposes differences hidden by the threshold.

These observations isolate a step-size effect for the known-form model. They do not identify a unique inverse, establish a hard loss landscape or rescue prior general neural architectures. The three-step performer still requires all three steps. No compression claim. The old 01B verdict stands.

**Decision.** Known-form positive control qualified. Before interpreting an embedding experiment, require a trained, nonprivileged student to qualify on singles. Apply an equal development-only optimization budget to all student losses, lock the choice per arm, evaluate on fresh held-out worlds. Keep F as a privileged-form control. Test continuation from intervened states as well as output agreement. Retention and world-model claims await independent parent acquisition.

Original code and freeze matched. Separate factorized teacher and forward replay reproduced every trained arm's hit counts within the specified output tolerance. Post-run parameter audit verified 224 errors. Same assistant, no external replication or independent training replay.
