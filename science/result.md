# How much nonadditivity can a small Schmidt tail hide?

For channels Φ, Ψ on arbitrary finite systems, define a pure input's entropy deficit in nats as

```math
\Delta(\psi)=S_{\min}(\Phi)+S_{\min}(\Psi)-S((\Phi\otimes\Psi)(|\psi\rangle\langle\psi|)),
```

where Sₘᵢₙ is the minimum output von Neumann entropy over normalized states. Positive deficit witnesses failure of minimum-output-entropy additivity for the pair. [Zhen and Wang](https://arxiv.org/abs/2612.35180) rule this out for inputs of Schmidt rank at most two. Does a state arbitrarily close to this set enjoy dimension-independent stability?

## The tail law

Write the Schmidt probabilities in decreasing order and let δ be the mass beyond the first two. Let G(r) be the supremum of Δ over channel pairs and pure inputs of Schmidt rank ≤r. Let H(δ,r) be the same supremum with exactly δ in the tail and tail rank at most r. For r≥1 and 0 < δ ≤ 1/3,

```math
\delta G(r)-h(\delta)\le H(\delta,r)\le\delta G(r)+15\sqrt\delta,
```

where h is binary entropy in nats. Thus an arbitrarily small tail can support unbounded deficit as the available rank grows. In contrast, if q is the normalized tail distribution, each individual input obeys

```math
\Delta(\psi)\le 2\delta S(q)+15\sqrt\delta.
```

Here S(q) is the Shannon entropy of q. Consequently δS(q) tending to zero suffices for stability, independent of both channel output dimensions. In particular, δ log r→0 suffices. The exact growth of G(r) and the optimal vanishing remainder are not needed for this conclusion. The upper estimate uses the rank-two theorem of Zhen and Wang. The inference of unbounded violations uses the two-copy unbounded gap in [Appendix B, Corollary B.1](https://arxiv.org/abs/2612.47141). Those inputs and the exact zero-tail case are prior results.

[Reading route](README.md) · [Separating the two Schmidt sectors](decomposition.md)
