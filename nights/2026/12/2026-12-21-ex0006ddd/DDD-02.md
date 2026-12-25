# 02 · The Prediction

**Question.** Given a qualified learner, does prediction in representation space improve two-movement composition beyond seeing intermediate targets directly?

Save the exact three-step trace x₀…x₃ from the same synthetic teacher family. Encode zₖ = E(xₖ). Predict the next state with P(ẑₖ,c), initialized at E(x₀). Decode the final state and score actual outputs. Use a shared step predictor. During evaluation only the starting input and context enter. Never feed true intermediate states into a scored rollout.

| Conditioning | Final loss only | Final + latent prediction | Final + direct step regression |
|---|---|---|---|
| Concatenation | A | C | F |
| Multiplicative | B | D | E |

For latent arms add Σₖ ‖ẑₖ₊₁ − stopgrad(E(xₖ₊₁))‖². Include collapse controls on targets and predictions, inspired by StepJEPA. For direct arms regress decoded intermediate vectors against the same x₁,x₂,x₃ using identical rollouts. Match the encoder, decoder, optimizer budget, available trace data and regularization where applicable. Separate a regularization-only control if crediting the latent objective. Final-only arms deliberately ignore step labels. D versus B alone cannot isolate the effect of the embedding.

Precommit collapse diagnostics including variance, effective rank and a shuffled-target intervention. Compare one-step teacher forcing against self-rollout only as a diagnostic. Count six actual transitions for two movements. No depth saving follows automatically.

Proposed blind panel: 64 fresh starts for each of 16 ordered pairs, balanced dense and sparse. Fit singles only. Feed the first decoded prediction to the second movement. Require D ≥80% at the 0.15 final error limit and ≥5 pp over E per world, retaining ≥80% on fresh singles. Report D−B, C−A, D−E, C−F and their conditioning interactions. If E ties D, ordinary intermediate supervision remains sufficient to explain the benefit. Invalid or collapsed representations cannot support a latent mechanism claim.
