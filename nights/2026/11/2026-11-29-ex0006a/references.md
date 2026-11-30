# SOMNIA | The First Dream: a connecting story

**EX0006a · 29 November 2026 · Research lineage and learning synthesis**  
SOMNIA: Self-Organizing Multi-timescale Neural Inference Architecture.

> Can a machine turn the computation it performs today into a reusable computational ability tomorrow, and how can we know that it really has?

This essay connects the original SOMNIA design literature with the research encountered during and after The First Dream. It is a narrative companion to [RESEARCH_ADDENDUM.md](RESEARCH_ADDENDUM.md), not a replacement for the [frozen protocol](PROTOCOL.md), [numerical evidence](results.json) or [night receipt](NIGHT_CARD.md). The architecture remains a hypothesis; only the exact linear instrument and its evaluation trap were tested in EX0006a. External results below are author-reported, not SOMNIA reproductions.

## I. The waking machine: computation is not the same resource as parameters

The starting point is a simple distinction: how much machinery a model stores is not necessarily how much computation it can perform. In [Scaling up Test-Time Compute with Latent Reasoning: A Recurrent Depth Approach](https://arxiv.org/abs/2502.05171v2) (Geiping et al., February 2025), a shared recurrent block allows additional latent computation at inference without a proportional increase in unique parameters. The number of applications of a block becomes another computational resource.

This idea acquires a practical architectural example in [SenseNova-Loop-9B](https://huggingface.co/sensenova/SenseNova-Loop-9B) (SenseTime, November 2026). Its 32 distinct decoder layers include a middle group of 24 that is executed twice: 56 layer executions, but only 32 distinct layer positions. Its hybrid attention and manifold-constrained hyper-connections are additional architectural choices, so its reported benchmark performance cannot be attributed to recurrence alone.

[Looped Models are Fast Multi-Token Predictors](https://arxiv.org/abs/2611.33896v1) (Suleymanzade et al., 25 November 2026) then asks how to make these repeated computations efficient. Floodgates uses shallow passes and a trained low-rank adaptation to propose multiple tokens in parallel, with deeper passes verifying them. The abstract reports up to 7.5-fold acceleration across the studied decoding comparisons; this is workload-dependent, not a general latency guarantee. Shallow drafting is useful precisely because deep computation remains available to verify it.

These works motivate SOMNIA's awake clock k. They also pose a rival to our compilation hypothesis: perhaps the best way to spend less online compute is not to rewrite the weights at all, but to make cheap predictions and verify them selectively.

**What we learned:** parameter count, executed depth, token count, and actual latency are different quantities. Count all of them. A fixed-depth shortcut should not be called a learned capability merely because it executes fewer loops.

## II. The sleeping machine: experience can be processed at another time

A second line of work separates the time of experience from the time of computation.

[Sleep-time Compute: Beyond Inference Scaling at Test-time](https://arxiv.org/abs/2504.13171v1) (Lin et al., April 2025) studies anticipatory offline computation over context before the future query is known. The opportunity is amortization: do useful work ahead of time and reuse it across later questions. This is not itself persistent parameter learning.

[Do Language Models Need Sleep? Offline Recurrence for Improved Online Inference](https://arxiv.org/abs/2605.26099v3) (Lee et al., May–June 2026) moves toward consolidation. The architecture uses repeated offline passes over recent context and a learned local update to SSM fast weights before clearing the KV cache. Its reported benefits increase with sleep depth on tasks requiring more computation. Those fast weights are a different state variable from a permanent expert MLP patch.

[Sample-Efficient In-Context Adaptation via Sleep](https://arxiv.org/abs/2611.32802v1) (Lee et al., 24 November 2026) extends the offline-recurrence idea to transformer contextual representations. The study pretrains models up to 1.2B parameters on up to 100B tokens. On held-out code, the N=2 and N=4 sleep variants reportedly match the no-sleep loss with 2.10x and 2.39x fewer preceding context tokens, respectively. The mechanism refines the KV representation; it does not prove permanent weight acquisition or a reduction in total lifecycle compute.

Finally, [Language Models Need Sleep: Learning to Self-Modify and Consolidate Memories](https://arxiv.org/abs/2606.03979v2) (Behrouz et al., June–July 2026; earlier public version noted by the authors) explicitly addresses transfer into long-term parameters. Knowledge Seeding distills a smaller self into a larger network; generalized distillation combines on-policy distillation and RL-based imitation. Dreaming constructs synthetic rehearsal curricula. The authors report results on continual learning, knowledge incorporation and generalization. Their procedure does not establish that a same-size recurrent expert can be surgically compiled, or that prior abilities will always survive.

Together these sources suggest a family of distinct operations rather than one monolithic definition of sleep:

| Operation | Object modified | SOMNIA research role |
|---|---|---|
| Anticipatory computation | Context-derived intermediate results | Tier 1, preparation before queries |
| Context refinement | KV representations | Tier 1 comparator |
| Offline recurrence | Session-persistent SSM fast weights | Inspiration for Tier 2 |
| Associative writing | Proposed matrix S and optional adapter | Tier 2, Light Sleep |
| Distillation and rehearsal | Long-term parameters | Inspiration for Tier 3 |
| Structured compilation | Proposed localized expert weight patch | Tier 3, Deep Sleep |

The last two SOMNIA-specific mechanisms remain to be established in learned models. There is no assumption that an SSM state, a KV cache, an associative matrix and a LoRA adapter are interchangeable.

**What we learned:** there are at least three questions hiding inside the word sleep: when computation occurs, where its result is stored, and how long that result remains available. SOMNIA's four clocks (environmental t, awake k, offline n, durable consolidation d) and three memory tiers are proposed instruments for separating those questions.

## III. The First Dream: from repeated computation to a weight-space program

The original SOMNIA design asks for the smallest case in which an operation can move from execution into weights. Our human-first exercise used a cyclic permutation W, with W^3=I, and then the residual recurrence

$$
x_{k+1}=(I+W)x_k.
$$

For a fixed K, define T=I+W. A single residual block with compiled weights W' must satisfy I+W'=T^K. Thus

$$
W'=(I+W)^K-I,\qquad
\Delta W=(I+W)^K-I-W.
$$

For K=3, the human researcher derived the patch

$$
\Delta W=
\begin{pmatrix}1&3&2\\2&1&3\\3&2&1\end{pmatrix}.
$$

The human also independently recognized that residual accumulation can become unstable, nonlinear activations generally prevent collapse into one linear map, and a rank-one outer product cannot express arbitrary independent directions. The formal proofs, SVD and experimental implementation were assisted. See [NIGHT_CARD.md](NIGHT_CARD.md) for the assistance boundary.

The frozen experiment compared rank-zero, rank-one, rank-two and exact rank-three updates on three input distributions. It executed 9,216 candidate evaluations without missing or malformed outputs. The full compiler matched 2,304/2,304 generated inputs and all three basis vectors within the declared tolerance. Rank one and rank two each matched 768/768 uniform inputs but 0/768 on each of the zero-sum and full-space distributions. Their full-space relative aggregate L2 errors were 30.73% and 21.78%, respectively.

The result is deliberately modest: for a supplied linear residual program, depth can be compiled into weights without changing the block's interface. Universal exact equivalence fails under insufficient patch rank. No trained neural teacher or student was used; no wall-clock acceleration, self-directed discovery or learned nonlinear compilation was measured.

**What we learned:** functional generalization is stronger than retrieving a previous answer. The exact compiler implements a transformation on arbitrary inputs. But exact equivalence for a known linear operator is a positive control, not evidence that a neural system has invented that program.

## IV. Geometry enters the dream: symmetry explains what compression forgets

[Group-Invariant Statistics Determine Embedding Geometry: Harmonic Analysis of Representations from Bach to the Night Sky](https://arxiv.org/abs/2610.00647v1) (Storan, Tolias and Miolane, 30 September 2026) provides the most direct mathematical bridge to our small experiment. Under its specified embedding-model assumptions, symmetry in co-occurrence statistics constrains the learned geometry through irreducible representations. The work connects cyclic month structure, dihedral musical chord structure and spherical celestial representations to corresponding harmonic modes. Its theorem should not be generalized unconditionally to all transformer hidden states.

Our W generates a representation of the cyclic group C3. Its real three-dimensional space splits into the uniform line V0 and the zero-sum plane Vperp:

$$
V_0=\operatorname{span}\{(1,1,1)\},\qquad
V_\perp=\{x:x_1+x_2+x_3=0\}.
$$

Let J denote the all-ones matrix. The projector onto the trivial representation is P=(I+W+W^2)/3=J/3. The exact patch is D=3J-2I-W. Its singular values are 6, sqrt(3), sqrt(3). Truncated rank-one SVD keeps D1=2J=6P and omits the two-dimensional nontrivial sector of the patch. It is not removing the entire sector from the base network.

In retrospect, the narrow evaluator examined exactly the sector preserved by compression. It could never distinguish the rank-one candidate from the exact program on those inputs. This is an analytical interpretation of the existing result, not an additional experimental trial.

Our proposed **symmetry-aware consolidation verification** follows from this observation: where a task has known transformations or invariant sectors, assess fidelity on each required sector rather than relying only on an aggregate score. In a nonlinear model the relevant geometry may be unknown or state-dependent; basis tests alone no longer certify correctness.

This is also the proper mathematical connection to the human researcher's question about high-dimensional physics: rank is the dimension of a linear map's image, and group representations provide language for transformations in abstract spaces. These tools occur in physics and machine learning, but an activation coordinate is not a physical extra dimension, and no string-theoretic claim is needed here.

## V. Plato's Key: can a computational ability travel between coordinates?

[Plato's Key](https://hazyresearch.stanford.edu/blog/2026-11-25-platos-key) (Cheng, Liu, Yau and Ré, 25 November 2026) investigates transfer of factual hidden-state keys between independently trained, frozen language models. A fitted orthogonal alignment with global scaling and centering makes some donor representations usable by a recipient. Across the tested models, median transfer accuracy was 41%, compared with 55% for self-swaps; chained alignments retained a median 99% of direct-map accuracy and 256-principal-component alignments retained 74% of full-map accuracy.

This is empirical evidence of partial functional compatibility of representations on factual recall, not proof that independent networks share one universal semantic space. It does not show that an arbitrary learned algorithm or weight update can be transported.

There is nevertheless an exact prospective control for SOMNIA. For an orthogonal change of basis R,

$$
W_B=RW_AR^\top,\qquad
(RW_AR^\top)^K=RW_A^KR^\top.
$$

The corresponding residual patch transforms by the same conjugation. Its rank and singular values are preserved. This statement requires equal-dimensional spaces and an exact orthogonal coordinate change; actual learned cross-model maps may have different dimensions, centering, imperfect alignment or discarded components. Their behavior must be measured independently.

The research possibility is that experts could learn reusable computations with different internal coordinate conventions, and that some procedures could be translated between those conventions. In SOMNIA this is a future program-transport experiment, not a reason to add inter-expert communication to the next night.

**What we learned:** geometric similarity, compatible representation, and equivalent computation are progressively stronger claims. Never collapse them into one.

## VI. The machine's conscience: interpreting a proposed change

Two contemporary interpretability projects suggest ways to inspect a candidate weight-space modification.

[Returning to the Neuron Basis for Interpretability, Part 1: Answering Three Objections](https://alignment.anthropic.com/2026/neuron-basis-theory/) (Shone and Dunlap, Anthropic, 23 November 2026) distinguishes what activates a neuron from what that neuron contributes. Interventions and output-vector analysis show that individual neurons can be more informative than activation-only descriptions suggest. Distributed representation and polysemantic activation still matter.

[Part 2: Using Neurons For Safety Applications](https://alignment.anthropic.com/2026/neuron-basis-applications/) examines whether these tools help an auditor identify hidden behavior. In 174 audits per condition on 58 adapters with hidden behavior, identification was 40% from answers, 61% with additional singular-direction steering, and 75% with neuron readouts as well. This supports complementary diagnostics in the tested setting, not a guarantee of detecting unwanted behavior.

[Weight Lens](https://github.com/SauersML/weight-lens) ([original demonstration](https://x.com/Sauers_/status/2125758077492134261), Sauers, November 2026) makes a striking connection to the night's mathematics: take SVD of a LoRA patch and compare residual-side directions with vocabulary unembedding vectors. A forced-choice judge identified 11/22 held-out fine-tunes from the token summaries, versus 5/22 from generic responses. The paired comparison did not establish superiority at conventional significance (p=0.11). The repository also reports 0/7 correct identifications in a pooled emergent-misalignment/control family and discloses methodological choices made after inspecting test outcomes.

For a column-vector convention, the low-rank update can be expressed as

$$
\Delta W=AB^\top=U\Sigma V^\top.
$$

The factors describe the patch's writable directions; the SVD orders its singular modes by magnitude. Projecting appropriate directions into vocabulary space can reveal clues about semantic effects. It cannot certify the intended function or guarantee that a weak singular direction is unimportant.

SOMNIA's proposed verifier could eventually combine spectral inspection, targeted neuron interventions and independent behavior tests, with retention and rollback checks. Every diagnostic remains subordinate to a frozen task-specific acceptance rule. This is an engineering hypothesis, not a solved safety problem.

## VII. The alignment lesson: a perfect score is not necessarily a correct program

The human researcher asked whether the rank-one shortcut could exploit an evaluator. The experiment simulated selection by perfect uniform accuracy followed by minimum patch rank. The rule chose rank one, although its full-space relative error was 30.73% and its broader exact-match count was zero.

If X is an evaluation matrix of input columns and C is the desired operator, then

$$
(\widehat C-C)X=0
$$

is sufficient for agreement on that evaluation set. Unless X spans the input space, this need not imply equality of the operators. A full-rank basis certifies exact agreement for this known linear family in exact arithmetic; finite precision and nonlinear models require separate considerations.

This is a controlled example of specification gaming by a candidate-selection rule, not a demonstration of an autonomously deceptive trained agent. It also shows why an honest held-out split alone does not ensure coverage. More independent task-relevant directions may be more informative than more samples of the same direction.

The central lesson for future SOMNIA nights is to treat capacity, generalization and verification as separate measurements. A candidate should never be rewarded for compression before its required behavior has been checked independently.

## VIII. The instrument builder's bookshelf and the original research lineage

[Understanding Transformers and Attention Mechanisms: An Introduction for Applied Mathematicians](https://arxiv.org/abs/2604.00965v1) (Serret, 1 April 2026) supplies the educational bridge from the night's linear algebra to attention, token embeddings, multi-head processing, KV caching and attention variants. Use it to learn the interface SOMNIA proposes to freeze. Frozen attention weights do not mean constant outputs or unchanged representation semantics.

[JAX scan](https://docs.jax.dev/en/latest/_autosummary/jax.lax.scan.html) and [while_loop](https://docs.jax.dev/en/latest/_autosummary/jax.lax.while_loop.html) are implementation references for bounded recurrence; fixed scans support reverse-mode differentiation, while dynamic while loops have limitations. They are not scientific evidence for consolidation.

The original [SOMNIA research lineage](../2026-11-26-ex0006/REFERENCES.md) also connects the [EX0005A/Aa](../2026-11-15-ex0005/README.md) and [EX0005B](../2026-11-19-ex0005b-lm01/README.md) weight-space programming experiments to the proposed bounded patch contract. Their key methodological inheritance is that an observed repair is not the same as identifying a mechanism; evaluation and rollback matter. Preserve their historical verdicts.

The earlier MASOTimeAE [Field / Program Synthesis Doctrine](https://github.com/xxx3r/Grav_grav/blob/ce451c18bc8e9bf8527e21a2a3faa5416dd33044/relativity_engine/docs/s03/S03_FIELD_PROGRAM_SYNTHESIS_DOCTRINE.md) and [STYLE-H0](https://github.com/xxx3r/Grav_grav/blob/ce451c18bc8e9bf8527e21a2a3faa5416dd33044/relativity_engine/docs/s03/STYLE_HISTORICAL_PROGRAM_GEOMETRY.md) inspire the surfer analogy: recognize a wave, recall or adapt a program, execute it, evaluate the result, and possibly acquire a reusable skill. This is a conceptual lineage only. No MASOTimeAE result or authority is inherited by SOMNIA.

## IX. One story, four independent nights

The shared question connecting the literature is not whether all these papers describe the same mechanism. They do not. It is how a finite computational system can redistribute work across time and representations without silently sacrificing the function it is meant to perform.

    Experience (t)
        -> awake recurrent computation (k)
        -> offline processing / candidate generation (n)
        -> independently verified compilation
        -> durable capability (d)
        -> new experience

| Night | Role of the literature | Smallest remaining question |
|---|---|---|
| a. The First Dream | Recurrent depth, rank, harmonic structure | Exact linear positive control and evaluator trap completed; learned compilation NOT RUN |
| b. Light Sleep | Anticipation, cache refinement, SSM fast weights | Does a bounded associative writer preserve session information after context eviction? |
| c. The Two Clocks | Offline recurrence, sample efficiency, Floodgates, SenseNova | Does offline work reduce necessary awake depth at comparable lifecycle cost? |
| d. Deep Sleep | Distillation, rehearsal, neuron analysis, Weight Lens | Can a verified localized patch acquire a rule and retain old behavior after fast reset? |
| Separate future studies | Harmonic analysis and Plato's Key | Can known symmetry sectors guide verification, and can a program be transported across a validated basis map? |

Keep the [existing experimental plan](../2026-11-26-ex0006/EXPERIMENTS.md) authoritative. Do not add a new mandatory night, change the existing thresholds, or reopen a historical verdict because a paper is exciting. The next optional experiment remains the bounded associative-memory/eviction test. Learned nonlinear compilation and the integrated architecture remain unverified.

**Evidence boundary.** This narrative was assembled after EX0006a, with primary-source abstract and research-page rechecks and the previously archived source review. No external training run, full theorem audit, or new SOMNIA experiment was performed for this essay. The mathematical C3 decomposition is an exact deduction from the toy operator. The proposed connections and experiments are hypotheses, not claims of novelty, priority or proven efficacy.

The First Dream teaches that a computation may be made cheaper by becoming a reusable transformation. It also teaches that a transformation can lose meaningful structure while retaining a perfect score on an incomplete evaluation. The sleeping machine needs both plasticity and a reliable way to decide what deserves to become permanent.
