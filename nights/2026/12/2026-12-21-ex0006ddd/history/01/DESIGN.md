# 01 · The Movement

**Question.** With rule identity supplied, can direct multiplicative conditioning achieve precise acquisition where concatenation failed?

For the DD residual x + g(x,c) − g(0,c), an affine g = Ax + Bc + b yields x + Ax. The context cancels. For nonlinear g the local input Jacobian is I + ∂ₓg(0,c), which can vary with c. Cancellation proves an affine limitation only. Check the variation directly using identical inputs, swapped contexts and finite differences.

## Paired design

Use the [DD generator](https://github.com/xxx3r/1001_nights/blob/5cfd58881963dcd76bdcbe6eb4c7989f432011d9/nights/2026/12/2026-12-20-ex0006dd/PROTOCOL.md) with fresh seeds. Four rules per world, 16 dimensions, three teacher steps x ← x + 0.35 tanh(UᵀPⱼUx). Only final input/output pairs and oracle rule identifiers are available for fitting. No teacher matrices. Start with 512 examples per rule, equal dense and four-coordinate families, Adam 512 updates of 64 as in DD. Use a separate balanced 64 per rule for development and fresh 256 per rule for blind evaluation. Keep rule-level counts. Full-vector error ‖ŷ−y‖₂/max(1,‖y‖₂) ≤0.15 defines a hit.

| Arm | Mechanism |
|---|---|
| A | Reproduce DD concatenation and zero subtraction. Also compact the padded context for a strong matched control. |
| B | Primary. Apply feature-wise gain from c after a shared hidden nonlinearity. Preserve exact zero. |
| C | Constrain r partial channels in x + U diag(a(c)) Vx, compare nonlinear tanh(Vx) at the same r. |
| D | Conditional matrix from a learned sum of full basis matrices. Compare to its equivalent flattened product implementation. |
| E | Independently trained experts as capacity reference, with all storage counted. |
| F | Per-rule least squares and nonlinear ridge features. Exact three-step teacher as privileged reference. |

B and nonlinear C coincide for some widths and gain maps. In that case treat C as a rank ablation. Check algebraic equivalents numerically. Do not count reparameterizations as independent wins.

Preselect widths by parameter and operation counts only. Match useful trainable parameters and executed compute within a proposed 5% for A versus B, same examples, updates, initialization policy and oracle access. Count both zero-subtraction passes. Exclude permanently inactive padding from useful capacity. If simultaneous matching fails, report separate parameter and compute frontiers and withhold a matched advantage claim.

Proposed primary criterion in every blind world: B reaches ≥80% and exceeds compact A by ≥5 percentage points. Separate threshold success from comparative gain. Report training error, per-rule medians, context swaps, exact zero and worst family. A tie at high fidelity would permit the next night while defeating the proposed advantage. No stage-two learning until acquisition qualifies.

