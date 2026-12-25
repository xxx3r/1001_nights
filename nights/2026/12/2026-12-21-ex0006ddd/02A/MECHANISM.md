# The same gesture in two coordinate systems
Exploratory algebra using already fitted 02A checkpoints. No new training, causal-abstraction claim or 02B qualification.

The student uses row vectors z=xU, a learned square encoder U and decoder L. The gain cell is z′=z+(tanh(zW) ⊙ cG)V. All fitted D encoders were invertible (maximum condition number 1.408 or less). Thus in coordinates x=zU⁻¹ the same transition is x′=x+(tanh(xUW) ⊙ cG)VU⁻¹, with output x′UL. This removes an explicit intermediate change of basis while preserving the function. It does not remove time steps or prove representation learning useless. Training in the two parameterizations need not be equivalent.

Delete coordinate zero in z after step one with a diagonal projector J. In x use UJU⁻¹. On 8192 D trajectories the maximum component discrepancy across the two patched executions was 6.83e−15 or less. Applying the same diagonal J in x instead produced median L2 discrepancy 1.2015. The median original patch effect was 0.7309. These norms are unnormalized. Restoration and the rank-contrast counterexample are tested in interaction.py.

A relation can survive re-expression even when the coordinate label does not. For Memory −9, carry the intervention along with a change of basis. A named unit or a weighted diagram still needs a behavioral test. No wire-cost obstruction, physics correspondence or listener inference follows from this identity.
