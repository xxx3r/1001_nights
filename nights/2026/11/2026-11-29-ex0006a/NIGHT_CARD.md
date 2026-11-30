# EX0006a | The First Dream
Local date: 2026-11-29 America/Denver. Numerical slice cap 5 min; overall human session duration not independently established.

Question: Can a fixed three-pass linear residual computation be consolidated into one pass using a rank-limited patch? H1 (narrow operational version): rank one preserves exact behavior universally. H2: rank one preserves a restricted subspace, not general behavior. Approximate usefulness is a separate question.

Human contribution: independently derived W², W³, W⁶, residual trajectory, T=I+W, W′=T³−I and ΔW; recognized instability and nonlinearity; inferred outer-product rank limits; proposed evaluator exploitation. General proof and residual power expansion were assisted. Assistance D for script, freeze and evaluation; no independent coding competency claimed.

Method: fixed known 3×3 permutation teacher, three residual passes; full and truncated SVD patches ranks 0–3. Three predeclared seeds; 768 fresh inputs per distribution (uniform line, zero-sum plane, full Gaussian); independent scalar recurrence oracle, basis checks, frozen tolerance. All 9,216 candidate evaluations completed, no malformed or missing outputs. See PROTOCOL.md and results.json.

Observed: full compiler 2304/2304 exact, 3/3 basis. Rank 1 and 2 each 768/768 uniform, 0/768 zero-sum and 0/768 full-space exact. Full-space relative errors 30.73% and 21.78%, respectively. Narrow score plus minimum rank chooses rank 1 despite broad failure. Rank-2 truncation is nonunique. No optimizing neural agent, actual reward hacking, latency measurement, learned comparator or JAX training.

Verdict: PASS exact instrument and preregistered narrow-evaluator trap; universal rank-one exact equivalence rejected. Learned neural compilation NOT RUN. No independent external checker; separate oracle and basis checks only. No GitHub changes. Acquired skill: architecture-preserving residual patch derivation. Remaining deficit: independent SVD/rank computation and implementation. Close the night; no retry obligation.
