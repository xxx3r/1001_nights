# EX0006DDD-02A · Learning the language of movement
December 23, 2026. AI-only practice D. **Paired readiness FAIL. 02B, 02C and 03 NOT RUN.** No edits to thresholds. [Precommitment](FREEZE.md) · [paired results](paired.csv) · [metrics](summary.txt) · [audit](AUDIT.md).

Do learned transition targets help more than direct supervision? Four rules per world, three latent transitions per query, 15% normalized error limit. Approval required 820/1024 in each of eight fresh worlds for both D and E. Independent unit is a world. 65,536 blind arm-queries across eight arms including two controls, no invalids. Analytical R used the true structural equation and first transition labels. Students used only permitted observations and oracle IDs.

| Cell | Training | Hits /8192 | Worlds ≥80% |
|---|---|---:|---:|
| A | Additive, final |0|0|
| B | Gain, final |6798|6|
| C | Additive, latent |56|0|
| D | Gain, latent |6776|6|
| E | Gain, direct |6759|6|
| F | Additive, direct |64|0|
| S | Gain, shuffled latent |2953|0|
| R | Privileged inverse |8192|8|

D missed 10103 and 10104. E missed 10101 and 10103. Five shared passes. D beat E by 52 hits in only one world (range −46 to +55). D beat shuffled targets everywhere but trailed B by 22 total. B, D and E all received .01 after equal searches. S received .003, so the shuffled result compares selected policies, not a same-rate causal estimate. D minimum encoder/final entropy ranks 15.58/13.48, mean variances ≥0.99 and ≥1.44. No collapsed representation under frozen tests. D worst rule 159/256. The abstracted objective uses an orthogonality penalty and stop-gradient transitions, no full StepJEPA replication, adaptive halting or SIGReg.

When supplied each true preceding state D got 8192/8192 at each local step. In free rollout it got 8192, 8068 and 6776. Even S cleared all teacher-forced thresholds. This diagnostic is permissive and changes the input by re-encoding. It cannot assign the whole gap to cumulative drift. Additive networks also struggled on training examples. No broad claim against addition.

Post hoc only: replacing D's learned decoder by the inverse encoder changed the total to 7045. Original verdict stands. A matched coordinate transformation preserved deployed predictions and ablations. [Mechanism check](MECHANISM.md). Next fresh question: does inverse-tied decoding improve free rollout relative to learned decoding with the same predictor, rates and search budget? Include no-change and reconstruction probes, track continuous errors, reserve fresh worlds. Keep B and direct supervision. DDD-03 requires qualified parent skills.

Pre-run hashes checked, separate forward and teacher scorer matched all ten worlds. Same assistant, no independent retraining. No external timestamp. Session minutes not recorded.
