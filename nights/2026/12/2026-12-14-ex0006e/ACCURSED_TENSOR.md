# SOMNIA · The Accursed Tensor
Prospective mechanism, December 14. No trained tensor or measured results.

## From correction to a repertoire
Scalar η gives a uniform residual correction; a diagonal vector gives coordinate-specific corrections; matrix B mixes residual coordinates. A tensor in ML is a multidimensional array (matrix = order two; order is not decomposition rank). Add an index because it represents a meaningful relationship, not because a dimension threshold was crossed.

Let r=b−F_c(x), T in R^(d×d×m), context embedding u in R^m. Define
B(u)_{ij}=Σ_a T_{ija}u_a,
x_(k+1)=x_k+B(u)r_k.
Equivalently flatten T into W in R^(d×dm) and compute W(u⊗r), up to fixed index ordering. One-hot u retrieves a slice; distributed u mixes slices. If u depends on state or residual, the overall update can be nonlinear, even though it is linear in r for fixed u. A fixed context-conditioned matrix does not itself express arbitrary nonlinear operators.

Illustrative slices M1=I, M2=[[0,-1],[1,0]], M3=[[1,1],[0,-1]]. Context weights form B=aM1+bM2+cM3. Addition/mixing differs from sequential composition B2 B1 (order matters); neither automatically discovers programs. A program may be an ordered sequence of slices or a generated operator, not just a stored answer. Context given by the experiment is supplied routing, not autonomous discovery.

Near a solution, a fixed learned B yields e_(k+1)≈(I−B J_F(x*))e_k; ideal local inverse Jacobian motivates adaptation. For a general learned G(c,b,x,r) the local derivative includes G_x−G_r J_F, and the target must be a fixed point (G at zero residual = 0). Tensorization alone guarantees neither fixed points, stability, nor safety. Test contraction, residual-zero drift, perturbations and out-of-distribution states.

## Memory 9 and factorization
Let operators B_i=Σ_a c_ia M_a with shared basis M_a. For L dense d×d operators, storage Ld² scalars vs md²+Lm for m basis matrices and L coefficient vectors, excluding router/metadata. Savings require m(d²+L)<Ld² plus adequate fidelity. If operators are unrelated or coefficient/router overhead is large, tensorization can cost more. A stack alone is not compression. Factorizations have gauge/basis ambiguity; slice semantics are not identifiable without role constraints. Compare dense independent records, flat context-product matrix, factorized tensor and equally sized MLP; the first two tensor/flattened implementations are mathematical equivalences when capacity and routing match.

Memory 9 may survive as a distributed relationship rather than a literal retained slot, but causal ablation of the rare structural component, matched foil, and restoration must distinguish that from generic capacity effects. Measure reachable programs P_K(M) rather than individual diversity alone; dependence on grammar and workload is explicit. BB's rt/120 ceiling applies only to the original representation and task distribution.

## Protected sector
Conceptual heterogeneous memory M=(T_gen,T_crit,C), where generative tensors propose programs, critic tensors recognize/predict contextual failure, and independent C defines admissibility. May also include matrices, vectors, symbolic constraints, provenance and bounded episodic records. A logical slice for counterexamples is possible when shapes match, but separate typed memory/access is safer and easier to audit. Negative coefficients are not unethical memories. An arbitrary learned slice is not intrinsically negative, protected, or interpretable.

Read/write contract: generator may read authorized capabilities; critic reads candidate/context and protected evidence and returns risk/uncertainty or veto; executable decoder must not turn negative examples into positive demonstrations. Independent admissibility rule cannot be modified by the candidate or reward optimizer. Consolidation can propose changes to capability/critic, subject to independent tests and authorization; it cannot silently delete protected constraints. Retain reason, context and provenance; permit correction of false or obsolete constraints via explicit review, and privacy-aware deletion of raw records without pretending deletion from learned weights is guaranteed.

Unknown cases: abstain or safe fallback; evaluate false positives and false negatives separately. A critic alone is fallible; a hard shield with verified model/spec only guarantees the properties it actually checks. Neither perfect generalization nor guaranteed safety follows from the architecture.
