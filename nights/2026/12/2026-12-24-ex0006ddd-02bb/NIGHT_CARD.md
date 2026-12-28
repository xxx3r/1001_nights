# EX0006DDD-02BB · The Roads Not Taken
December 24, 2026 · AI execution D · Compound FAIL · [Frozen design](FREEZE.md) · [Replay](README.md)

When the goalie concedes, the next shot still matters. Release, relax, refocus gives us three questions. Which error can we stop carrying? What part of the state remains reliable? What evidence anchors the next move? Our perfect midpoint reset supplies that evidence from the teacher. A live learner must earn it.

## 01 · The echo of a mistake
**Directional prediction PASS. Long-horizon qualification FAIL.** All 16 ordered pairs on 1,024 fresh starts per student and familiar world, including four repeats. Each source has 256 starts, shared among its destinations. Repeats contribute 16,384 endpoints per horizon. Each varying schedule contributes 49,152. Percentages are descriptive, with eight paired worlds.

|Steps|Repeat|Switch once|Alternate|Alternate after accurate midpoint reset|
|---|---:|---:|---:|---:|
|3|86.02%|97.31%|98.12%|100%|
|6|26.59%|33.95%|45.88%|99.20%|
|12|2.17%|1.78%|5.64%|54.88%|

At 12 steps a single switch reduced mean absolute error from 3.327 to 2.535 and the mean inner product of prefix error with subsequent error increment from 1.756 to −0.026. Both declined in each student and world. Repeating a rule can align errors. A switch still scored fewer hits overall at 12. Relative thresholds depend on target scale and the distribution of errors. Absolute error alone cannot rank these policies. Style, subjectivity and a causal account of interference are open.

## 02 · The difference between futures
**FAIL.** Fresh three-step starts, two fork times, one cyclic successor. A paired readout sees both model predictions. Joint training gave 30,650 correct pairs out of 32,768 observations (93.54%) but only 5,976 accurate differences (18.24%). Endpoint-only correction gave 5,903, change-only 5,931 and raw 2,144. Joint minus endpoint varied from −5 to +12 change hits per 1,024. The minimum required gain was 52 in each cell. Mean joint change cosine was 0.9794. Direction alone is insufficient for DDD-03. These paired corrections require both futures at inference and cannot stand in for a one-branch policy.

## 03 · The protected possibility
**Qualification FAIL. Equal-byte advantage over PCA12 supported. Memory advantage FAIL.** Both futures had to hit. Each row uses the same 32,768 paired observations across student, world and fork. The unit of replication remains the world.

|Message|Bytes|Both hit|Worst /1024|
|---|---:|---:|---:|
|Original|128|27,846|809|
|Random 12|48|104|1|
|PCA 12|48|441|4|
|Supervised 12|48|430|3|
|Witness-weighted 12|48|338|4|
|Matched count foil 12|48|281|1|
|Raw coordinates mixed precision|48|27,843|809|
|PCA coordinates mixed precision|48|27,849|809|

Mixed PCA beat PCA12 in all 32 comparisons. Its two individual branches cleared 820 everywhere. The conjunction failed, including 809/1024 in EI world 12102 fork one. Even the original had a minimum of 809. The plain identity basis came within six pooled hits of mixed PCA. Retaining all directions at lower precision appears sufficient on these data. No superiority claim for a learned basis.

The 260 development witnesses improved joint counts by 57 pooled over the equal-count foil, varied from −13 to +12 per cell and underperformed ordinary PCA. This tests one way to weight subspaces. It leaves contextual replay and retention open. The foil draws balanced training rows, so source and selection both differ.

Mixed PCA lost four and gained seven compared with full precision. [All 11 crossings](flips.csv) were tiny. For DI world 12101 fork one row 724 the switch moved from 14.9973% to 15.0011%. Keep the continuous margin alongside the binary flag. Repeated observations of the same start must stay in the same partition.

## What to do next
Separate lost directions from rounding noise. Compare precision budgets against a low-dimensional task where some directions really are irrelevant. Test intermittent, noisy observations against the perfect reset and no reset. Keep 02C, 03, E, EE and Transfer prospective. No theorem about ATG or general model compression follows.
