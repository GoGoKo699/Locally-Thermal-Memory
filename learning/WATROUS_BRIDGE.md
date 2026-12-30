# From quantum state discrimination to a hidden bit

[30 milestones](MILESTONES.md) · [Theorem and model](../science/model.md) · [Rare thermal events](../science/rare-events.md) · [Proof route](../science/README.md)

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

**How can information bound a joint measurement?** Section 5.2 describes quantum entropy and relative entropy. Theorem 5.35 says a channel cannot increase relative entropy. In particular, replacing a classical record with the states it prepares cannot reveal more about another spin. Theorem 5.38, quantum Pinsker's inequality, converts a small relative entropy into a small trace distance. The book measures entropy in bits. Multiply by the natural logarithm of two for the nats used in the hidden-bit argument.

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

## How often can a rare thermal event occur?

Return to §3.1 and keep just one outcome of a binary measurement. Write its effect as $`0\le E\le I`$. The [rare-event problem](../science/rare-events.md) sets $`q=1/4`$, $`\tau=\mathrm{diag}(1-q,q)`$ and $`G=\tau^{\otimes n}`$. The **size** of the test is its acceptance probability $`\mathrm{Tr}(GE)`$ at equilibrium. Its **power** is the acceptance probability on the stored state. Each site independently keeps its input with probability $`r`$ and returns to $`\tau`$ otherwise.

For example, ask whether the first $`t`$ spins are all empty. At equilibrium the size is $`(3/4)^t`$. For $`t=\lfloor b\log_{4/3}n\rfloor`$ with fixed $`b\gt0`$, rounding puts this between $`n^{-b}`$ and $`(4/3)n^{-b}`$. The proof covers every effect of size $`O(n^{-b})`$, including joint measurements in other bases.

### Why keep the conditional states mixed?

Assume that each pair of the input $`\rho`$ has state $`\tau\otimes\tau`$. Write $`S_2`$ for von Neumann entropy in bits and $`h_2`$ for binary entropy in bits. The correlation budget is

```math
n h_2(q)-S_2(\rho)\le \alpha n h_2(q),\qquad 0\le\alpha\le1.
```

Revisit [M22](MILESTONES.md). After conditioning on Pauli measurements of a short random prefix, keep the conditional one-site states before noise. A mixed state and a random choice of its pure eigenstates have the same density matrix. Their average entropies differ. For example, the thermal state carries $`h_2(q)`$ bits, while either eigenstate alone carries zero.

Use §5.2 to bound the entropy lost to the short measurement record and apply subadditivity to the remaining sites. Their average sum of conditional entropies must still reach $`(1-\alpha)n h_2(q)-o(n)`$. The pair constraint concentrates the mean excitation near $`q`$. Concavity then puts an upper bound of $`n h_2(q)+o(n)`$ on that sum for typical records. A branch with almost pure sites contributes very little, so these branches together can weigh at most $`\alpha+o(1)`$.

### How does test size enter the proof?

The thermal weights vary between energy levels. For Hermitian operators use the inner product

```math
\langle A,B\rangle_G=\mathrm{Tr}(G^{1/2}A G^{1/2}B).
```

Try replacing $`B=E`$ by $`I`$ with $`A=E`$. The increase is nonnegative because $`G^{1/2}E G^{1/2}`$ and $`I-E`$ are positive. Thus the squared norm of the test is at most its size, even if $`E`$ and $`G`$ fail to commute.

In [M26 and M29](MILESTONES.md), cap each branch likelihood at $`n^{1+b}/(\ln n)^7`$. The weighted second moment of the averaged capped part is $`o(n^b)`$, so Cauchy–Schwarz makes its contribution vanish.

To see why purity matters above the cap, take a conditional site with excitation $`p`$ and off-diagonal entry $`c`$. Its contribution to the leading log-likelihood variance, in units of $`r^2`$, is

```math
\frac{(p-q)^2+|c|^2}{q(1-q)}
=1+\frac{(1-2q)(p-q)-[p(1-p)-|c|^2]}{q(1-q)}.
```

The square brackets contain the determinant of the site state. Average over sites in a branch. When the mean excitation is close to $`q`$, the linear term nearly cancels, leaving a loss whenever the average determinant stays positive. The [tail estimate](../science/rare-events.md) shows that only branches with almost pure sites can put appreciable mass above the cap.

When $`\sqrt n\,r-\sqrt{2(1+b)\ln n}\to x`$, the resulting upper bound on limiting power is $`\alpha\Phi(x)`$. Here $`\Phi`$ is the standard normal cumulative distribution function. At $`x=0`$ with half the correlation budget, this gives **one quarter** for the rare event.

For the reset application, read §§3.3.2–3.3.3 on comparing channels with a reference and §4.3 on majorization. A register reset must work on a Gibbs input, which gives a test of the size computed above. Within each excitation sector, a permutation can move the most likely strings to the positions where the designated block is empty.

## Why keep a coarse match?

In the [orbit experiment](../science/orbit.md), one message is the first orthogonal image of the other under a uniform Z field. The field acts for time $`t`$ before storage. The retention $`r`$ is a separate parameter. Use Watrous §2.1.3 to check that local rotations preserve maximally mixed pair reductions. Then use §2.2 to commute a known rotation through depolarization and put the two images at equal angles on opposite sides of X.

Try the seven-spin data block in [the finite check](../verification/check_orbit.py). Its eight words list the seven nonempty parities of each possible three-bit input. Any two words differ at four sites. In the midpoint frame, matching a word with at most one disagreement means retaining the word itself and its seven neighbors. The eight sets are disjoint. A full X measurement erases the distinction between the two tilts because their X components agree.

Instead use §2.3 to project onto an entire set and keep the superpositions inside it. For word $`w`$, call this projection $`P_w`$. Give a positive vote when the Y signs weighted by $`w`$ sum to a positive number, with projector $`V_w`$. The positive answer has effect

```math
E_+=\sum_w P_w V_w P_w+\frac{1}{2}\left(I-\sum_w P_w\right).
```

The last term is a fair guess after no match. The other effect is $`I-E_+`$. Applying Z on the negative positions of a codeword multiplies all words by it and permutes the terms. The answer has the same law for every hidden word at a fixed tilt. At $`r=0.75`$ and $`t=0.36`$ the noisy word mixture gives **60.768%** success. Resolving every X sign before the vote gives **50%**. This example isolates the readout. The full construction adds a clock to enforce the first zero.

For the large register, reserve $`q^2`$ spins for that clock and use $`m=n-q^2`$ data spins. Set $`z_n=\sqrt{2\ln n}`$. When $`r\sqrt n-z_n\to x`$ and $`t z_n\to c\gt0`$, the true word passes with limiting probability $`\Phi(x)`$. The conditional transverse vote succeeds with probability tending to $`\Phi(c)`$. Weight the two outcomes of the match test, including a fair guess on failure, to obtain the [attainable limit](../science/orbit.md).

Why can no better binary measurement succeed more often? Use §3.1.1, Theorem 3.4, on the noisy pair. The low likelihood parts cancel up to vanishing error. For each paired component, the proof moves both high projections to one midpoint test at vanishing cost. The two component states can be prepared from different sign laws using the same pure states. Each sign string passes with the same probability. Thus the trace distance of the unnormalized projected states is bounded by the pass probability times the total variation distance of the sign laws. Work through the [orbit exercises](MILESTONES.md) to see where each factor appears.

## When labels disappear

Use Watrous [§7.1](https://cs.uwaterloo.ca/~watrous/TQI/TQI.7.pdf) to average the state over permutations of the free sites. On the three-spin example, a permutation never changes the parity. On [seven spins](../science/pins.md#start-with-seven) list the seven triples whose binary labels sum to zero. Why would learning which sites were shuffled change what counts as a good decision?

Return to [§3.1.1](https://cs.uwaterloo.ca/~watrous/TQI/TQI.3.pdf). Choose the larger likelihood at each string after averaging. In the three-pin column both kinds of triples give the same decision even though their probabilities differ. The loss from throwing away their labels is zero for this test. The [spin measurement](../science/spin.md) shows why counting excitations need not exhaust the information in a quantum register.

Now revisit [§5.2.3](https://cs.uwaterloo.ca/~watrous/TQI/TQI.5.pdf). Convexity lets a proof reveal which earlier spins survived a replacement step, then discard that record. Follow the [visibility argument](https://github.com/GoGoKo699/Partial-Shuffle-Entanglement/blob/1e9751488df3620c8e2b8848f9c769da5fae99cb/science/visibility.md) until you can explain why exposing the current spin's survival would weaken the bound. Apply the resulting distance estimate separately to each of the two messages. Use M17 and M29 to recover the [new midpoint](../science/pins.md#the-optimum-in-the-window).
