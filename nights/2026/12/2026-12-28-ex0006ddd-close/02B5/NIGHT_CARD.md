# EX0006DDD-02B⁵ · Is the Wave Rideable?
26 December 2026 · AI execution D · Closed within four-hour ceiling · **Compound FAIL**

The surfer had eight opportunities to look. We first asked how often a better surfer would need to look. Then we let a planner see the future. Finally we went back to each failed start and asked whether there was any permissible way through. [Protocol](FREEZE.md) · [Audit and reproduction](README.md) · [References](REFERENCES.md).

Eight familiar worlds. DI and EI share 1,024 fresh starts per world, giving 16,384 correlated student–start trials per geometry. The unit of replication is a world. Each cell requires 820 whole successes. Entry at step 3, landing at step 48, at least 44 acceptable post-correction frames out of 48, no deviation over 30% and no stop. Acceptable means L2 error at most .15 times max(1, initial norm). The sphere holds initial norm constant. The cap limits it to six. Both change the underlying dynamics.

## 01 · The Perfect Surfer — control PASS, eight-look qualification FAIL across both geometries
Perfect full observation after every step solved everything. This replaces the predicted state with the answer. The more informative result is the least frequent passing periodic schedule tested. Both environment and student mattered.

|Geometry|Sensor|Period|Looks|Bytes|Worst hits /1,024|
|---|---|---:|---:|---:|---:|
|Sphere|16 exact|6|8|1,024|921|
|Sphere|8 exact alternating|3|16|1,024|1,002|
|Cap|16 exact|3|16|2,048|1,000|
|Cap|8 exact alternating|2|24|1,536|845|

No noisy overwrite schedule passed. The half-sensor mask alternates by observation here. In planning it alternates by window. These are tested periodic bounds, not global minimum rates. Period six on the sphere gave 15,665 whole successes after correction versus 11,967 using the immediately preceding estimates on those same trajectories.

**Exploratory follow-up.** With all sixteen noisy readings at every step on the sphere, full overwrite gave 6 whole successes. Incorporating 25% of the innovation gave 16,163, minimum 1,002 per cell. Same standard deviation .2 and same draws. On the cap this blend gave 8,400, worst 422. This comparison spends 6,144 bytes per path versus a maximum 512 in the old planning menu. It was chosen after seeing the overwrite failure. Confirm on fresh fixtures.

## 02 · The Long Wave — FAIL
Privileged beam search with cumulative cost and priority for still-viable prefixes. Same five continuing actions at every window. A stop disqualifies the path, so reachability search omits it. A separate historical local oracle retained stopping. Chunks commit their best path at each boundary. More lookahead also spends more compute.

|Chunk length|Sphere successes|Capped successes|Branches per start|
|---|---:|---:|---:|
|6|1,575|12|40|
|12|2,174|21|80|
|24|2,606|24|100|
|48|2,797|28|110|
|48 random pruning|477|1|110|

Full search here means horizon, not beam completeness. The matched random arm spends the same expansions per depth. The continuous fixed-early shooting diagnostic compared 32 Adam iterations each. Snapped single shooting achieved 49/1,024 on the sphere and penalized multiple shooting 44/1,024. Both got zero on the cap. Boundary gaps persisted, so only replayed feasible dynamics count. This restricted comparison does not evaluate PALM itself.

### Post-run finite reachability audit
One frozen action stream has eight decisions with five continuing choices each, or 390,625 possibilities. A failed entry, severe deviation, or fifth missed frame cannot be repaired under the scoring rule. Pruning those prefixes cannot remove a whole success. We stopped searching a start after finding a witness. A first traversal left 431 cases unresolved at a frontier limit. A second traversal in latent coordinates resolved them, rechecked exclusions and replayed every positive witness. No unresolved cases remained.

|Geometry|Witnesses|Excluded|Best cell /1,024|
|---|---:|---:|---:|
|Sphere|3,559|12,825|328|
|Cap|45|16,339|7|

This is a numerical ceiling for each frozen student, start, realized noise tape, intervention menu and scoring rule. It is not a proof about unseen waves or other controllers. Even a clairvoyant planner cannot meet 820 in any tested cell under this menu. The 48-step sphere beam found 78.59% of these witnesses. These labels are retrospective and include future noise. They cannot serve as an online abstention rule.

## 03 · The Mirror — FAIL
Two hypothetical first windows per sphere trial, compared with waiting. An external learned predictor sees the resulting student state, rule and branch. It forecasts the frozen controller's second choice. The simulator separately scores the consequences. The copy replayed the controller exactly. This is an action-prediction test with privileged simulated history, not an architectural demonstration of self-awareness.

|Diagnostic|Hits|Total|
|---|---:|---:|
|Uniform training, action forecast|28,824|32,768|
|Calibration frequency|28,550|32,768|
|Repeat action from wait history, post hoc|31,809|32,768|
|Uniform on changed decisions only|428|959|
|Own choice improves next-window cost over waiting, sign forecast|17,205|32,768|
|Best of three earlier branches, uniform|8,518|16,384|
|Best earlier branch, calibration frequency|8,867|16,384|
|Separate version-disagreement head, exploratory|28,907|32,768|

Uniform Brier loss .1903 beat the frequency baseline .2322 but missed the required accuracy gain. A copy of the shuffled policy agreed with the original 28,550 times. The prior for disagreement alone got 28,550 hits. Changed histories were uncommon, so a future study should report balanced and natural frequencies separately. Hindsight compares only waiting, early direct and late blend followed by the policy, over twelve frames. A hypothetical stop incurs the second window's cost. No claim about complete 48-step improvement.

## Curriculum diagnostic
Each arm accessed 256 calibration starts in eight rounds. Each label covers both hypothetical histories. Error-priority training gave 28,892 hits, progress 28,799 and measured local gap 28,849 against 28,824 uniform. The error arm won on hits in only 6/16 cells. Mean of the worst subgroup Brier scores was .3069 for error versus .3059 uniform. Adding 64 irrelevant features worsened this to .3239. The known mask removes synthetic noise. No learned mask or paper replication. No curriculum winner established.

## Next discriminating experiment
Freeze capacity first. Start with the exact-sensor positive controls. Sweep sensor noise and correction strength at identical byte budgets. On a new set of noise tapes train a predictor of success probability and intervention value, with separate matched pairs for every changed action. Charge simulation. Keep knowledge of future noise out of the live policy and reserve the present witnesses for development.
