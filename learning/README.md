# A learning route through schmidt tail additivity

## From the textbook to the model

John Watrous, [*The Theory of Quantum Information*](https://cs.uwaterloo.ca/~watrous/TQI/), Cambridge University Press, 2018.

Use [§2.2.2 on channel representations](https://cs.uwaterloo.ca/~watrous/TQI/TQI.2.pdf) and [§5.2 on quantum entropy](https://cs.uwaterloo.ca/~watrous/TQI/TQI.5.pdf). The book's isometric representation becomes the common isometry V acting on two orthogonal input vectors. Output entropy and relative entropy use natural logarithms here. The key new step compares a logarithm against a product reference so that unwanted local terms cancel. The two research endpoint results are listed separately in the references.

## The 30 milestones

Ten preliminary steps introduce the two extremal questions and the role of rank. Twenty further steps follow the interference estimate, its entropy consequence and the channel construction that shows why the tail coefficient matters.

Each step lists the preceding step it builds on. The linked section identifies where the connection enters the argument.

### Background and preliminaries

| Step and prerequisite | Question | Understanding target and connection |
|---|---|---|
| M01 · start | What does a channel output entropy measure? | The eigenvalue distribution of the output quantifies mixedness in natural logarithmic units. [Entropy deficits and the tail law](../science/result.md) |
| M02 · M01 | How is a local minimum defined? | A minimum is taken over all input density matrices of one finite channel. [Entropy deficits and the tail law](../science/result.md) |
| M03 · M02 | How can two channels have a positive deficit? | A joint input may produce less entropy than the sum of the local minima. [Entropy deficits and the tail law](../science/result.md) |
| M04 · M03 | What does a Schmidt probability represent? | A squared Schmidt coefficient is an eigenvalue of either reduced state of a pure input. [Entropy deficits and the tail law](../science/result.md) |
| M05 · M04 | Which probabilities enter the tail? | Only the total mass beyond the largest two contributes to δ. [Entropy deficits and the tail law](../science/result.md) |
| M06 · M05 | How are mass and rank different? | The same small tail weight can spread over arbitrarily many dimensions. [Entropy deficits and the tail law](../science/result.md) |
| M07 · M06 | Which endpoint theorem matters? | The imported rank-two result rules out a positive deficit on the leading component. [Entropy deficits and the tail law](../science/result.md) |
| M08 · M07 | What does an unbounded gap mean? | For every requested deficit some finite channel pair achieves it, with no fixed dimension promised. [Entropy deficits and the tail law](../science/result.md) |
| M09 · M08 | How does the supremum differ from a maximum? | A construction can approach an extremal value without a known optimizing pair. [Entropy deficits and the tail law](../science/result.md) |
| M10 · M09 | Why compare two different suprema? | G measures unrestricted rank-r inputs while H prescribes a near-rank-two shape. [Entropy deficits and the tail law](../science/result.md) |

### Narrative and innovation

| Step and prerequisite | Question | Understanding target and connection |
|---|---|---|
| M11 · M10 | What is the normalized decomposition? | The head and tail amplitudes are square roots of complementary probabilities. [Separating the two Schmidt sectors](../science/decomposition.md) |
| M12 · M11 | Why keep the interference operator? | Replacing the pure superposition by a mixture can change the joint output entropy. [Separating the two Schmidt sectors](../science/decomposition.md) |
| M13 · M12 | What vanishes locally? | Orthogonal Schmidt supports annihilate both partial traces of the cross operator. [Separating the two Schmidt sectors](../science/decomposition.md) |
| M14 · M13 | How is the joint state majorized in operator order? | A weighted Cauchy–Schwarz bound produces an unnormalized operator above the true output. [Separating the two Schmidt sectors](../science/decomposition.md) |
| M15 · M14 | Why use a square-root weight in Ω? | The normalization cost and coherent amplitude then both have size √δ. [Separating the two Schmidt sectors](../science/decomposition.md) |
| M16 · M15 | How does operator monotonicity enter? | The logarithm preserves the order of positive operators on the relevant support. [Separating the two Schmidt sectors](../science/decomposition.md) |
| M17 · M16 | What can relative entropy control? | Normalizing Ω bounds the loss in each separate diagonal term by log Tr Ω. [Separating the two Schmidt sectors](../science/decomposition.md) |
| M18 · M17 | Why choose uniform local supports? | Their product dominates the head state with a fixed factor even for tiny second Schmidt probability. [A dimension-free interference bound](../science/interference.md) |
| M19 · M18 | Why regularize after the channels? | Mixing local outputs with full-rank states keeps the logarithm defined. [A dimension-free interference bound](../science/interference.md) |
| M20 · M19 | Why can a product logarithm be subtracted? | It splits into two local operators, both invisible to the cross term. [A dimension-free interference bound](../science/interference.md) |
| M21 · M20 | What do two spectral bases provide? | Squared overlap weights turn a noncommutative second moment into a scalar sum. [A dimension-free interference bound](../science/interference.md) |
| M22 · M21 | How is each logarithmic ratio bounded? | Two reciprocal terms bound its square and can be summed without counting dimensions. [A dimension-free interference bound](../science/interference.md) |
| M23 · M22 | How does the inverse inequality work? | Regularization on the support converts domination by cP to an inverse weighted trace bound. [A dimension-free interference bound](../science/interference.md) |
| M24 · M23 | What does a common Stinespring representation retain? | Both vectors use the same isometry so their interference is a matrix element with a controlled norm. [A dimension-free interference bound](../science/interference.md) |
| M25 · M24 | What is the combined entropy remainder? | The normalization loss and two interference terms together cost less than 15√δ. [A dimension-free interference bound](../science/interference.md) |
| M26 · M25 | Why can the tail entropy replace its rank? | Mutual information bounds deficit and local channels cannot raise the pure tail's initial correlations. [A dimension-free interference bound](../science/interference.md) |
| M27 · M26 | How are arbitrary witnesses embedded? | Add an input sector that emits a minimum-entropy state with an orthogonal flag. [Channels with flagged sectors](../science/flags.md) |
| M28 · M27 | Why leave both local minima unchanged? | Mixing flagged branches adds a nonnegative entropy of the branch label. [Channels with flagged sectors](../science/flags.md) |
| M29 · M28 | Where does the binary penalty arise? | The two output flags agree, so the joint output pays binary entropy once. [Channels with flagged sectors](../science/flags.md) |
| M30 · M29 | When can vanishing weight mask unbounded violation? | The tail ranks may grow fast enough for δG(r) to diverge, but vanishing tail entropy excludes that behavior. [Channels with flagged sectors](../science/flags.md) |

[Scientific reading route](../science/README.md) · [Sources](../references/README.md) · [Overview](../README.md)
