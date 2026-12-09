# SOMNIA | Light Sleep: The Dancer and the Ninth Memory

**EX0006b · learning dialogue begun December 5, 2026; extended December 6–7 (America/Denver).**  
SOMNIA: Self-Organizing Multi-timescale Neural Inference Architecture.

> How can a machine preserve information whose usefulness has not yet been discovered? And what program does it run to find that information when familiarity itself has become an obstacle?

This narrative companion records the human-led conceptual inquiry and AI-assisted mathematical and literature synthesis of Light Sleep. It is not an execution protocol, a new scientific verdict, or an authorization to expand SOMNIA. The [original architecture](../../11/2026-11-26-ex0006/ARCHITECTURE.md), [experiment plan](../../11/2026-11-26-ex0006/EXPERIMENTS.md), [initial sources](../../11/2026-11-26-ex0006/REFERENCES.md), and [First Dream narrative](../../11/2026-11-29-ex0006a/references.md) remain authoritative within their respective scopes. As of this note the bounded EX0006b trial has not been run. The following deductions and proposals are not evidence from a frozen experiment.

## I. The sleeping matrix

The First Dream demonstrated exact compilation of a supplied linear residual program and a rank-restricted evaluator trap, not neural discovery. Light Sleep changes the question from repeated computation to session information surviving context eviction.

[Do Language Models Need Sleep? Offline Recurrence for Improved Online Inference](https://arxiv.org/abs/2605.26099v3) (Lee et al., 2026) motivates writing session-scoped fast state before eviction of KV. [Sample-Efficient In-Context Adaptation via Sleep](https://arxiv.org/abs/2611.32802v1) (Lee et al., November 24, 2026) instead refines transformer context representations through offline recurrent passes. Its authors report that N=2 and N=4 models reach matched held-out code loss with 2.10x and 2.39x fewer preceding context tokens. Neither finding establishes durable weight learning, creative recall, or total lifecycle efficiency. The newer cache-refinement mechanism is an architectural reference, not what our tiny associative instrument reproduces. The older paper's exact version was inaccessible during the latest check; its description follows the previously archived lineage.

With column-vector keys u and values v, a single association is S = v u^T. Reading a query q returns S q = v (u^T q). With multiple normalized keys, summed outer products give

$$
S u_j=v_j+\sum_{i\ne j}v_i(u_i^T u_j).
$$

The cross-terms are interference. The corrective writer uses

$$
S' = \gamma S+\eta(v-Su)u^T.
$$

The human independently calculated the zero-state read, error, rank-one outer product, revised matrix and exact retrieval for u=(1,0), v=(2,1), eta=gamma=1. They predicted that an identical repeat makes no change and that an orthogonal key can add or replace an association without touching the first. The route-to-work and route-home analogy captured selective plasticity. The assistant clarified the key/value distinction and worked the nonorthogonal example. For a second key (1,1)/sqrt(2) with value (0,3), the second update yields rows (1,-1) and (3/sqrt(2)+1/2,3/sqrt(2)-1/2). The second association is exact, but the first is altered.

The human then predicted interference and proposed minimizing total error over the memories rather than allowing one correction to erase another. For compatible associations and adequate capacity, repeated sequential correction can converge; suitable batch gradient descent targets

$$
L(S)=\tfrac12\|V-SU\|_F^2.
$$

The Gram matrix U^T U reveals overlap and dependence of the keys, but not whether the associated targets themselves are compatible. With identical keys and contradictory values (2,1) and (0,3), the equal-weight squared-error minimizer returns (1,2); sequential unit-rate writing instead overwrites with each target. The human correctly distinguished the compromise from the preferable architectural option of finding a representation that distinguishes the experiences. If no distinguishing evidence exists, uncertainty is preferable to invented distinctions.

## II. Time, forgetting, and the danger of flattening

The human asked whether memory_02 and memory_19 with identical semantic geometry should be treated as one memory by experience_25. A door may have been unlocked at t=2 and locked at t=19. The last observed state, state at a specified past time, change history and actual present state are different queries. Distinct temporal keys can help but do not themselves implement a correct as-of retrieval policy. A possible semantic-temporal kernel is (u_i^T u_j) exp(-|t_i-t_j|/tau); it is illustrative, not an implemented mechanism. Old evidence may still be valid.

The human also questioned the cost of full replay for histories from 10,000 to millions of observations, and whether collective correction flattens unusual experiences. For this linear objective only, sufficient statistics A=sum u_i u_i^T and B=sum v_i u_i^T preserve the batch gradient SA-B with fixed matrix dimensions, while the absolute loss requires the scalar sum ||v_i||^2 as well. These statistics do not preserve arbitrary episodes or temporal order; finite precision and memory for other state still count. Weighted objectives can prioritize reliability, recency, novelty, diversity or safety, but each criterion has failure modes. At fixed capacity, aggregate accuracy can conceal a lost critical exception. The earlier EX0006a evaluator trap is a warning.

Compression, supersession and deletion differ: retaining a route without each journey, recording a route as no longer valid, and removing an unauthorized trace are distinct operations. A global decay coefficient is not a selective forgetting policy. Rehearsal can protect prior behaviors only if it contains the relevant evidence and the model can represent them. Safety constraints must not be traded away merely for an improved average.

Consider one key observed with values 2,2,2,2,9,2,2,2,7,7,7. Is 9 noise, an exception or a discovery? Is 7 a new regime or a temporary change? Without assumptions about the world and additional observations, there is no unique answer. Numerical rarity alone neither establishes importance nor justifies deletion.

## III. The dancer and the memory that had no obvious purpose

The human researcher introduced the image of a dancer trained across schools and traditions. In an unfamiliar track, a faint structural connection calls back a movement learned once, long ago. The movement becomes meaningful in this particular song; it is neither a copied choreography nor a simple average of known styles. The combined experience of different schools helps make the dancer's storytelling and identity distinctive.

This is the fragment a generic summary would lose: an obscure movement acquires meaning through music not yet encountered when it was learned. The human also described drawing a seemingly unrelated idea from earlier conversations that later unlocks a research problem. This motivates distinguishing surface resemblance, relational analogy and verified creative synthesis. A source experience can encode a reusable operation rather than an answer.

The value of a memory is conditional on the future problem and other available memories. Define its marginal contribution as J(q; M union {m}) - J(q; M), for a fixed evaluation and search budget. A rare memory can be useless in most contexts yet necessary in one, or useful only together with another memory. We distinguish **acquired competence** (what history has already made usable) from **unrealized potential** (what that history may enable later). These are proposed concepts, not measured quantities.

No bounded compression can preserve every possible future distinction: two histories mapped to the same state cannot be distinguished by a subsequent read of that state alone. New evidence or a surviving external record could resolve this. A retention policy therefore needs explicit assumptions about future queries, budgets and permitted data. Diversity might preserve options, but rarity is not intrinsically valuable.

For human-AI collaboration, token-perfect recording, conversation-level summary and multiresolution retention solve different problems. A prospective hybrid preserves summaries, reusable rules, selected original phrases, unresolved questions, source links and evidence status. It can expose a conversation through several retrieval cues. The user's exact metaphor may be more valuable later than its summary. This does not imply that ChatGPT has guaranteed recall, autonomous lifelong learning or weight changes from conversations. Privacy, authorization, correction and genuine deletion remain constraints.

## IV. A bookshelf for creative association

- [Copycat / Analogy-Making as Perception](https://mitpress.mit.edu/9780262515443/analogy-making-as-perception/) (Melanie Mitchell and Douglas Hofstadter's project; Mitchell's book, 1993) models analogy through interacting concepts and perceptual structures in a letter-string microworld. The [Copycat Project chapter](https://melaniemitchell.me/PapersContent/HofstadterMitchellCopycat1995.pdf) provides a richer architectural account. Its lesson for SOMNIA is that the interpretation of a problem and the relevance of concepts can change together. This is not a neural lifelong-memory system.
- [Scaling up analogical innovation with crowds and AI](https://pmc.ncbi.nlm.nih.gov/articles/PMC6369801/) (Kittur et al., 2019) explores finding useful analogies through structural aspects of ideas, including purpose and mechanism, to help people escape fixation. Human creative application remains important.
- [Emergent Analogical Reasoning in Large Language Models](https://arxiv.org/abs/2212.09196) (Webb, Holyoak and Lu, 2023 publication) reports strong GPT-3 performance on several controlled analogy tasks. Task success is not a demonstration of a personally accumulated memory repertoire.
- [Large Language Models as Analogical Reasoners](https://arxiv.org/abs/2310.01714) (Yasunaga et al., 2023 preprint; ICLR 2024) uses model-generated relevant examples to guide problem solving. This motivates generating new retrieval probes, but does not demonstrate actual recall of a previously acquired rare episode.
- [Voyager](https://arxiv.org/abs/2305.16291) (Wang et al., 2023 preprint; TMLR 2024; [project](https://voyager.minedojo.org/)) accumulates executable Minecraft skills, supported by exploration and feedback, and reports transfer to new worlds. It motivates a library of composable procedures. Its programs are externally stored code, not consolidated neural circuits.
- [Thinking Ahead: Prospection-Guided Retrieval of Memory with Language Models](https://arxiv.org/abs/2605.14177) (Chopra et al., May 2026; [EMNLP record](https://aclanthology.org/2026.emnlp-main.2054/)) uses anticipated future reasoning paths to retrieve memories not readily surfaced by the current query. Authors report nearly threefold recall on MemoryQuest relative to their strongest baseline. This is retrieval evidence, not proof of artistic synthesis or a guarantee of useful future relevance.
- [Abandoning Objectives: Evolution Through the Search for Novelty Alone](https://doi.org/10.1162/EVCO_a_00025) (Joel Lehman and Kenneth O. Stanley, 2011) reports behavioral novelty search outperforming objective-driven search on particular maze and locomotion tasks. It motivates retaining diverse stepping stones and escaping deceptive objectives. It does not establish that novelty-based memory pruning is universally beneficial.

Together these works provide distinct components: flexible interpretation, relational retrieval, example generation, reusable procedures, prospective queries and behavioral exploration. None of these sources alone establishes their integrated lifelong operation in SOMNIA. Source checks were limited to accessible primary abstracts, publisher/project pages and previously archived descriptions; no external experiment was reproduced.

## V. The second dancer: innovation under familiarity

The human extended the scenario: the track is now one the dancer and audience have encountered countless times. The dancer already possesses a successful program, and the audience already knows the dominant interpretations. How can the dancer find a new, coherent expression of their own artistry? Which memories should they draw on, and what program finds memory 9?

This is a different problem from transfer to unfamiliar music. Familiarity itself can concentrate search on well-rehearsed answers. The challenge is not merely to get the task right, but to discover another meaningful solution while preserving the musical constraints. Novelty alone would reward arbitrary movement; audience approval alone could reward imitation of dominant styles. Neither is sufficient. An illustrative counter-reading: instead of matching every beat with motion, interpret the pauses as the phrase, then retrieve an operation from a tradition concerned with suspension, balance or anticipation. This is a candidate analogy, not a claim about actual dancers' cognition.

A prospective meta-program for SOMNIA (the program that searches for programs):

1. Recall the incumbent solution and identify its habitual interpretation.
2. Separate task invariants and safety constraints from contingent conventions. Generate alternate descriptions of the problem: rhythm, silence, transition, tension, symmetry, inversion, scale or role.
3. Search across semantic, structural, temporal and prospective cues, including underexplored regions of the available repertoire. Include random exploration and ordinary retrieval as comparators; do not encode the desired memory ID.
4. Retrieve candidate procedures and test their applicability; compose, adapt or reject them. Generate new probes based on missing parts of promising candidates.
5. Compare candidates against frozen functional constraints and a reference archive of behaviors. Prefer meaningful behavioral diversity among valid solutions, not arbitrary output differences. If no new valid candidate exists, retain the incumbent or abstain.
6. Only after verification, optionally preserve a validated program as a candidate for later consolidation, with provenance, cost and rollback. No autonomous durable write is authorized here.

This is search over representations, memories and executable programs, not merely search over memory IDs. A possible notation is p ~ pi(p | q,H,phi), where phi is a candidate interpretation of the problem and H is the permitted experience history. Search varies phi and p within a budget; validity is checked independently of novelty. This connects to the prior STYLE hypothesis: persistent, measurable history-conditioned preferences over viable programs. Style is not necessarily quality, nor is it just a personality prompt or random seed. Different histories may lead to systematic blind spots as well as new approaches.

## VI. The Ninth Memory (prospective only)

Question: can retaining rare structural information improve adaptation to future tasks whose relevance could not be known during acquisition? A second, independent prospective question: can exploratory reinterpretation yield a new valid program for an already solved task, beyond habitual recall?

For a small future synthetic test, generate a stream of routine transformations and several rare ones, with matched distractors. Retain under equal byte and compute budgets using recency, frequency, random, diversity and hybrid policies. Freeze policies and candidate generator before sampling held-out future tasks from a declared distribution. Include routine tasks, rare-use tasks, superficially similar structural foils and no-solution cases. Compare ordinary similarity, structural and prospective retrieval under equal search budgets; separate retention from retrieval and synthesis via oracle-retained and oracle-retrieved controls. Remove the rare memory and replace it with a matched foil to test causal contribution. Do not reward a policy by hand-selecting only worlds that require memory 9.

For the familiar-task variant, hold the task and incumbent correct program fixed; require a second functionally valid but behaviorally distinct solution. Specify equivalence and diversity on a held-out set, not merely different source code. Compare incumbent-only, random candidate search, diversity search and alternate-interpretation retrieval; report valid novelty, cost, ordinary accuracy and failures separately. Whether this toy measure captures artistic creativity is explicitly unresolved. A future learned version would need independent evidence that it discovered rather than received the abstraction.

The smallest candidate experiment remains a new optional night, not a requirement for b, c or d. Light Sleep's declared seven arms, fresh queries, changed bindings, no future-query access, bounded memory and proposed acceptance gate remain unchanged. No new architecture, program selector, retention policy or experimental result has been installed by this essay.

## VII. The thread through the four nights

EX0006a asked whether computation can become a reusable transformation. EX0006b asks whether temporary session knowledge can survive eviction. EX0006c asks whether offline work can substitute for online work at measured lifecycle cost. EX0006d asks whether a validated patch can preserve capability after fast-state reset. The Ninth Memory asks which experiences and alternative interpretations might open future paths; it does not replace any of these tests.

Human contributions: independent initial arithmetic and qualitative interference prediction; collective-error intuition; temporal disambiguation and scaling/flattening concerns; correct contradictory-memory distinction; the dancer, rare movement, research-conversation analogy, familiar-track extension and program-search question. AI contributions: nonorthogonal derivation, least-squares statistics, temporal kernel, literature synthesis, prospective retrieval/retention and candidate-test formalizations, and this narrative draft. Independent arithmetic on the nonorthogonal case and all proposed empirical extensions remain unassessed. Scientific verdict for the bounded EX0006b experiment: NOT RUN as of this record. This essay is not a NIGHT_CARD or independent certification.

Perhaps intelligence must preserve something of the past for a future it cannot yet imagine. The scientific task is to discover which such possibilities can be retained, found, and turned into valid new computation under finite resources.
