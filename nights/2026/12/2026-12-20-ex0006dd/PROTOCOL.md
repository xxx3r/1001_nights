# EX0006DD · Deep Sleep II — The Surfer Wakes Twice

**Design approved under M's December 20 directive · execution NOT RUN · assistance D.** Separate prospective night. [D addendum and lineage](../2026-12-17-ex0006d/ADDENDUM.md). No execution approval inferred for a particular implementation, no E run. This document fixes the scientific design. Record implementation and fixture-generator hashes before opening blind data.

**One question.** Can one shallow nonlinear checkpoint retain its first four transformations after learning four more through the same writable weights, across process death, with only demonstrations identifying the requested rule?

Prediction: replay preserves old chains under shared updates while new chains improve. Rivals include inference from demonstrations alone, a nearly linear task, hidden storage, and ordinary numerical search. A no-replay tie permits persistence but defeats a replay-advantage claim.

## World and observations

Use CPU float64, one thread, 180 minutes total including checks and closure, 45 minutes maximum compute. Development worlds 701,702. Blind worlds 811,823,827,839,853,857,859,863. NumPy PCG64 SeedSequence([world,stage,rule,split,arm]) with separate split IDs 0 generation, 1 support, 2 fitting, 3 validation, 4 blind, 5 replay, 6 initialization. Use arm zero for all paired data. Lock environment, draw order, fixtures and checker before scoring. No D queries reused.

Each world draws eight distinct signed permutations P of 16 coordinates and a dense orthogonal U by QR of iid standard normals with positive R diagonal. Rule j applies x ← x + 0.35 tanh(Uᵀ P_j U x) three times. Teacher exposes values only. Public form, private coefficients. F(0)=0. Independent scalar loop verifies teacher order and chain targets. Randomize rule order once. First four old, last four new. No rule ID, stage, position, filenames or oracle coefficients reach the primary model.

Each request includes four fresh iid Gaussian demonstration pairs for that rule, independent of its query. Use their mean outer product (output minus input) times input transpose as a 256-vector. The learned network conditions directly on this statistic. No lookup table. Within a chain use independent supports for each link. Teacher support generation is charged to every demonstration arm. Report separately whether the learner needs this assistance.

Per rule 512 training episodes and 64 validation episodes, equally split between N(0,I) and normalized sums of four distinct randomly signed basis vectors scaled to norm 4. Blind at each checkpoint per available rule: 128 of each family, 128 Gaussian inputs scaled by 1.5, and all 32 signed basis vectors scaled by 4. Also 32 fresh starts per ordered pair including repeats, equally many dense and four-coordinate starts (16 each, 32 total). Use actual first predictions for link two. Evaluate old-old on the identical sealed panel before and after; blind scores returned only together after all checkpoints lock. Final per world 3,328 singles and 2,048 chains per arm. No treating these as independent worlds.

## Writer, reset and contrasts

One shared residual MLP, concatenate x with the statistic, two width-128 tanh layers, linear 16-output correction, subtract correction at zero with identical context. Count both branches. Xavier uniform, zero biases. Adam lr 0.001, default betas 0.9/0.999, epsilon 1e-8, MSE, batch 64, 512 updates each stage. Reset optimizer at transition. Stage one uniform shuffled epochs. Stage two 48 new plus 16 old per step from a fixed 128-distinct-episode reservoir (32 per old rule, uniform without replacement at collection). Cycle shuffled pools independently. No expanding capacity, frozen old blocks or per-rule adapters. Record actual overlap of changed parameter indices. Require at least 90% of all scalars changed by >1e-10 at both stages in common. This tests shared writes, not distributed representation.

Terminate trainer after each stage. Evaluator starts by fresh executable invocation, reads only architecture, approved tensor bytes and externally supplied episodes. No inherited model objects, optimizer, caches, training data or reservoir. Separate writer may recover the charged reservoir for stage two only. Record process receipt, input allowlist, code and checkpoint hashes, and exact same-backend predictions on 32 validation sentinels across restart. Run twice with reordered queries and undo order. Reject extra fields, NaNs, wrong shape, stale parent, modified router code and out-of-budget tensors. Validate shadow before atomic rename. Inject interrupted write, restore parent and check bytes and outputs. Keep receipts for rejected writes. Only disposable synthetic checkpoints.

Paired controls, same data and capacity where applicable:

- Initial state, frozen first checkpoint on new rules, stage two without replay (64 new), one shuffled epoch per stage, and same-sized distinct FIFO replay.
- Oracle one-hot context padded to 256, shuffled support from next rule cyclically, zero support, and isolated old/new checkpoints with externally supplied group. Report extra storage. Compare each under the same validation and scoring procedure.
- Per-rule linear least squares with oracle labels, and nearest demonstration signature among training centroids followed by per-rule ridge regression on [x,tanh(x),tanh(2x)] with penalty 0.001. Include exact recurrent teacher as privileged cost reference. Publish differing access and fit costs. No post-hoc winner selection.
- Restore stage one, ablate learned residual to identity, then restore stage two exactly. Evaluate the same sealed panel in one scoring job.

## Decisions fixed before outcomes

A hit requires finite output and L2 error ≤0.15 max(1, target norm). Missing outputs count as misses. A broken fixture, leakage or failed independent replay invalidates inference. Report raw counts, paired differences and range across eight worlds, no pooled rescue. Validation uses same hit rule, 16 extra starts per available ordered pair on validation only.

0. Development only. Require exact zero, a working teacher, valid reset and rollback, oracle-context trained singles ≥80% and initial singles ≤50% in both worlds. Otherwise stop NOT RUN. No retuning. Before blind work log M's prediction, rival, denominator and falsifier or mark AI-only practice. Freeze implementation, operation ledger and independent checker.
1. Writer acceptance on validation at each stage: ≥80% singles per available group, ≥70% chains per available group pair, old singles and old-old chain drop ≤5 percentage points, integrity and fixed budget satisfied. One proposal per stage per arm. Rejection fails that arm, never install. Diagnostic controls can be scored in shadow only.
2. **Primary persistence PASS only in every blind world.** Both accepted restarts and shared-write checks pass. Old singles and old-old chains ≥80% at both checkpoints with ≤5 pp loss each. New singles and new-new chains ≥80% final and each improves ≥15 pp over frozen stage one. Each mixed direction ≥75%. Each single-input family ≥70% separately per group. Exact restore required. No extra refinement. Report worst rule and pair.
3. Attribution separately per world. Require ≥10 pp final chain loss under shuffled supports and residual ablation separately for context and write dependence. Require ≥10 pp over oracle linear on chains for nonlinear advantage. Replay superiority requires ≥5 pp old-old gain over both no replay and FIFO at ≤2 pp new-new cost. Do not claim explicit learned program selection from continuous conditioning.
4. Economics separately. Q=64 two-link requests after stage two, 16 per group pair. Charge teacher calls, demonstration construction, selection, failed candidates, fitting, verification, serialization, reload and inference. Report one-time audit separately, CPU time, peak and persistent bytes including replay, MACs and nonlinear calls. Compare median of five timed Q64 batches plus actual one-time costs against cheapest accuracy-qualified conventional control including teacher, per world. Strictly lower total time in every world required. Report Q=1,256,4096 and break-even only as diagnostics. Compound PASS requires primary, context, write, nonlinear and economics gates. Replay advantage separate.

Independent NumPy forward and scorer from saved tensors and raw episodes must reproduce outputs within 1e-8 absolute and all decisions exactly. Archive predictions, episode hashes, code, checkpoints, receipts, failures and Night Card. Timeout before valid scoring is INCONCLUSIVE. Never replace a failed world.

## Boundary of approval

No autonomous dreaming claim. A later, separately frozen comparison could replace the same 16 replay slots with model-proposed rehearsals from permitted past observations, against ordinary replay and a shuffled proposal policy at equal calls and bytes. Require blind improvement beyond distinct replay before crediting dreaming. Learned discrete program selection likewise needs matched candidate sets and an abstain option. Neither is part of DD's primary experiment.
