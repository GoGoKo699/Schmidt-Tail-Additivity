# Decompose the input, keeping the coherence

Write ψ=√(1−δ)u + √δ w with u and w the normalized leading and remaining Schmidt components. Their local supports are orthogonal on each side. Put Λ=Φ⊗Ψ, P=Λ(|u⟩⟨u|), Q=Λ(|w⟩⟨w|), X=Λ(|u⟩⟨w|), and ρ=Λ(|ψ⟩⟨ψ|). Both partial traces of X vanish because the Schmidt supports are disjoint on both sides and both maps preserve trace.

We first prove a dimension-free entropy inequality

```math
S(\rho)\ge(1-\delta)S(P)+\delta S(Q)-15\sqrt{\delta}.
```

The difficulty is the coherent term. A direct continuity bound in output dimension would not give this inequality. Let t=√δ and Ω=(1+t)(P+tQ). The weighted Cauchy–Schwarz inequality before applying Λ shows ρ≤Ω. For a test vector with amplitudes x,y along u,w, its input expectation is bounded by (1−δ+t)(|x|²+t|y|²). Applying the positive map preserves this order. Also Ω≥P and Tr Ω=(1+t)². Operator monotonicity of log gives

```math
S(\rho)\ge-\mathrm{Tr}(\rho\log\Omega).
```

For either T=P or T=Q, nonnegativity of relative entropy against Ω/Tr Ω implies −Tr T log Ω ≥ S(T)−log Tr Ω. This costs at most 2t in the weighted sum. It remains to show that |Tr X log Ω| is bounded.

[Entropy deficits and the tail law](result.md) · [Reading route](README.md) · [A dimension-free interference bound](interference.md)
