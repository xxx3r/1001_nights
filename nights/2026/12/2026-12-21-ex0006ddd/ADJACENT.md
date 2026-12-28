# SOMNIA · The Adjacent Possible
22 December 2026 · DDD-02 design companion · M's dancer, AI-assisted formalization. Plan approved. Proposed additions below are unfrozen. No DDD-02 training or E/EE intervention run.

## The first beat is a promise

The dancer hears a bell behind the bass and answers it with a small turn of the wrist. A stranger can now make a prediction. When the bell returns, something will turn. The dancer has acquired a way to surprise the stranger without losing them.

On a familiar song, the room supplies a prediction before the dancer moves. The dancer lets the famous drop go by. Three beats later the audience hears the bell it had been hearing for years.

The experiment asks whether an observer can infer the chosen relation and use it to hear the next phrase differently. Repeating the gesture is the cheap solution. Silence at every drop is another. Both need controls.

## A counterexample to pose as state

Run python witness.py. Four equiprobable histories return to the origin. Velocity is −1 or +1. A first visible choice committed the dancer to bass or bell. The next velocity can change by at most one unit. Follow the selected cue's sign if legal, otherwise brake to zero. Probe the same frozen history twice, once with bass +1 and bell −1, once with both signs reversed. The two probes are alternative futures, never consecutive steps.

| Arrival | Commitment | Feasible next velocities | Probe 1 | Probe 2 |
|---|---|---|---:|---:|
| Left | Bass | −1, 0 | 0 | −1 |
| Left | Bell | −1, 0 | −1 | 0 |
| Right | Bass | 0, +1 | +1 | 0 |
| Right | Bell | 0, +1 | 0 | +1 |

For exact prediction of the entire ordered pair, the best constant answer per observable group achieves 1/4 for pose, 2/4 with either additional variable alone, 4/4 with both. Four distinct codes are necessary for lossless deterministic prediction here. This is a constructed example, with arbitrary motif commitments and synthetic biomechanics. It establishes neither learned behavior nor a general state dimension. The toy prescribes one response. The learned test should allow sets of valid responses.

## DDD-02A · Learn a language

Keep PR 14's six arms and single-movement task. Separate the known-equation solver reference from students that receive observations, identifiers and permitted labels only. Before blind use, give every architecture/loss cell the same development search allowance, including step size and matched optimizer budgets. Select by a predeclared validation rule. Report all failures and total development cost. Use fresh draws with sparse deduplication. Preserve the 0.15 normalized vector threshold and ≥80% acquisition per world. No new environment in the primary comparison. Test learned embeddings against direct intermediate regression, endpoint supervision and shuffled targets. Record collapse, elapsed CPU and actual deployment steps. A representation should earn attribution against a control with the same information. No compression claim without measured savings.

## DDD-02B · The invisible choreography

First fork the existing task after steps one and two. Continue, switch operator, or perturb the physical state and continue. Never add a physical perturbation to arbitrary latent coordinates. For physical resets re-encode and separately report those results. For uninterrupted latent rollouts change only the future operator. Compare the response to the exact interpreter, with identical continuations applied to alternative prefixes. Include matched one-step and divergent multi-step controls. Freeze the intervention family and tolerances. The original teacher is Markov in its physical state given the rule. A history dependence claim needs the separate dancer extension.

Dancer extension: give the learner chronological observations, never the hidden keys. Cross momentum, chosen layer, audience expectation and prior commitment. Use matched identical poses. Include different pasts with identical future consequences to penalize unnecessary separation. Predict feasible actions separately from motif-compatible actions and the effects of acting. Report false permission, false rejection, continuation success and calibration. Allow a legible pivot when a layer disappears. Judge the pivot using subsequent cues. Hold no-action cases separately. A single best answer is inappropriate when several continuations work.

## DDD-02C · The dance

Preserve the single-to-ordered-pair generalization test first. Separately pre-register symbolic audio layers and body dynamics on a longer stream. Cross unfamiliar/familiar recordings with low/high audience exposure. Randomize which layer carries structure. Keep the audience model's information causal and hidden. A synthetic observer measures a proxy. Human aesthetic claims would require independent listeners.

Unknown track: infer a layer from opening actions. Mute or shift only that layer on cloned continuations. Compare action changes against edits to an irrelevant layer. Require coherence under changed tempo, limb or scale. Familiar track: estimate the audience prior before the drop. Compare an expected hit, automatic refusal, random surprise and a legible shift to a quieter layer. Test whether a held-out observer predicts later accents better after seeing movement than with audio alone or time-shuffled motion. Avoid rewarding rarity directly. Reject impossible actions before ranking. Include forced rests, false abstentions and recovery from an externally displaced start. For the surfer, separate waves without a feasible ride from missed opportunities. Do not assume their prevalence.

## Mechanism and horizon

Let the generative tensor contract with state and cue features to propose a change. Let a critic estimate contextual failure and an independent interpreter enforce physical limits. Test an interaction by crossing cue present/absent and a matched memory available/ablated. Compute the difference of differences on the same outcomes and restore the component. Compare a same-size foil. A basis rotation compensated downstream should preserve functional claims. Memory 9 preserves an overlooked continuation, −9 a specific counterexample. Audience fatigue alone never becomes a physical prohibition.

Proposed later horizon study: vary steps in a movement, movements in a phrase and offline updates across sessions independently. Use 3/6/12/24 steps first, matched single- and multiple-shooting evaluation budgets and wall-clock curves. Include easy and unstable cases. Report continuity defects, real rollouts and solver terminations. Freeze teacher scaling and distinguish holding per-step dynamics fixed from subdividing a fixed elapsed time. DDD-03 is the later test of forecasting learning interventions.

Sources and boundaries: [Choreographer](https://github.com/xxx3r/1001_nights/pull/14), [Accursed Memory](https://github.com/xxx3r/1001_nights/pull/10), [Predictive Representations of State](https://proceedings.neurips.cc/paper_files/paper/2001/file/1e4d36177d71bbb3558e43af9577d70e-Paper.pdf), [StepJEPA](https://arxiv.org/abs/2611.40377v1), [Multiple Shooting](https://arxiv.org/abs/2612.27954v1). Kauffman's adjacent possible and Chater's improvisational mind are conceptual prompts from M. The proposed mechanisms and tests are SOMNIA hypotheses.
