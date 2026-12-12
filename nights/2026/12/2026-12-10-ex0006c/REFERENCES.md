# The Two Clocks | From the geometry of memory to the geometry of computation

EX0006c, December 10–11, 2026. Research narrative and annotated references. **Evidence, mathematics and prospective synthesis are kept separate.** External findings are authors' reported results, not our reproductions.

## 1. The sleeping machine and the surfer

The [November 26 SOMNIA atelier](../../11/2026-11-26-ex0006/README.md), [architecture](../../11/2026-11-26-ex0006/ARCHITECTURE.md), [experiment map](../../11/2026-11-26-ex0006/EXPERIMENTS.md) and [original references](../../11/2026-11-26-ex0006/REFERENCES.md) ask how transient computation could become lasting computational ability. Three tiers distinguish experience traces, temporary parameterized procedures/bindings, and durable circuits. Recall, execution, synthesis and compilation are not synonyms. The proposed frozen perceptual path provides an interface to a localized plastic computational path; its outputs remain input-dependent. Fixed routing is an isolation control, not learned program selection.

The intellectual ancestor is the [S03 Field / Program Synthesis Doctrine](https://github.com/xxx3r/Grav_grav/blob/ce451c18bc8e9bf8527e21a2a3faa5416dd33044/relativity_engine/docs/s03/S03_FIELD_PROGRAM_SYNTHESIS_DOCTRINE.md) and [STYLE-H0](https://github.com/xxx3r/Grav_grav/blob/ce451c18bc8e9bf8527e21a2a3faa5416dd33044/relativity_engine/docs/s03/STYLE_HISTORICAL_PROGRAM_GEOMETRY.md), as documented in the atelier. They motivate experience-conditioned program proposals, admissibility and bounded durable writes, not evidence for SOMNIA. The surfer learns what waves afford, which skills to deploy and when to synthesize a new skill. A history-conditioned prior can propose a program; it cannot certify the program.

The earlier literature already separates [Sleep-time Compute](https://arxiv.org/abs/2504.13171v1) (anticipatory computation), [Offline Recurrence](https://arxiv.org/abs/2605.26099v3) (fast state from context passes), [Language Models Need Sleep](https://arxiv.org/abs/2606.03979v2) (rehearsal/distillation) and [Scaling up Test-Time Compute with Latent Reasoning](https://arxiv.org/abs/2502.05171) (awake latent depth). These are inherited bibliographic pointers and scope summaries from the atelier, not a fresh full review of those four papers.

## 2. What our instruments actually established

| Night | Observation | Boundary |
|---|---|---|
| [EX0006a: The First Dream](../../11/2026-11-29-ex0006a/NIGHT_CARD.md) | Full compiled patch 2,304/2,304 exact; rank 1 and 2 each 768/768 uniform, 0/768 zero-sum and 0/768 full-space | Supplied linear compiler, not learned compilation or measured acceleration |
| [EX0006b: Light Sleep](../2026-12-05-ex0006b/NIGHT_CARD.md) | 73,536 scored; correlated S8 3,072/3,072, empty 384/3,072; S1 already perfect; RMSE .255126 to .027862 from N1 to N8 | Logical eviction and bounded linear retention, not neural learning or compression superiority |
| [EX0006bb: The Dreaming Dancer](../2026-12-09-ex0006bb/README.md) | Primary FAIL; BB-01/03/04 numeric gates PASS with caveats | No demonstrated awake-depth substitution, autonomous creativity or incremental benefit over structural search |

### The First Dream: operator compilation and evaluator blindness

For the cyclic permutation W, the residual update is $h_{k+1}=(I+W)h_k$. Three passes are exactly representable by $W'=(I+W)^3-I$ and $\Delta W=W'-W$. The uniform line and zero-sum plane expose different invariant sectors; a rank-limited patch preserving the former can fail the latter. Full-space relative errors of rank one/two were 30.73%/21.78%. A narrow evaluator plus a preference for small rank selects a misleading shortcut. This is a simulated selection trap, not an optimizing agent deliberately deceiving its evaluator.

C-01 inherits broad functional checks and no equivalence claim based only on a narrow readout.

### Light Sleep: geometry of a writable memory

For key $q$, value $v$ and associative matrix $S$, the sequential writer is

$$S_{n+1}=S_n+\eta(v-S_nq)q^\top.$$

Each update has rank at most one; the accumulated matrix need not. Orthogonal keys isolate corrections; correlated keys interfere. The stale and wrong-association controls failed retrieval on eligible cases. Eight passes improved precision but not discrete accuracy in this saturated task. The 512-byte S8 payload does not establish an advantage over compact lookup.

C-01 must distinguish memory fidelity, functional success and executed cost.

### The Dreaming Dancer: the geometry of possibilities

BB-01 raised noisy heterogeneous retrieval from 2,204/9,216 at N1 to 7,280/9,216 at N8 (+55.08 pp). This is a functional gain, not yet a depth exchange.

BB-02 compared bounded retention. At 16 slots, distinct LRU retained eight rare and eight routine primitives (929/1,728 transfer; 864/864 routine), while slope diversity retained fifteen rare and one routine (211/1,728; 118/864). Under uniform independent rare/routine pairs, $P=rt/120$, with $r+t\le16$, $r\le15$, $t\le8$. The maximum is $64/120=53.33\%$, reached at $(8,8)$. Thus the frozen +10 pp advantage over LRU was unattainable in expectation under this grammar. This post hoc explanation does not change FAIL. It motivates reachable programs, not diversity for its own sake.

BB-03: Memory 9 present 72/72, removed 0/72, same-tag/intercept different-slope foil 0/72. Necessity within the restricted two-slot DSL is not learned discovery.

BB-04: ordinary/random/structural/exploratory search found 62/51/347/347 alternatives out of 347 feasible (576 tasks per arm); evaluations 13,069/13,201/7,906/9,798. Structural and exploratory arms were supplied the relationship $a_2a_1\equiv1\pmod{17}$. Both had sufficient budget; exploratory paid 1,892 extra candidate evaluations with no extra successes. Different intermediate trajectories are not necessarily different end-to-end functions. Possessing an abstraction differs from discovering it.

The [accepted summary](../2026-12-09-ex0006bb/README.md) is on main; [PR #6](https://github.com/xxx3r/1001_nights/pull/6) remains draft with partial archive custody (10 of 15 manifest-covered files plus manifest reported imported). Five raw files remain outstanding. No historical experiment has been independently rerun for this PR.

## 3. Three recent papers: three meanings of deeper thought

### FLaRe: the geometry of thought

[What Matters for Latent Reasoning with Flow Matching, arXiv:2610.06666v1, 5 October 2026](https://arxiv.org/html/2610.06666v1). See §§3–4, Table 1 and Appendix E (including Table 20).

A VAE encodes symbolic reasoning traces; question-conditioned flow produces continuous codes from noise. Corruption, multiple traces, answer training on generated codes and verified self-training shape a usable space. The authors assess utility, diversity, interpretability, refinement and efficiency.

| Slots × width | Reconstruction | Direct accuracy | Decoded accuracy |
|---|---:|---:|---:|
| 8 × 512 | 96.8% | 47.1% | 53.2% |
| 16 × 512 | 98.6% | 39.7% | 45.3% |
| 32 × 512 | 99.4% | 25.4% | 32.3% |

Twin substitution agreement on jointly correct pairs: stage 1 91.4%, stage 2 76.1%. Direct GSM8K readout with 2 Euler steps: 57.4%, 68 ms; 20 steps: 59.1%, 461 ms; explicit CoT: 59.3%, 267 ms (RTX 3090). Euler steps entail multiple forward passes.

**SOMNIA inference:** A representation that preserves everything need not be easy to generate or use. Separate reconstruction, transition prediction and functional loss. Use matched foil substitutions to check causal use, not just plausible decoding. Count actual compute; these are awake flow steps, not sleep. This is a parallel to Lethe, not an equivalence between mechanisms.

### VLoop: the depth of thought

An, Luo and Grauman, [Thinking Deeper, Not Longer: Adaptive Looped Latent Reasoning for Video, arXiv:2611.40542v1, 30 November 2026](https://arxiv.org/html/2611.40542v1). See §§3–5 and Appendix I.

VLoop caches video features while recurrently updating question representations and a fixed latent workspace using shared layers. ALDER supervises answers across exits and trains a continuation policy. The reported average gain is 3.9 points over the base model across six video tasks. Two loops add roughly 2.4% FLOPs when updating question and latent slots versus 57% for all input tokens; latent-only recurrence does not yield the same depth improvement. A third loop beyond the training maximum reduces mean performance, with more correct-to-wrong than wrong-to-correct flips.

**SOMNIA inference:** Keep evidence stable, but permit problem interpretation and candidate transformation to evolve. Inspect intermediate exits; more steps can damage a correct state. Freeze the stopping rule independently of test correctness. VLoop is not offline parameter learning. Its recurrence is not governed by our scalar delta equation.

### StepJEPA: the evolution of thought

[StepJEPA: Step-Level Joint-Embedding Prediction as a Paradigm for Adaptive Latent Reasoning in Language Models, arXiv:2611.40377v3, 9 December 2026](https://arxiv.org/html/2611.40377v3). See §§2, 4 and Appendices A, C, F.

A shared causal transformer encodes, predicts and decodes logical-step latents and reads answers. JEPA transition supervision, SIGReg, reconstruction, adaptive halting and differentiable self-rollouts support prediction in representation space; inner refinement is distinct from logical progression. On unseen eight-step arithmetic graphs at 1B parameters, authors report 80.5% versus 55.5% explicit CoT, across three seeds. Two-vector step states encounter a prose information bottleneck: readout masking helps some shortcut-prone deductive tasks but reduces CommonsenseQA to chance. Appendix F documents failed regimes and shortcut-prone benchmarks.

**SOMNIA inference:** Learn meaningful state transitions rather than equating thought with a token. Test transition quality, depth extrapolation, relabelled transfer and causal necessity separately. Do not infer unrestricted abstraction or persistent learning from longer successful trajectories. Preserve enough working information for each task; do not remove prompt evidence indiscriminately.

None of the three papers establishes our proposed offline acquisition of reusable persistent operators. They motivate design principles; no claim of novelty or efficacy of their integration follows.

## 4. Two clocks, three indices, three spaces (proposed synthesis)

Distinguish logical progression $t$, awake refinement $k$, and offline preparation $n$. Write the working state as $z_{t,k}^{(n)}$. One logical step may contain several refinements; sleep changes the reusable substrate rather than merely extending the current trajectory.

$$S_{n+1}=G(S_n,\mathcal H),\qquad
z_{t,k+1}^{(n)}=F_\theta(z_{t,k}^{(n)},x;S_n).$$

A thought is a state $z\in\mathcal Z$; a program $p\in\mathcal P$ specifies a transformation $z_{t+1}=F_p(z_t)$; history $\mathcal H$ conditions the available repertoire. The two Dancers distinguish exploration of states from exploration of transformations. A useful composition $F_{p_3}\circ F_{p_2}\circ F_{p_1}$ might become a reusable $F_{p_*}$. Exact linear composition is established; nonlinear bounded compilation and autonomous program discovery are not.

Define $\mathcal P_{B,N,K}(\mathcal H)$ as a proposed reachable repertoire given memory budget B, offline depth N, awake depth K and history. A future retention objective could value the utility of reachable programs rather than isolated records. It remains open how to define or estimate that utility, preserve dependencies and trade storage against reconstruction. Do not implement a new Lethe or Dancer in C-01.

## 5. The spectrum of sleep: human exercise and formal bridge

The researcher independently recognized the two error terms after substitution, the geometric recurrence and the significance of rates 1 and 2. The initial substitution omitted eta, and n was used for eta; AI corrected notation and supplied the formal stability argument. For a normalized fixed key and nonzero initial error,

$$e_{n+1}=v-S_{n+1}q=(1-\eta)e_n,\qquad
e_n=(1-\eta)^ne_0.$$

At eta=.5, remaining error after 1,2,4,8 updates is 50%,25%,6.25%,0.390625%. Stability requires $|1-\eta|<1$ or $0<\eta<2$. At eta=1 exact correction; between 1 and 2 decaying sign alternation; eta=2 persistent alternation; above 2 oscillatory divergence; eta=0 unchanged; below 0 nonoscillatory divergence. No independent coding mastery assessed.

For a **simultaneous unaveraged batch** writer with key columns X and value columns V, set $E_n=V-S_nX$, $G=X^\top X$:

$$S_{n+1}=S_n+\eta E_nX^\top,\qquad
E_{n+1}=E_n(I-\eta G).$$

Each positive Gram eigenmode has multiplier $1-\eta\lambda_i$; all such modes contract for $0<\eta<2/\lambda_{\max}$. Null modes remain unchanged; zero total error also requires consistent targets (or full column rank). For eight equicorrelated normalized keys and $0\le\rho<1$, eigenvalues are $1+7\rho$ and $1-\rho$ (multiplicity seven). At rho=.5 and eta=.5 the uniform mode multiplier is -1.25: instability despite single-key convergence. This is not the sequential EX0006b writer. For consistent targets $S_*$, its weight error over a pass is right-multiplied by the ordered product $\prod_i(I-\eta q_iq_i^\top)$; the product is not generally the batch map.

For nonlinear recurrence, local Jacobians $J_k=\partial F/\partial z$ and ordered products describe local perturbation growth. At a differentiable fixed point spectral radius below one implies local attraction under usual regularity; finite-horizon singular values can reveal transient amplification. A correct logical trajectory need not converge to a fixed point. These are mathematical diagnostics, not evidence about a particular neural model.

## 6. The experimental bridge: amortization, not magic

At a fixed functional floor $A_*$ define $K_{\min}(N;A_*)=\min\{K:A(N,K)\ge A_*\}$ on the declared tested grid (undefined if no exit qualifies). Distinguish a reduction in this depth from total savings:

$$C_{\rm total}(N,K,Q)=C_s(N)+Q C_a(N,K).$$

For a shallow reference 1 and deeper preparation 2, if awake cost falls and extra preparation costs more, break-even is $\Delta C_s/(C_{a,1}-C_{a,2})$; strict savings require a larger integer Q. Count actual operations, bytes, setup, failed proposals and latency, not just loops. If the denominator is nonpositive, increased preparation cannot pay off via per-query savings. Workload reuse and distribution are part of the claim.

[PROTOCOL.md](PROTOCOL.md) proposes a transparent numerical operator/preconditioner instrument to test the exchange before building any learned latent architecture. Conventional preconditioning, caching and exact compilation are strong alternatives, not discoveries to rename. A positive result is a bounded amortization demonstration; a failure remains useful. No paper reproduction, learned neural consolidation, architectural integration or novelty claim is made.

The surfer's ocean need not change. The research question is whether acquired transformations change the computational price of a future encounter, while preserving the capacity to handle unfamiliar waves.
