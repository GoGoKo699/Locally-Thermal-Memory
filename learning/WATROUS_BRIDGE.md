# From quantum state discrimination to a hidden bit

[30 milestones](MILESTONES.md) · [Theorem and model](../science/model.md) · [Proof route](../science/README.md)

Imagine a memory whose owner can hand any pair of spins to an observer without revealing the bit. The owner later receives **all** the spins after storage. How much of the bit can still be read?

## Three spins and one hidden bit

Choose two independent fair signs. Choose the third so that the product of the three is positive for message 0 and negative for message 1. Prepare a spin along the positive or negative Z axis for each sign, then forget the random choices.

| Message | Four equally likely sign strings |
| --- | --- |
| 0 | `+++` · `+--` · `-+-` · `--+` |
| 1 | `++-` · `+-+` · `-++` · `---` |

Read any two columns of the strings in either row. Every pair of signs occurs exactly once. The density matrices are diagonal, so each pair has the full maximally mixed two-spin state. Even a joint quantum measurement on that pair gives no clue.

Now let each spin retain a fraction r of its polarization independently. Measure all three spins along Z and multiply the reported signs. Each reported sign agrees with its input with probability (1 + r)/2. The mean product of the three error signs is r³, so the probability of **correct** parity is (1 + r³)/2.

At half polarization retention the success probability is 9/16. This is optimal for this particular encoding. Each output string has probability (1 + r³)/8 when its parity agrees with the message and (1 − r³)/8 otherwise. Both states are diagonal, so choosing the more likely message for each string achieves the quantum optimum.

The example illustrates [M01–M07](MILESTONES.md). It also exposes a weakness. Storing the message in the parity of a very long string multiplies together many attenuation factors. A different way to hide the bit is needed.

## Where to enter the book

Use John Watrous, [*The Theory of Quantum Information*](https://cs.uwaterloo.ca/~watrous/TQI/), Cambridge University Press, 2018. Section and theorem numbers below refer to the author's [2018 pre-publication manuscript](https://cs.uwaterloo.ca/~watrous/TQI/TQI.pdf). Each reading addresses a particular step.

**What can an observer see?** Sections 2.1.2–2.1.3 describe density operators and reductions. In the [experiment](../science/model.md), trace out all spins outside a subset S of size k. Compare the remaining state with the identity divided by the dimension of that subset. Perform this comparison separately for each input message. A tolerance of zero imposes exact local equilibrium.

**What changes during storage?** Section 2.2.3 gives the completely depolarizing channel Ω. Our channel mixes the identity channel with Ω, with weights r and 1 − r respectively. The fraction r equals one at the start and falls exponentially with time. Applying a tensor product of channels means each spin experiences independent noise even when the initial state is entangled.

**What can the owner recover?** Section 3.1.1, Theorem 3.4, gives the Holevo–Helstrom measurement bound and its attainment. Set the prior probability in equation (3.11) to one half and substitute the two **output** states. Here trace distance is half the trace norm of their difference. The success probability is halfway between that distance and one. The book solves the measurement problem for a fixed pair. We also optimize which pair goes into storage.

**How can information bound a joint measurement?** Sections 5.2.1–5.2.3 describe quantum entropy and relative entropy. Theorem 5.35 says a channel cannot increase relative entropy. In particular, replacing a classical record with the states it prepares cannot reveal more about another spin. For a bound on trace distance, apply the optimal binary measurement and then classical Pinsker's inequality from §5.1.2. The book uses base-two entropy. Multiply values in bits by the natural logarithm of two to obtain nats, the units used here.

## From the book to the cutoff

### Search for a plausible word

[Milestones M08–M17](MILESTONES.md) lead to the [encoding proof](../science/encoding.md). The first message uses a random row of an array. Its small groups of columns look uniform. The second message uses the same array with a fixed set of signs flipped. The reader knows both arrays and receives no record of the row choice.

A true row tends to match more of the observed spins than an unrelated row. Scanning a larger array also gives an accidental match more chances. The theorem's scale comes from balancing those effects. The array size grows as a power d of the spin count, up to logarithmic factors. For exact local equilibrium, d is half the group size k rounded down. Allowing a trace distance of n raised to the power −β lowers d to twice β whenever that is smaller. The [seven-spin calculation](../verification/README.md) shows how to count hits and false alarms exactly in a small instance.

### Bound the best possible quantum readout

[Milestones M18–M25](MILESTONES.md) address the hard direction. The upper bound must allow a state whose information has no preferred classical basis. The [conditioning proof](../science/conditioning.md) uses hypothetical measurements on a small random set of sites to describe the noisy output by a mixture of product states. The approximation controls the full trace distance, so its error remains small even for a collective readout.

Individual components can violate the local constraint. What remains controlled is how often **two independent components** point in similar directions. The [overlap proof](../science/overlap.md) uses two copies mathematically to square the small Pauli expectations allowed by the local tolerance. This explains why the precision of local equilibrium has a measurable effect on storage time.

### Read the profile in the right direction

[Milestones M26–M30](MILESTONES.md) track the part of the output that the two messages cannot use to separate themselves. The [profile proof](../science/profile.md) removes very large likelihoods and shows that the retained part approaches a common multiple of the maximally mixed state. This leaves exactly the asymptotic distinguishability attained by the word test.

The [cutoff theorem](../science/model.md#the-cutoff-theorem) measures the displacement x of the retained signal from the matching threshold. For n spins the signal is r√n and the threshold is √(2d ln n), both measured in units of the score's limiting standard deviation. More time means a smaller signal, hence a smaller x. At zero displacement, half the distinguishability remains. A fair guess already succeeds half the time, so the limiting success there is **three quarters**. This is an asymptotic statement about the best possible design. The three-spin parity calculation above concerns one fixed design.
