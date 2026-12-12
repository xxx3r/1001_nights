# C-01 | The Two Clocks — prospective protocol v0.1

**DRAFT / NOT RUN / not frozen.** This is one proposed bounded experiment, not a new architecture campaign. The original [c specification](../../11/2026-11-26-ex0006/EXPERIMENTS.md) proposes novel multi-step Rule-World tasks. For review, choose a transparent linear analogue as the first instrument; do not imply that this tests symbolic program synthesis. If this substitution is declined, freeze a symbolic instrument separately before any execution.

## Question and rivals

H1: extra offline work constructs a reusable transformation that lowers the awake iteration depth needed at matched functional accuracy on unseen queries. H2: extra offline work only improves reconstruction, exploits a narrow scorer, or shifts cost without lifecycle benefit. Report depth substitution and amortization separately. Neither requires beating an exact solver to qualify as a positive control; a claim of advantage over classical methods requires that separate comparison.

## Candidate mechanism (reviewable)

Use small fixed SPD systems A, dimension d, with fresh right-hand sides b. Experience contains calibration pairs (q_i,v_i) with q_i=A v_i; no future b or solution reaches sleep. All arms have the same disclosed A and calibration access; any arm discarding data does so by contract, not artificial denial of a baseline. Offline associative batch or sequential writer (choose one before freeze) learns approximate inverse S from those pairs. Start from a shared S0 (e.g. scaled identity, selected on development only). Use a fixed order or logged permutations; specify whether a pass means all pairs. Hold A fixed within a session and reset S between systems. Freeze the prepared S_N during awake queries.

$$x_0=0,\qquad x_{k+1}=x_k+S_N(b-Ax_k).$$

The residual obeys $r_{k+1}=(I-AS_N)r_k$; state error obeys $e_{k+1}=(I-S_NA)e_k$. Inspect spectra and residual norms, nonnormal transient growth, and accuracy at every exit. An iteration computes a real residual and correction, not repeated independent guesses. For N=0 use S0 (not automatically empty memory); include a zero/wrong/stale state diagnostic separately. Use full-space held-out b, not only the training direction; include hard spectral directions. A shuffled binding or mismatched system must preserve shape/budget but remove correct learned relationship. A direct inverse computed from A is a strong precomputation baseline, not a neural invention.

Independent oracle uses a separately implemented direct solve or known constructed integer x*, with b generated in a holdout-only evaluator. If using integer x*, candidate receives b but never x*; freeze rounding/tolerance and reject nonfinite, malformed and out-of-range outputs. Report exact decoded match and numerical error/residual separately; avoid correct-by-rounding claims of exact operator equality. No future query targets, development examples or evaluator feedback may be used to select S_N on holdout. Fixed test fixtures and oracle version hashed before execution; independent enumerated and analytic basis checks.

## Proposed matrix and scoring

- N in {0,1,2,4,8}, K in {1,2,4,6}; log every intermediate exit 1–6 including correct-to-wrong flips. If time requires reduction, freeze 2×2 N={1,8}, K={2,6} plus controls before seeing scores.
- Primary fixed contrast N8/K2 vs N1/K6; paired seeds 17,29,41. Proposed absolute floor 80% for both and deep-sleep accuracy no more than 5 pp below reference. Primary depth criterion: reference N1/K6 qualifies, N1/K2 fails the same floor or matched accuracy criterion, N8/K2 qualifies. Also require K_min to decrease on the common tested grid at the same fixed 80% floor; report each condition rather than selecting a favorable contrast. If N1/K2 already qualifies, primary substitution gate cannot pass. Do not change the task to force a gain after holdout.
- Separate proposed lifecycle gate: Q=16 fresh queries per prepared system (report also Q=1,4,64); N8/K2 must cost no more than N1/K6 including setup and actual operations. Claim strict savings only when strictly cheaper. Use per-system paired costs and accuracies, pooled counts plus per-seed results; uncertainty intervals clustered by system, not by correlated queries. Point-estimate thresholds are provisional; freeze how uncertainty affects verdict.
- Choose dimension, number of systems per seed, spectra/condition ranges, calibration counts, query generation/splits, initialization, writer variant, eta, representation dtype, error tolerances and operation units using analysis and a disjoint development set only. Report attainable accuracy and cost bounds prospectively to avoid the BB-02 impossible threshold. No holdout execution until freeze.

## Required comparisons

Same S0 and no additional offline passes; online-only Richardson or conjugate gradient with disclosed access to A; standard diagonal/Jacobi preconditioner; exact direct solve and reusable factorization/explicit inverse (charge construction, storage and per-query application); matched total-compute online condition including any setup; shuffled/stale S at matched storage; direct calibration fit when applicable. Count calibration generation if part of the mechanism; disclose common costs rather than quietly omitting differential ones. Any alternative with different state bytes is labeled and compared on a memory–compute frontier; do not call it memory-matched. Count all retained arrays, transient and persistent state, including baseline factors; report payload and process memory separately. Keep logical progression distinct from refinement (this solver has one logical solve per query, K refinement steps).

## Evidence and verdict

Report all 20 cells or frozen reduced grid, denominators planned/scored/invalid, all exits, residual and solution errors, held-out basis and foil checks, spectral diagnostics and raw costs. Record executed arithmetic counts (including matrix-vector/matrix-matrix costs and actual loop counts), measured CPU latency as secondary with hardware/dtype/threading and warmup policy, bytes, break-even Q and matched-compute results. No extrapolated timing presented as measurement. Primary depth gate and lifecycle gate receive separate pass/fail/inconclusive statuses; overall C-01 PASS requires both plus valid controls, FAIL for unmet criterion in valid run, INCONCLUSIVE for nondiscriminating invalid instrument, NOT RUN without valid trials. If standard solver dominates, report it plainly. No autonomous discovery, neural training, security, or general reasoning inference.

## Before running

Review/approve candidate linear analogue and metric. Freeze all missing numerical details, baselines, splits, oracle, gate arithmetic, malformed handling, time cap and immutable hashes. Build one CPU Python/NumPy instrument and independent checker; no new agent framework. Maximum 240 minutes per independent bounded session, no overtime; if no valid trial, preserve NOT RUN. Human should independently check a small recurrence or residual example and modify/test a component before claiming coding competence. This document is a design draft only, not authorization or evidence of execution. 
