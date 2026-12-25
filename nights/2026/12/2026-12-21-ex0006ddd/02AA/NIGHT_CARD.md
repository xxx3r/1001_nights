# EX0006DDD-02AA · The Interpreter
24 December 2026 · AI-only practice D · closed. **Primary superiority FAIL. Paired acquisition PASS. Decoder-swap replication PASS.** 02A remains closed. No 02B/02C/03 run. M approved the follow-up. I fixed the arms, seeds and decision rules before generating outcomes. Local hashes, no external timestamp.

## Question and rival
Does training with an exact inverse make internal movement more accurate, or can changing only the readout account for an apparent improvement? All students learned a gain predictor using labels and four rule IDs. They never received the teacher matrices. Analytical reference R knew the equation. No temporal compression: every student still took three steps.

Two development worlds, eight fresh test worlds, 17 deployed arms including the privileged solver. 139,264 test predictions, no invalids, 8,192 per arm. The three inverse rereads are paired diagnostics, never extra independent trials. Hit = full-vector L2 error divided by max(1, target norm) ≤0.15. At least 820/1024 hits per world, at least 52 additional hits per world for superiority. Each world pairs a new rule set and initialization. Controls share data and initial functions within world. No population generalization from the counts.

## Decisions
- DI trained with detached latent targets and exact inverse scored 7034/8192. EI direct supervision with inverse scored 7087/8192. Both cleared 820 in all eight worlds. DI and EI worst rule counts 181 and 171 of 256. The gate is world-level only. DI minimum encoder/final entropy ranks were 15.66/14.05, average variances 1.04/1.39 or higher to rounding.
- DI versus independent reconstructed DH gained 180 hits overall (+2.20 pp), ranging from −12 to +80. Only one world gained 52. Primary FAIL. DI versus EI lost 53 overall, so no latent-specific gain. DI beat shuffled SI by 432–578 per world. SI selected a different rate and had low variance. This comparison does not isolate target alignment.
- The 02A exploratory swap replicated under fresh precommitment. Reuse exactly the same latent path and apply U inverse instead of L. All 24 comparisons improved. BH +265, DH +308, EH +267. Each swapped comparator passed all eight worlds. These groups share worlds. No extra training or change to internal states. In the post hoc case audit DH gained 381 formerly missed cases and lost 73 formerly correct ones. Do not assume every input benefits.
- DI versus DH read through the same inverse rule lost 128 total. DI achieved lower median error only once in eight worlds. No evidence here that inverse training itself improves the trajectory over this readout control.
- Orthogonal variants led descriptively. EO 7272, DO 7248, BO 7215. No substitution of the best test cell for the frozen primary pair. The physical-coordinate baseline DP was 6896. Removing reconstruction while leaving decoding independent reduced DH 6854 to DN 5974. Endpoint BH 6802 increased to BN 7154. A regularizer's effect depended on the training objective in this sample.

## Mechanism and limits
For row state z, encoder U and learned decoder L, zL − y = (zU⁻¹ − y) + z(L − U⁻¹). The first term is error relative to the chosen encoder coordinates. The second changes readout only. Squared errors include a cross term, so neither is an invariant causal percentage. See audit.py.

For orthogonal U, ‖z − yU‖₂² = ‖zUᵀ − y‖₂². Post hoc maximum absolute discrepancy <2.7e−14 over all orthogonal trajectories. Equal numerical distances do not imply identical learning dynamics. Targets are detached in D and its auxiliary averages all three steps; E averages decoded loss over the first two. The near tie alone cannot distinguish their mechanisms. Future tests should match step weights and isolate gradient routing.

## Next decision
Carry the predeclared DI/EI pair into a separately frozen 02B intervention test with identical prefixes and switched rules. Use orthogonal and fixed-checkpoint inverse rereads as comparators. Keep test performance of single movements separate from continuation. These are new qualified students, not a retrospective 02A pass. Neither universal superiority nor latent exclusivity was required for paired readiness.

## Evidence
Read FREEZE.md, paired.csv, scores.csv, summary.txt, geometry.txt and COST.md. In tables first letter B/D/E = endpoint/latent/direct, second N/H/I/O/P = independent without reconstruction/independent with reconstruction/inverse/orthogonal/physical. SI shuffled, R reference, * inverse reread. Pre-run hashes passed. Separate prediction replay on all ten worlds checked teacher traces, latent and output paths, hit counts and inverse reads. Largest directional gradient discrepancy <9e−12. Same assistant, separate code, no external replication. Actual total session minutes unrecorded.
