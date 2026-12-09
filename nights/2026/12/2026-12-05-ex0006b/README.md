# EX0006b · Light Sleep: reproducible evidence packet
Run on CPU with Python 3.11+ and NumPy 2.3.5 (actual versions in results.json):

```sh
python run.py
python verify.py
```

The protocol was saved and hashed before the first execution. Running these commands replaces generated results in this directory; preserve the archived original if comparing platforms. The included trial CSV contains all scored decisions; sessions.json records seeds, binding assignments, order and query offsets. The verifier uses independent scalar arithmetic and the same NumPy SVD backend. Nonunique rank truncation can vary across backends, so secondary ties are explicitly allowed in verification. The check is not external human review or secure-process isolation.

## Results and accounting

| Arm | Orthogonal | Correlated | Session bytes |
|---|---:|---:|---:|
| Retained lookup | 3072/3072 | 3072/3072 | 1024 |
| Empty | 384/3072 | 384/3072 | 0 |
| M only | 1084/3072 | 1084/3072 | 256 |
| S only N8 | 3072/3072 | 3072/3072 | 512 |
| Rank-4 adapter | 1728/3072 | 3072/3072 | 512 |
| Combined | 3072/3072 | 3072/3072 | 1280 |
| One-pass S1 | 3072/3072 | 3072/3072 | 512 |
| S0 | 384/3072 | 384/3072 | 512 |
| S2 | 3072/3072 | 3072/3072 | 512 |
| S4 | 3072/3072 | 3072/3072 | 512 |
| Wrong associations | 0/3072 | 0/3072 | 512 |
| Stale (changed bindings) | 0/2976 | 0/2976 | 512 |

Each geometry has 96 sessions, each of 8 distinct binding cases with 4 arithmetic-query variants. Pooled results have the same denominators for every primary arm. Stale has no prior session on first session per seed. The wrong-label control is deterministic cyclic label permutation, not an independently random shuffle. All three seeds give 1024/1024 for S1 and S8 in each geometry. The primary gate was correlated S8 within 5 pp of retained reference and >=10 pp above empty with bounded state; observed gaps 0 and +87.5 pp. No tuning after results. The initial verifier was tightened to strict argmax for nonadapter arms after the first check; all experimental outputs remained unchanged.

| N | Orthogonal vector RMSE | Correlated vector RMSE | pair updates/session |
|---:|---:|---:|---:|
| 0 | 0.353553 | 0.353553 | 0 |
| 1 | 0.176777 | 0.255126 | 8 |
| 2 | 0.088388 | 0.186347 | 16 |
| 4 | 0.022097 | 0.098544 | 32 |
| 8 | 0.001381 | 0.027862 | 64 |

Adapter and combined construction use 64 pair updates plus one rank-four SVD; M-only and retained lookup require no delta updates. One-pass sees identical pairs and state budget but not equal operation count. Actual shared construction runs 64 updates for S depth snapshots and 64 for wrong-label control per session, 24,576 updates total and 192 SVDs, excluding separate verification and qualification. No timing or FLOP superiority claim. Reader scores are re-used across four offset variants, not four independent memory recalls.

Common public codebook 512 B. An illustrative conservative isolated-primary staging estimate is 3,968 B (512 codebook + 64 labels + 64 order + 512 one-hot values + 1,024 ordered replay pairs + 512 S + 1,280 temporary arithmetic allowance); the test driver additionally keeps five depth snapshots, other arms, previous state, arrays for qualification and oracle, and logs. This is explicit-array accounting, not measured process peak; SVD workspace and Python object overhead unmeasured. The 1,280 B bound applies to retained session-state payload, not peak staging. A compact exact lookup for eight public keys could store just eight label integers, so S is not established to be a superior compression method. Rank-four SVD truncation has a degenerate cutoff in the orthogonal arm, so its observed classification performance is backend/basis dependent. Correlated rank-four classification accuracy does not establish exact vector recall or operator equality.

The toy retained-KV reference is a table, not an actual attention cache. Fresh offsets are generated after arm state creation; no future queries are passed to the writer. Eviction is a logical state-interface restriction, not secure physical erasure. The Ninth Memory, temporal addressing, selective forgetting and creative recurrence were excluded. No trainable neural teacher/student or durable parameters involved.
