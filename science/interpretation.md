# What survives, and for how long?

A probe of any k spins at any time during storage sees exactly the infinite-temperature state if the input obeys the exact constraint. The product channel commutes with discarding the other spins and preserves that state. Under the approximate constraint the local error can only decrease. The disappearing quantity in the [theorem](model.md) is the record available to a reader of the entire register.

## Seven spins on the bench

Label sites by the seven nonzero three-bit vectors. With a uniform three-bit seed, write its binary inner product with each label. Use the bitwise complement of this random word for the other message. Any two distinct labels are linearly independent, so both messages give the uniform state on each pair.

For the first message the word is either all zeros or has weight four. The complementary words have weight seven or three. Two different words from the first message disagree in four positions, so balls of radius one around them are disjoint. The reader declares the first message if any of its words lies within one mismatch of the observation.

At $`r=0.75`$ the crossover probability per site is $`1/8`$. Summing the 128 output probabilities gives success **0.81908417** to eight decimal places. For these two states at this noise level this equals the optimum obtained by choosing the larger likelihood at each output. This is a finite illustration of the method. The [verification script](../verification/README.md) also tests the construction at other retentions. The theorem optimizes over all encodings only in the large-n limit.

## The price of looking thermal

Without marginal restrictions, encode by the two opposite fully polarized strings. Majority readout succeeds with probability tending to $`\Phi(c)`$ at $`\sqrt n\,r\to c`$ for fixed nonnegative c, by the central limit theorem. The 75% point is at $`(\ln n)/2+O(1)`$. Even arbitrary encodings lose their signal if $`nr^2\to0`$. Indeed expanding in Pauli strings and bounding each input coefficient by one gives

```math
D(\omega,\tau_n)\le
\frac12\sqrt{(1+3r^2)^n-1}.
```

This follows by trace Cauchy–Schwarz and the factor $`r^j`$ for a string of weight j. There are $`3^j\binom nj`$ such strings.

Requiring local equilibrium moves the 75% time earlier by $`(\ln\ln n)/2+O(1)`$ at fixed positive d. The shift grows while the window shrinks. In the time range between the two transitions, an ordinary repetition bit can be almost perfectly readable even though every admissible locally thermal bit is almost lost.

The [cutoff formula](model.md) also resolves changes on a constant time scale.

- Pairs and triples have the same leading profile. Requiring exact four-spin equilibrium instead of pair equilibrium moves the midpoint earlier by $`(\ln2)/2`$.
- For pairs, tolerance $`n^{-1/4}`$ moves the midpoint later by $`(\ln2)/2`$ relative to exact uniformity. At tolerance $`n^{-1/2}`$ the full exact penalty has returned.
- The exponent h comes from the highest even overlap moment controlled by k spins. Local expectation errors enter that moment squared, explaining the competing exponent $`2\beta`$.

## Detecting a departure from equilibrium

The same limit $`\Phi(x)`$ holds for the largest possible distance between one allowed noisy output and $`\tau_n`$. The upper bound is immediate because the uniform input can represent the other message. For attainment use the first array against the uniform input. The readout under the latter is uniform, so the [union bound](encoding.md) applies directly without a translation.

## Two essential assumptions

**Checking one spin is weaker.** Mix a sign word and its negative equally. For the other message do the same with a word orthogonal to the first, possible for even n. Every single spin is uniform. The absolute correlation with the first word has a signal of size $`nr`$ for the first message and fluctuations of order $`\sqrt n`$ for the second. Threshold at $`nr/2`$. Conditional on each word the variance is at most n, so the error vanishes whenever $`\sqrt n\,r\to\infty`$. Pair uniformity rules out this construction.

**The same one-spin channel can hide common noise.** Apply one Pauli to all sites, choosing I with probability $`(1+3r)/4`$ and each other Pauli with probability $`(1-r)/4`$. Every site experiences the specified single-spin map. Take P to be a product of Z on an even number of sites greater than k, with identities elsewhere. The states $`2^{-n}(I\pm P)`$ have all required marginals, have orthogonal supports and are invariant under this common Pauli. Their bit survives even at zero retention. The product assumption is indispensable.

## Classical memory inside a quantum system

The [pure-state version](pure.md) shows that one may even insist on two orthogonal pure inputs with locally uniform superpositions. Only the classical label is read back. For $`r\le1/3`$ the [measurement and preparation representation](conditioning.md) breaks entanglement with an external reference. The noisy memory cannot transmit an arbitrary unknown qubit faithfully in this regime.

[Scientific map](README.md) · [Related work](../references/RELATED_WORK.md)
