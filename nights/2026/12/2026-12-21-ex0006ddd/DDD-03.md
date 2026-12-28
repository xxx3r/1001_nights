# 03 · The Dream

**Question.** Can a predictor anticipate the consequences of an intervention on a learner it has never seen?

Let Sₙ = (parameters, memory, optimizer, history). The actual transition is a bounded training operation U(Sₙ,aₙ). Freeze independent learner checkpoints after qualified acquisition. Fork each parent into no-op, ordinary rehearsal, new-rule update and mixed replay. Use fixed minibatch budgets, record exact update inputs and seed, and restore the same parent before each fork. Include action payloads in predictor inputs or average over explicitly sampled payloads. Keep all descendants and their entire world in one train, development or test partition.

## What the surfer may observe

Compare behavior on permitted probes alone, raw parameter summaries alone, and both with memory and optimizer state. Encode observations as zₙ, predict ẑₙ₊₁ = P(zₙ,aₙ). Decode per-rule future error, loss of earlier hits and acquisition. Supervise on actual successor observations and outcomes in training worlds only. Scored future queries remain hidden. Freeze the forecaster before held-out interventions. Prediction is external to the target learner. No autonomous edits.

**Decisive pair.** Clone identical weights and memory with different valid optimizer moments from controlled histories. Supply the identical next batch, preserve moments across the update and measure actual divergence. A behavior-only forecaster receives identical inputs. For two equally likely scalar outcomes y and y′, its best mean squared error is at least (y−y′)²/4. If outcomes coincide the pair is uninformative. Include optimizer reset as a negative control. Separate deliberately transplanted moments from naturally occurring histories.

## Decision proposal

Compare persistence, action-only means, ridge, nearest neighbors, a direct supervised MLP, shuffled actions and exact simulation. Charge all probes and model training. Primary score is mean absolute error in predicted change of old-rule hit rate, averaged equally over actions, parents then worlds. Proposed gate: ≥10% lower error than the strongest development-selected cheap baseline in each held-out world, improvement over shuffled actions, and correct ordering on ≥75% of pairs with actual separation ≥5 pp. Report eligible and total pairs. Zero eligible pairs leave ordering unresolved. Report missed regressions, false alarms, calibration and multi-update drift separately. Direct simulation is the accuracy and cost reference.

## Later · EX0006DDDD

Only after reliable forecasts, compare fixed curricula, random search, CEM, single shooting and PALM-inspired multiple shooting under equal compute. Optimize intermediate latent states and actions with augmented-Lagrangian consistency penalties. For discrete actions specify relaxation, rounding and exact replay. Record constraint residuals and predicted versus realized gains. Execute proposals in disposable learners, enforce independent protected constraints, reject infeasible paths and roll back. No planning experiment is authorized by this design.
