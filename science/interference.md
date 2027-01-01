# A uniform bound for the interfering term

A product density σ dominates P/16. To see this, use the product of the uniform densities on the two leading Schmidt supports before the channel. This product dominates |u⟩⟨u|/4. Apply the product channel to the uniform product and mix each resulting factor with equal weight of its own fully mixed state. This gives a full-rank product σ with σ≥P/16. The uniform input supports avoid a dependence on the smaller of the two Schmidt probabilities. Since log σ is a sum of local terms, Tr X log σ=0.

For any positive A≥cP with c>0,

```math
\mathrm{Tr}\bigl[P(\log P-\log A)^2\bigr]\le1/c+\mathrm{Tr}(A).
```

Use spectral bases with eigenvalues pᵢ and aⱼ. The left side is Σ pᵢ |⟨i|j⟩|² log²(pᵢ/aⱼ) over positive eigenvalues. Terms outside the support of P have zero weight. Use log² x ≤ $`x+x^{-1}`$, which follows from 2 cosh y ≥ y². The two resulting sums are bounded by Tr P² A⁺ ≤ 1/c and Tr A, where A⁺ is the inverse on the support. Indeed, for any η>0 the inverse of A+ηI is bounded above by the inverse of cP+ηI. Multiply by P² inside the trace and let η decrease to zero. All logarithms on kernels can be treated by limits on the relevant supports. In particular X is supported on supp(P+Q) on both sides, by the positive 2×2 operator block induced by Λ.

Apply the estimate separately to Ω and σ. Use the triangle inequality for the seminorm ‖B√P‖₂. It gives

```math
\|(\log\Omega-\log\sigma)\sqrt P\|_2\le \sqrt5+\sqrt{17}.
```

With a common Stinespring isometry V for Λ, Tr XB=⟨Vw|(B⊗I)|Vu⟩. For Hermitian B this is bounded in absolute value by ‖B√P‖₂. Applying it to log Ω−log σ bounds the coherent term by 2t(√5+√17). Together with normalization this costs less than 15t.

Subtracting the entropy inequality from the two fixed minima proves Δ(ψ)≤(1−δ)Δ(u)+δΔ(w)+15√δ. The rank-two theorem gives Δ(u)≤0. The deficit of w cannot exceed the mutual information of its output, since each marginal entropy is at least the corresponding minimum. Local data processing bounds that mutual information by 2S(q). This proves both upper estimates and G(r)≤2 log r.

[Separating the two Schmidt sectors](decomposition.md) · [Reading route](README.md) · [Channels with flagged sectors](flags.md)
