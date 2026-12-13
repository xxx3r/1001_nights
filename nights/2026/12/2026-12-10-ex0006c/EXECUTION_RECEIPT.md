# EX0006c · Execution result and custody receipt

December 13, 2026 archival review of the December 11 experiment. The four files in the parent folder from PR #7 are the pre-execution design/learning snapshot, not the frozen execution contract. The scientific outcome below supersedes the prospective status for the executed instrument; do not alter the earlier snapshot or retrospectively apply its suggested 80%/Q16 settings. Actual freeze: 95% joint success, Q64.

**C-01 PASS (bounded linear instrument).** Local original archive EX0006c_two_clocks.zip: 12/12 manifest entries verified on Dec 13. Separate scalar replay on a disposable copy: 338,695 assertions, maximum output difference 3.552713678800501e-15, PASS. No rerun of the original experiment or modification of original data. This is a same-assistant independent computational method, not outside review.

54 SPD worlds, seeds 17/29/41, dimension 8, 64 unseen right-hand sides per world, 24 arms, 82,944/82,944 scored, 0 invalid. Joint success = all rounded integer coordinates correct AND relative solution L2 error <= 0.05. Primary minimum eigenvalue .35.

| Arm | Joint successes /1152 | Arithmetic cost Q64 |
|---|---:|---:|
| N1/K6 | 1152 | 91648 |
| N8/K2 | 1152 | 40448 |
| N0/K5 | 800 | 34816 |
| N0/K6 | 1092 | 43520 |
| Neumann N8/K2 | 1152 | 32768 |
| Direct inverse | 1152 | 9600 |
| Wrong pairs N8/K2 | 0 | 40448 |

Both primary conditions 384/384 per seed. Measured K minima at 95% for N=0,1,2,4,8: not reached,6,4,4,2. Lifecycle costs 2048+1400Q and 16384+376Q; equality at Q=14, 55.87% reduction at Q64. The direct inverse is much cheaper. N0/K5 already has 100% rounded accuracy, so continuous fidelity is decisive. Primary mean relative errors .010797 (N1/K6), .016026 (N8/K2); worst eigenbasis errors .034432 and .052213, so the latter does not certify universal 5% fidelity. Easy regime both pass; stress regime N1/K6 495/1152, N8/K2 260/1152, both fail the floor. No measured hardware acceleration, novel numerical solver, learned neural model, autonomous abstraction, or persistent consolidation.

Mathematical bridge: for orthogonal calibration V and Q=AV, symmetric A, B0=I and eta=1, B_(n+1)=B_n+(I-B_n A)A. D_n=B_n-A^-1 satisfies D_(n+1)=D_n(I-A^2). Awake correction x_(k+1)=x_k+B_N(b-Ax_k) gives error multiplier [(1-lambda)(1-lambda^2)^N]^K for each eigenmode. The clocks exchange depends on the spectrum and reuse workload, not a universal rate.

Human independently derived the single-key geometric recurrence and anticipated eta=1,2; stability proof assisted. Experimental implementation D. No independent coding mastery claimed. Historical A/B/BB verdicts unchanged. See [EX0006cc proposal](../2026-12-13-ex0006cc/README.md).

## Custody status

This is an archival summary, not a claim of complete remote evidence. Original archive manifest is pinned at [evidence/MANIFEST.sha256](evidence/MANIFEST.sha256). Complete original bytes must be imported from the supplied ZIP, not regenerated. Run from repo root: python nights/2026/12/2026-12-10-ex0006c/import_original.py c /path/to/EX0006c_two_clocks.zip . Then verify all 12 checksums, stage evidence, and commit on a separate custody branch. The same importer supports BB using the existing PR #6 manifest; switch to that branch first. No missing raw evidence may be silently replaced with reruns.
