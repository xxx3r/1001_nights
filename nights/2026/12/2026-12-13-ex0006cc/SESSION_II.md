# EX0006cc · Session II: prospective qualification amendment
December 14, 2026 America/Denver. **PROPOSAL FOR REVIEW / NOT FROZEN / NOT RUN.** Additive to DESIGN.md; no retrospective changes, no E architecture imported. This records the human session and a prospective fix to the cost feasibility question before development or holdout. Owner requested return to CC and modify plan as needed. No training authorized by the amendment alone.

## Session I learning receipt
M attempted the exact error recurrence and Taylor expansion independently; final expression (1−ηF'(x*))e_k correct, with e_k/x_k and sign/approximation notation corrections supplied by assistant. Tanh derivative and Jacobian formalization assisted; matrix intuition, reverse order of inverse compositions, distinction between local convergence and logical completion, and shortcut/final-answer concerns independently articulated. Human-first mathematical discussion complete; I/H/C mixed, not independent proof of calculus mastery. Independent coding assessment pending. E (Accursed Memory) separately documented in draft PR #10; no tensor memory or protected critic in CC.

## Cost feasibility before training
For fixed chain length L, fixed per-refinement counted cost a, equal setup and one training block T, N1/K6 vs N8/K2 gives C1=T+6LQa and C8=8T+2LQa. Equality Q*=7T/(4La). For Q64, strictly lower C8 requires T/a < 256L/7. L=2 allows <73.143 step-equivalents per block; L=3 <109.715. Example (not measured): batch 32, six recurrent forwards per example, one optimizer step per block implies T/a≥192 if the training forwards cost the same arithmetic as awake forwards, even excluding backward/optimizer. At L=2, Q*≥168 in that illustrative case; actual cost likely larger. Training and awake counts may differ, so replace bound with explicitly derived implementation-specific counts, not measured latency or an assumed loop=FLOP. Do not choose batch size or arbitrary workload just to rescue a pass.

This exposes potential BB-like infeasibility in the candidate Q64 gate before any data. Preserve the original compound contrast and explicitly report its result. Proposed owner-review amendment: separate CC-02a (functional depth substitution) from CC-02b (lifecycle economics at Q64). CC-02a primary mechanistic test: candidate N8/K2 and comparator N1/K6 both ≥90% joint chain success, candidate no worse than 5 percentage points below reference, N1/K2 below 90%, Kmin decreases on fixed grid, and per-seed checks/invalid policy frozen prospectively. CC-02b reports strict cost decrease at Q64 and break-even; retain Q=1,8,16,64,256 plus 1024,4096,16384,65536 as sensitivity scenarios (not empirical deployment workloads). Report original combined gate as PASS only if both pass. If owner does not accept the split, retain original primary CC-02 in full; never convert economic failure to a compound PASS. Do not choose a new workload after results. CC-05 stays separate strong-baseline competitiveness.

## Minimal instrument and information contract
Start d=4, 3 known contexts, two-step ordered chains from single-step-only supervision. Hidden A_c,R_c,b_c satisfy original invertibility margin; development worlds distinct from held-out worlds. Fixed supplied context sequence, invert in reverse, pass estimates not true intermediate states. Train per world from calibration only; held-out worlds get their own fresh calibration under frozen hyperparameters (not zero-shot new-rule discovery). Development qualification may set width, LR, block steps and calibration count before freeze; declare candidate ranges and cap pilot attempts before looking at development; if reference cannot reach floor, stop NOT RUN/INCONCLUSIVE rather than weakening it on holdout. Do not generate holdout until design frozen, training checkpoints saved and hashed per world. Use disjoint calibration/query RNG streams, paired seeds 17,29,41; freeze actual worlds and sample sizes after feasibility. Primary original fidelity: relative L2 ≤.05 with explicit absolute tolerance near zero; all chain steps jointly correct. Shifted ranges separate.

Use original shared residual MLP G(c,b,x,r), x0=0, fixed parameters while awake. For training, residual evaluations require additional forward oracle calls at calibration-derived iterates: explicitly grant same public oracle access to all arms during preparation and inference, count calls and include arithmetic. Forward oracle returns values only, no hidden coefficients or gradients. Use detached oracle residuals and document the gradient policy (e.g. detach iterates between local supervised correction steps, train on x*−x_k targets with each exit supervised). Do not secretly backpropagate through teacher Jacobian. Alternative black-box finite difference is a counted baseline. No tensorization, new routing or consolidation in CC.

Check residual-zero drift: G(c,F_c(x),x,0) need not vanish in unconstrained MLP. Record diagnostic, also changed-residual foil and context swap/restoration; don't claim inverse-Jacobian mechanism from architecture. Correct-to-wrong exit flips recorded. Direct MLP c,b→x (same calibration, approximately matched parameters, full training cost frontier, equally informed access to oracle), N0 untrained, fixed-point online and finite-difference Newton/backtracking with all oracle calls and failed steps counted. If optional kernel/final-only comparator infeasible, label NOT RUN. Teacher privileged diagnostics separate. Score every planned chain, nonfinite/invalid fail closed, separate scalar generator/fixture and prediction/denominator checker, no human mastery claim from AI code.

## Human coding checkpoint (before implementation)
A(x)=x+1, B(x)=2x. For original x=3, forward A then B yields 8. Fix the order bug in this toy test; add an assertion proving the intermediate is 4 and that the wrong order is rejected. Explain why a test that only checks the final state can miss failures, and how all planned trials belong in denominator. Do not solve this in the AI instrument until human attempt (or record explicit delegation).
```python
def undo_a(y):
    return y - 1
def undo_b(y):
    return y / 2
def recover(y, inverses):
    states = []
    for undo in inverses:  # intentionally wrong for forward-ordered list
        y = undo(y)
        states.append(y)
    return states
assert recover(8, [undo_a, undo_b])[-1] == 3
```

## Stop
Next: human checkpoint, analytic cost preflight, bounded dev qualification, freeze exact gates/seeds/cost model, execution, independent checker, short night card, four-hour cap. No training, holdout, results, or main-branch changes in this amendment.
