# EX0006DDD-02BBBB · The Whole Trick
25 December 2026 · D · Compound FAIL · Closed early inside four hours. The approved question was whether a policy trained offline on the consequences of alternative interventions could keep a learner on the rail. The rival was a fixed correction schedule. [Protocol](FREEZE.md) · [Replay](README.md) · [Story and sources](REFERENCES.md).

## 01 · The Rail — scale controls and short acquisition PASS
Eight familiar worlds and frozen DI and EI students, 1,024 fresh starts per world shared by the two students. Policy fitting excludes the evaluation world in each fold. Teacher scale checks and replay passed. The worst unaided three-step fixed-scale cell was 960 in the expanding and capped worlds, 989 on the sphere. The threshold was 820. The worlds share starts, and the 16,384 observations per environment are correlated. The independent unit is the world.

The fixed late schedule replaces eight coordinates with a noisy observation after step four in each six-step window. Score the same endpoint two ways, allowing 15% of either current or initial target norm with a unit floor.

|World|Current scale hits|Initial scale hits|Whole successes|
|---|---:|---:|---:|
|Expanding|15,917|0|0|
|Capped at 6|8,428|1,255|2|
|Initial norm preserved|6,455|6,455|76|

Even bounded states may expand from the starting scale. Exact norm preservation removes the discrepancy by construction. Projecting states also changes the dynamics. Only the within-row rescore isolates the measurement effect.

## 02 · The Grind — FAIL
Entry at step 3, landing at 48 and at least 44 acceptable frames are required. One error over 30% of initial scale permanently voids the attempt. These are synthetic rules. A deviation does not physically remove the agent, so later recovery remains observable. Abstentions never earn completion. No method cleared the whole-path gate in both stable environments.

On the sphere the late schedule won 6,455 endings against 5,948 for scalar correction at step three. Yet scalar correction won 673 complete tricks against 76. The strategies differ in timing and correction strength. For a timing-matched comparison, direct overwrite at step three got 6,379 endpoints, 73 whole successes and 3,523 severe breaches. Scalar correction had 4,032 breaches. Improving whole success did not guarantee fewer severe events.

## 03 · The Landing — FAIL
The offline policy forecasts six-step costs for waiting, four sensor/correction choices and stopping. It uses the same frozen students as the controls. Loss includes misses, severity, a severe-event penalty and observation price. The controller does not explicitly optimize the full 48-step conjunction. The oracle has perfect local information only.

|Sphere policy|Whole /16,384|Stopped|Severe breaches|Mean window loss|
|---|---:|---:|---:|---:|
|Wait|239|0|11,187|1.516|
|Late direct|76|0|3,299|1.026|
|Middle scalar|673|0|4,032|0.995|
|Shuffled replay|676|0|4,113|1.014|
|Paired replay|623|8,031|1,888|0.990|
|Greedy oracle|1,579|11,566|0|0.842|

Severe events can precede a stop. Exposure differs across policies. The trained controller took 76,231 looks on the sphere against 131,072 for fixed schedules. It predicted the sign of net late-hard benefit vs waiting correctly in 59.06% of its active decisions. Always forecasting no benefit would get 71.85%. This is a retrospective diagnostic on its own histories.

The learned controller stopped all expanding attempts and 16,318 capped attempts. Only one capped attempt qualified. In an exploratory rerun without the stop choice the trained policy obtained 4 capped and 744 sphere successes, with 13,057 and 3,708 severe breaches respectively. The local oracle without stopping got 1,579 sphere successes while breaches rose from 0 to 1,911. This is a simulator sensitivity check, not evidence for removing safeguards.

## What remains unknown
A weak forecast, poor action menu, partial information and a local objective can all limit success. Before training a larger model, measure a perfect-observation ceiling across observation intervals, then degrade sensing and compare short versus longer planning on identical prefixes. Track stops, qualifying attempts, costs and damage together. A useful recovery inside a failed attempt should have its own record. These runs do not qualify E, EE, Transfer, Dream or self-reflection.
