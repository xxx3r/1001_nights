# EX0006DDD-02BBB · The Three R’s
December 24, 2026 · AI execution D · Compound FAIL · Closed early within a four-hour ceiling. [Protocol](FREEZE.md) · [Reproduction](README.md) · [References](REFERENCES.md)

**The skateboarder landed. Did they stay on the rail?** Among 16,384 paired student–start trajectories with learned timing and noisy half observations, 15,844 ended within tolerance at step 48. Just 237 stayed within tolerance after every step. Of the finishes, 15,607 followed an earlier miss. Endpoint success is compatible with extended periods of error.

Eight previously trained worlds, two fixed students per world, 1,024 new starts per world shared across students. Frozen alternation of four possible rule pairs. Calibration uses 512 original training starts per world with new long teacher labels. No update to recurrent weights. One observation per six steps, except the no-look and privileged oracle controls. Independent unit is the world. A hit requires L2 error ≤ 15% of target norm with a unit denominator floor. Each required student, world and horizon needs at least 820 hits out of 1,024.

## 01 · Release — FAIL
Without correction, estimate risk of missing at the end of the next six steps. A clipped ridge forecast using current state, rule and predicted motion had mean Brier loss 0.04208. The calibration frequency at that elapsed time scored 0.03909. Lower is better. The learned forecast lost in all 16 student–world comparisons. By step 18, 99.13% were missing. A low late Brier score is easy when almost everyone fails. At the first six steps alone the losses were 0.26647 and 0.24812. This test does not establish risk prediction after a correction.

## 02 · Relax — FAIL
Noisy half observations at the third step of each six, alternating coordinate halves. The trained matrix uses the innovation on eight measured coordinates to estimate a correction on all sixteen. Direct overwrite changes only the observed half. Exact full overwrite is a privileged control with twice the observed coordinates and zero noise.

|Steps|Trained correction|Direct overwrite|Scalar gain|Exact full overwrite|
|---|---:|---:|---:|---:|
|12|24.54%|22.12%|19.56%|99.58%|
|24|45.00%|48.05%|12.51%|99.95%|
|48|92.32%|93.26%|32.86%|100%|

The trained correction beat direct overwrite by at least 52 hits in only 2 of 48 cells. Across 131,072 observation events the trained correction turned 65,424 current misses into hits and 99 current hits into misses. Direct overwrite produced 62,685 repairs and 6,831 newly damaged hits. These are within-policy threshold crossings on diverging histories, not causal matched comparisons. Preserving a current hit does not guarantee a better finish.

## 03 · Refocus — FAIL
A ridge scheduler chooses between step two and step four before each window. It sees only the current estimate and rule-derived features. The same trained correction is reused for each schedule.

|Steps|No look|Random|Fixed two|Fixed four|Learned|Greedy oracle|
|---|---:|---:|---:|---:|---:|---:|
|12|5.68%|25.01%|18.96%|30.91%|30.39%|34.02%|
|24|0.16%|47.00%|32.65%|60.99%|60.28%|61.12%|
|48|0.02%|91.75%|86.03%|96.75%|96.70%|96.61%|

The scheduler chose the later observation 127,797 times out of 131,072. Its advantage over fixed four ranged from −13 to +2 per cell. The oracle greedily minimizes this window's continuous relative error on its own history. It does not optimize the number of eventual threshold hits. Later looks also leave fewer steps to drift before scoring.

## The changing scale · exploratory audit
|Step|Median target norm|Median absolute error|Original hit rate|With each run's step-12 allowance|
|---|---:|---:|---:|---:|
|12|8.50|1.45|30.39%|30.39%|
|24|16.60|2.28|60.28%|1.94%|
|48|34.65|2.96|96.70%|0.49%|

The fixed allowance is a post-run sensitivity test. It is not the original verdict. The median trajectory missed 18 of 48 steps. Even successful finishers missed a median 17. At steps 45 and 46 the hit rate jumped from 69.62% to 99.37% around the usual observation. First misses are grouped by thirds as proxies, not distinct physical causes. Severity is a numerical margin, not injury risk.

## Next discriminating test
Freeze a scale-stable world and phase-balanced scoring. Train a model to predict the benefit of looking now versus waiting from the same corrected history. Give an offline policy and a fixed schedule identical observations and teacher-label budgets. Require improved time within tolerance and fewer severe excursions while retaining final accuracy. Evaluate on new worlds. The present experiment does not establish sleep-time adaptation or qualify 02C, 03, E or EE.
