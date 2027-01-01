# Saturating the coefficient of the tail

For an arbitrary rank-r-or-lower witness w, extend each channel's input by a new two-dimensional sector. Measure which sector is occupied. On the original sector use the original channel and append a flag. On the new sector discard its input and prepare a minimum-entropy output with the opposite flag. Orthogonal flags make the branch entropy nonnegative, so neither local minimum changes.

Use a superposition of a Bell state in the two new sectors with weight 1−δ and the original w with weight δ. The two new Schmidt probabilities (1−δ)/2 are at least every tail probability, including the equality case δ=1/3. The joint output is block diagonal, with aligned flags. Its deficit is exactly δΔ(w)−h(δ). Taking a supremum proves the lower estimate even when no maximizing channel pair exists.

In particular, for any δ tending to zero and any requested sequence of growing deficits one can choose witnesses large enough to achieve them. The trace distance from the normalized projection onto the first two Schmidt terms is only √δ. Conversely, whenever δG(r) converges to a finite constant, the worst deficit converges to that same constant. This is a statement about pure inputs to a channel pair, with no assertion of uniform continuity for channels close in diamond distance or of an exact rank threshold for violations.

[A dimension-free interference bound](interference.md) · [Reading route](README.md) · [Sources](../references/README.md)
