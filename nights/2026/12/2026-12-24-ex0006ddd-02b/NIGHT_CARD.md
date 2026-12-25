# EX0006DDD-02B · The Invisible Choreography
24 December 2026 · AI execution D · Compound FAIL

A dancer finishes a familiar phrase. Someone asks whether they could still have turned left on the second beat. Watching the finish alone cannot answer that question. Tonight we rewound to the same internal state and asked for both endings.

## What the dancer could do

Two frozen inverse-decoding students from 02AA, DI with detached latent supervision and EI with direct intermediate supervision, faced fresh starts in eight previously seen worlds. Each row below reports pooled hits out of 8,192 for forks after steps one and two. Every required cell needed 820 of 1,024 in each world at relative error at most 15% with a unit denominator floor. The same unchanged trajectory appears twice. These are paired observations.

| Test | DI | EI |
|---|---|---|
| Continue | 7025 / 7025 | 7082 / 7082 |
| Switch to next known rule | 7970 / 7970 | 7977 / 7974 |
| Ignore switch | 0 / 12 | 0 / 17 |
| Reset to displaced teacher | 8157 / 8192 | 8162 / 8192 |
| Displace own state | 7119 / 7187 | 7172 / 7228 |
| Delete physical coordinate and switch | 7974 / 7920 | 7976 / 7943 |
| Delete same latent index instead | 1237 / 947 | 1251 / 945 |

**01 · Interrupted rule — compound FAIL.** Both switch branches cleared every world. DI continued successfully only 815 times in 12108. This is one shortfall of five hits, counted once. EI cleared both types of ending. We supplied rule identity and tested one cyclic successor per rule. No unseen rule discovery.

The switched endpoints hide a second discrepancy. Applying the same tolerance to predicted change versus true change gave DI 673 / 392 and EI 646 / 382 hits. A different denominator and subtraction of two imperfect endpoints make this a separate diagnostic. Median directional cosine remained 0.974–0.979. The students usually turned the right way.

An exploratory check found median absolute endpoint error dropped from about 0.53 to 0.41–0.42 even as median target norm fell. Write the final error as decoded prefix error e plus subsequent error increment r. The mean switch-minus-stay squared error difference was about −0.130. The term 2 e·(r_switch − r_stay) averaged −0.128 to −0.136. The remaining difference of squared increment norms was small. This is an accounting identity and suggests testing whether repeating a rule reinforces earlier errors. It cannot isolate the cause.

**02 · Displaced dancer — PASS.** Both live and reset conditions cleared all gates. Reset supplies the correct state before the impulse, removing past drift. Even clean reset without displacement reached at least 99.63% pooled. The live test better represents a dancer carrying their own mistakes.

**03 · Equivalent gesture — PASS.** For row codes z=xU, a physical deletion J becomes U⁻¹JU. Restoration, explicit physical editing, and basis checks agreed within 9.33e−15. Correct transport preserved high accuracy. Matching the coordinate number usually changed the gesture. This is a known invertible map, with the removed component explicitly available for restoration.

## What disappeared

**04 · Compression — preservation FAIL, selective loss witnessed.** A single uncentered PCA projection learned from training prefixes narrowed the message before restoring it to full width for the unchanged suffix. Across students and fork times, staying hit 85.75–86.45% at width 16, 41.55–41.88% at 15, 1.87–1.99% at 12 and at most one hit per 8,192 at 8. Width 12 also devastated switching. The random foil failed too.

Among 27,873 student–fork observations with both endings initially correct, 260 kept the ordinary ending and lost the switch at width 12. Every world and both students supplied examples. These are correlated cases, and broad damage prevents a claim that compression preferentially harms switching. In 12101, DI, fork one, index seven, stay error improved from 14.00% to 12.34% while switch error rose from 10.83% to 15.76%. Preserve the pair for Memory −9 and K⁺. Use fresh cases to evaluate any repair.

### A limit for this teacher

For a fixed rule, F(x)=x+0.35 tanh(xM) with orthogonal M. The nonlinear term is 0.35-Lipschitz, so reverse and ordinary triangle inequalities give
0.65 ‖x−y‖ ≤ ‖F(x)−F(y)‖ ≤ 1.35 ‖x−y‖.
Any rank-deficient linear message from the physical state has a unit null direction v. Opposite states ±v give exactly the same mathematical code. Their one-step targets are at least 1.30 apart and each has norm at most 1.35. The two allowed error radii sum to at most 0.405. A deterministic decoder given only that code and the same rule cannot satisfy both.

For each student, all 32 world–rule checks at width 12 had disjoint tolerance balls and both full-model predictions passed, for PCA and random projections. Code gaps were below 1.6e−15 numerically. These are constructed inputs. The proof concerns uniform recovery over possible unit states, with no side channel. It gives neither a frequency estimate nor an ATG wire-cost bound.

## Next falsifier

Test all ordered pairs including repeats, record error alignment at each fork, compare live against exact-prefix continuations, and keep separate endpoint and change-vector gates. Then test protected additional information at equal transmitted bytes on fresh pairs. 02C and 03 remain unrun.
