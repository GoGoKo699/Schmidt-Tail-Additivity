# Can tiny Schmidt tails hide large entropy deficits?

**Yes, even an input close to Schmidt rank two can cause arbitrarily large violations of minimum-output-entropy additivity.** Controlling the entropy carried by the small tail restores stability.

Let G(r) be the worst two-channel entropy deficit for pure inputs of Schmidt rank at most r. Let H(δ,r) be the worst deficit when the Schmidt probabilities beyond the top two have total weight δ and at most r nonzero entries. For 0 < δ ≤ 1/3 the two obey

```math
\delta G(r)-h(\delta)\le H(\delta,r)\le \delta G(r)+15\sqrt{\delta}.
```

Here h is binary entropy in nats. An operator bound controls coherent interference with no output-dimension term. A channel with orthogonally flagged sectors gives the lower estimate. If the tail carries vanishing entropy, the deficit must vanish or be negative.

The rank-two endpoint and unbounded channel examples are imported theorems. The estimates concern pure inputs to arbitrary finite channels. The growth rate of G(r) and the best vanishing remainder stay open in this analysis.

## Read and reproduce

- [Entropy deficits and the tail law](science/result.md)
- [Separating the two Schmidt sectors](science/decomposition.md)
- [A dimension-free interference bound](science/interference.md)
- [Channels with flagged sectors](science/flags.md)
- [30 milestones](learning/README.md) · [Related work](references/README.md) · [Reading guide](llms.txt)

Run `python3 verification/check.py` from the repository root using Python 3.10 or later with NumPy. The [verification guide](verification/README.md) gives the expected output and the limits of the checks.

## Purpose and contact

This repository serves as a record of the work and a guide for the author’s self-directed learning. For discussion or potential collaboration, please contact Ruge Lin at [gogoko699@gmail.com](mailto:gogoko699@gmail.com).
