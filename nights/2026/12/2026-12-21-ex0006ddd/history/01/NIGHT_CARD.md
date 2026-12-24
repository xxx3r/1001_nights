# EX0006DDD-01 · The Movement
December 21, 2026 · AI-only practice D · closed FAIL on joint criterion. Comparison PASS, acquisition FAIL. No next stage. [Freeze](FREEZE.md) · [All paired worlds](paired.csv) · [Costs](COST.md).

Can rule-specific gains teach a shared residual network four precise movements? Rival: compact concatenation fits just as well. Under this budget that rival lost. The simple per-rule solver remained competitive. No conclusion about learning the rule identity from examples.

Two development worlds passed the instrument checks. Ten arms including privileged teacher, 8 fresh test worlds × 4 rules × 256 singles = 81,920 scored arm-queries, no invalids. Worlds are replication units. Each world required ≥820 hits and ≥52 over compact A. Threshold is full-vector normalized L2 error ≤0.15.

| World | A compact | B gain | B minus A (pp) | F least squares |
|---|---:|---:|---:|---:|
|4101|19|669|63.48|663|
|4102|6|679|65.72|674|
|4103|2|665|64.75|674|
|4104|2|625|60.84|610|
|4105|4|652|63.28|653|
|4106|1|657|64.06|653|
|4107|1|632|61.62|644|
|4108|0|650|63.48|638|

B reached 61.04–66.31%, worst rule 133/256, worst world-family 302/512. Training 72.85%. No fitted arm qualified. Padded DD 536/8192 versus compact 35. Padding changes Xavier scale and training trajectory. The stronger reference still trails B in every world. Context swaps yielded zero hits for B. Mean adjacent-context origin Jacobian distances were 3.591 for A and 4.608 for B. Both use context. The affine cancellation proof cannot explain failure by itself.

**Post hoc, descriptive.** B vs F ranged −12 to +15 hits. B did better on dense queries (63.48 vs 57.45%), worse on sparse (64.18 vs 69.73%). Median errors 0.13867 and 0.13874. Of 8192 cases, 4620 both hit, 609 B only, 589 F only, 2374 neither. An impossible perfect chooser restricted to these two complete outputs would score 5818/8192, below the aggregate necessary for the gate. This says nothing about blending or learning new outputs. Shared misses do not prove a common mechanism.

No collapse or comparative advantage claim for all networks. C/Ct had zero hits under a much smaller rank budget. D's algebraic flattening reproduced it. E used independent parameters and equal total examples. No causal claim for architectural differences outside the matched pair. No chains, JEPA, updates across tasks or retention tested.

Separate NumPy forward scorer rechecked 10 worlds with identical hit counts and predictions within 1e-8, including teacher recurrence in factored form. Same assistant and shared stored fixtures, no independent training replication. Local pre-run hashes, no external timestamp. No tuning. Full elapsed minutes unrecorded. Suggested fresh question: does fitting one shared nonlinear step and composing it three times improve on a one-shot fit given final labels only? Charge all steps and compare a compute-matched untied control.
