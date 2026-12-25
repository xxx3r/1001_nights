# The price of a remembered path
December 23 · M's proposed diagrammatic calculus, annotated. This is a working hypothesis for SOMNIA. The source theorems and the proposed intervention rules serve different purposes.

## Which part of the map is measured?

OpenAI, *Arithmetic tensor geometry*, supplied paper dated Dec 9, 2026, Theorem 1.1 and Corollary 1.2. A shared index of size d on planar sites I costs Δ(I) log₂ d, where Δ is half the convex hull perimeter. For two sites this is their distance. An equilateral unit triangle costs 1.5 per bit asymptotically. A Steiner tree is a different routing model. A cost is not a linear propagation amplitude.

For a product Y of shared indices on S, the theorem uses Y=Z+G+L, with Z dyadic at b fractional bits and G entrywise divisible by 2^q. Let α=log₂(1+3‖L‖F/‖Y‖F), β=b/(b+q). For α+β<1 the finite bound gives

P(Z) ≥ (1−α−β)w(Y) − (α+β)diam(S)log₂ D_Y − Δ(S)log₂ 3.

D_Y counts all entries. To use the per-copy statement track the number of summands, the vanishing relative error and b/q→0. The two summands G and L may violate one another's bounds. With Y=1, Z=−3, G=4, L=0, q=2, the split is exact although the ordinary residual is 4. A simultaneous norm constraint on one residual is an additional design. No general per-wire all-primes convergence test follows.

[Pengbin Feng, §4 and Theorem 14.3](https://arxiv.org/abs/2612.21913v1). The useful warning is about prescribed pairings. In that two-route retrieval model, with bounded b/q and widths at exponents ρ,σ, relative error tends to one for ρ²+σ²<4. At ρ=σ=1.2 this excludes useful recovery even though their sum exceeds 2. Establish the encoding, routing class, asymptotic family and decoder before importing any obstruction into a learner. No such reduction has been established for DDD.

## A calculus we can actually check

Unroll a finite recurrent graph. For fixed input and baseline define an intervention switch per *occurrence*. For multilinear contraction C and tensors Bᵥ + λᵥ δTᵥ, distribute the product. The coefficient for subset S contracts δT on S and B elsewhere. Equivalently, for any scalar or vector score f under consistent binary interventions,

I(S)=Σ_{R⊆S} (−1)^{|S|−|R|} f(R), and f(K)=Σ_{S⊆K} I(S).

This is ordinary Boolean Möbius inversion. For nonlinear networks it still reconstructs switch settings, without implying unique physical paths. Tying switches across occurrences changes the question. A local first-order propagator from k to t is J_{t−1}⋯J_k along a stated trajectory. Hessians couple pairs of perturbations at second order. Only a time-independent linear operator with appropriate convergence justifies an infinite Neumann expansion. A finite unroll needs no such assumption. Propagators need not attenuate with distance.

Read a component with a declared basis and readout. Clamping one index selects a contribution, not automatically a conditional probability. Ablate against zero and matched means. Patch from a type-compatible donor. Restore only chosen incoming edges in the same damaged background. Record off-distribution activations and restore exact outputs. Test high-level interventions against low-level ones under a fixed abstraction map. An interaction score alone cannot validate that map.

## Why the naive no-go rule fails

Set f(i,j)=diag(1−ij,ij) for two binary switches. Every realized output has matrix rank one. The mixed contrast diag(−1,1) has rank two. The contrast combines four runs. It cannot on its own lower-bound the width of one run. A valid capacity argument must charge the combination or encode the jointly requested table as the target. For a single exact tensor across a specified cut, flattening rank cannot exceed the product of crossing dimensions. This simpler test is a starting point.

## Coarse-graining proposal

Contract a block exactly on its open boundary first. Declare external site coordinates, index dimensions, coefficient ring, decoder and error budgets. Compare exact elimination, SVD and a dyadic alternative including all new routing costs. Require unchanged external responses under held-out patches, including Memory −9 and its valid neighbor. Include an unchanged block as a candidate. Monotone cost is then a selection rule. A plateau need not saturate a lower bound or define an RG fixed point.

For propagated error e' = A e + δ use ‖e'‖∞ ≤ ‖A‖∞ ‖e‖∞ + ‖δ‖∞ and ‖e'‖p ≤ max(‖A‖p ‖e‖p,‖δ‖p) in a compatible arithmetic model. Simple sum/max bookkeeping requires nonexpansion or an already propagated error. Division by p amplifies p-adic error. No automatic survival of short wires or modular invariants. A first future test should use a known shared-index target and a specified pair of routes before attempting neural compression.

## A measured coordinate check

[02A exploratory audit](https://github.com/xxx3r/1001_nights/blob/f3f066ce2b9b661c768e911bfc8967fe3251b3fe/nights/2026/12/2026-12-21-ex0006ddd/02A/MECHANISM.md) tested a conjugated one-coordinate deletion on 8192 learned trajectories. Maximum component discrepancy below 7e−15 with a transported intervention. Median L2 discrepancy 1.2015 for a naive same-index deletion. This is a change-of-basis sanity check. E and EE remain unrun.
