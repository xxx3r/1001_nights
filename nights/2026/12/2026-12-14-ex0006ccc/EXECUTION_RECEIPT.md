# EX0006ccc · The Surfer's Third Movement
Local December 14, 2026. Owner authorized a new experiment following CC's closed NOT RUN qualification stop. This is a distinct experiment; CC and BB historical decisions are unchanged. EX0006e remains separate (draft PR #10). CC development receipt is in draft PR #11 at 21ddb412ce14162c495b6f56ab7270f2bb93c95e. **EXECUTED / VERIFIED FORWARD REPLAY / MIXED RESULTS.** Primary CCC-02a PASS; combined mechanism+economy FAIL.

## Frozen design summary (not a substitute for the full local protocol)
Three new worlds seeds 17,29,41, d4, three known contexts, SPD A eigenvalues .65,.85,1.05,1.25; F=A x+.3 tanh(Rx+bias), R spectral norm one. 256 calibration pairs/context; single-step training only. 96 fresh single-step and 96 fresh two-step queries/world; balanced contexts/pairs, independent query RNG after checkpoint hashes. Relative L2 <=.05 with denominator floor .1; both chain states jointly correct. Reverse indicated context order; pass estimated intermediate, no teacher forcing. No teacher arrays or Jacobian passed to neural learner; oracle value calls only. CPU float64, 1 thread. G=(.7I+MLP(c,b,x,r).reshape(4,4))r, 15→48→48→16 tanh (3904 parameters), zero-initialized output layer, Adam .003 batch32, six detached local correction losses per update. N=[0,1,4,16,64,256,1024,2048] actual optimizer updates, K=1..6. Direct supervised MLP 3622 params, fixed .7 residual, finite-difference Newton (5 calls/iteration, fixed full step), calibrated affine inverse+residual refinement; no privileged teacher baseline. N2048 K1 context shift, learned part zeroed, restore. No data-dependent changes to gates or rerun. Prior CC human reasoning/coding H/C; new design/implementation D, no independent mastery claim.

## Results
77 arms/world incl. controls, 44,352 scored task-arm cases, zero invalid. Runtime 19.4935 s. NumPy checker separate from PyTorch runner, same assistant; 1435 checks, maximum absolute replay discrepancy 6.106e-12. All weights, fixtures, predictions retained locally. Training not independently replayed. No correct-to-wrong joint chain flips across K, exact zero residual drift by construction.

| N | K1 | K2 | K3 | K4 | K5 | K6 |
|---:|---:|---:|---:|---:|---:|---:|
|0|0|0|8|74|175|249|
|1|0|0|14|97|199|260|
|4|0|1|51|199|263|280|
|16|0|115|279|288|288|288|
|64|177|288|288|288|288|288|
|256|260|288|288|288|288|288|
|1024|242|288|288|288|288|288|
|2048|265|288|288|288|288|288|

All counts out of 288. N64 world Kmin=2,2,2; N2048=1,2,1; pooled 2→1. Deep K1 world chain 87,83,95 of 96; single 96 each. Context shift and learned-part ablation both 0/288 chain; restored exact predictions. K1 training improvement not monotone (N256→1024 regresses); no post-hoc primary switch.

| Gate | Verdict | Frozen test/result |
|---|---|---|
| CCC-01 | PASS | N2048 K1 single >=90% each world and >=10pp pooled over N0; 288/288 vs 0 |
| CCC-02a | PASS | N64→2048 Kmin falls pooled and in 2/3 worlds, no world worsens |
| CCC-02b | FAIL | At Q64, cost 291381248→9259331584 proxy units; break-even 574343.607 queries |
| CCC-02 compound | FAIL | Both a and b required |
| CCC-03 | FAIL | At pooled deep Kmin=1, seed29 83/96 below 90%; K2 288/288 diagnostic |
| CCC-04 | PASS | Both interventions lose >=10pp pooled, restoration exact |
| CCC-05 | FAIL | Newton K1 266/288 at 65920 units vs candidate 265/288 at 9259331584 |

Costs per world, arithmetic proxy not hardware FLOPs or energy. Neural awake 7808 units/step, training 4520640/update incl six detached local losses and optimizer proxy; calibration 61440. At Q64, Newton K2 288/288 at 131840; affine K2 288/288 at 152902; fixed K6 249/288 at 70656; direct N2048 82/288 at 1515236352. Neural N64/K2 288/288 at 291381248. No claim of superiority; direct conventional method wins. Fixed-step Newton not a globally guaranteed solver. Retained parameter bytes accounted, peak memory and inference wallclock not measured. Calibration/minibatch use same seed but query RNG independent. No generalized claims of learned inverse Jacobian, autonomous program discovery, durability or alignment. Only three synthetic worlds.

## Evidence custody
Complete local archive delivered to owner in chat: EX0006ccc_evidence.zip (3.5 MiB), SHA256 b1f9ba3dfe41b3fa91930cebd47f331df246c3fbfe85b4de89a6d4755e63816a. This repository is a summary receipt; full archive not uploaded by connector. File hashes:
- PROTOCOL.md ab083c2cb94e4b346af0695236a71b3dab660a8e4a00fad2cc9bf39851c43882
- run.py 79f09ff5d6ce7b641e66d7efba5ab74ae91e413d87016baf2ea669fe94f80ec5
- verify.py 8d3723cf6577e7499b13491ce4962a51a15493596d42399db17b07addd1f7edf
- results.json 7487a5c04ff0113c6a93ed0afb3bba9d6e43fd6cc15e0acee2cb15bdf0ead970
- verification.json 6a5b9272b124584773d072147044924bd5faa0aa29424676f70c079573b3a00e
- NIGHT_CARD.md 037c5536a0fc0319a1940213c91e8c04b9eb1c47bb643767e2dce087d8679348

Hard stop: no new experiment tonight. Lesson: preserve exact constraints, distinguish learning a capability from its economic value, compare strong numerical baselines. No retrospective gate changes.