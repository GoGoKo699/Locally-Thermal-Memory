# How long can a hidden bit survive?

[Worked example and Watrous guide](WATROUS_BRIDGE.md) · [Scientific account](../science/README.md) · [Rare thermal events](../science/rare-events.md) · [Finite checks](../verification/README.md)

The first **11 milestones** build the language needed to compare a local test with a measurement on the whole memory. The next **19** follow the two sides of the result. The encoding gives a benchmark using single-spin measurements and a classical search. The longer part of the argument explains why arbitrary quantum states cannot beat it in the limit.

Section numbers refer to John Watrous, [*The Theory of Quantum Information*, 2018 manuscript](https://cs.uwaterloo.ca/~watrous/TQI/TQI.pdf). Each entry names the earlier ideas it uses and links to the corresponding argument.

For [tests with a small thermal probability](WATROUS_BRIDGE.md#how-often-can-a-rare-thermal-event-occur), revisit M06, M22, M26 and M29. The extra exercises use a quarter-filled thermal state and an entropy budget in bits.

For the [hidden-label example](WATROUS_BRIDGE.md#when-labels-disappear), use M07, M15, M17, M29 and M30. Compare weight, total spin and the full list of row scores.

For the [first orthogonal image](WATROUS_BRIDGE.md#why-keep-a-coarse-match), revisit M02, M04, M06 and M12, then follow the orbit exercises at M16, M26, M28 and M30. The reader has one register and reports only a bit.

## Background and preliminaries

### M01 · What does a completely unpolarized spin tell us?

Start with an arbitrary spin measurement. A maximally mixed qubit gives a fair result along every axis. This is the local meaning of infinite temperature in the [memory model](../science/model.md). See Watrous §2.1.2.

### M02 · How can a state carry information that no pair sees?

Use M01 and the partial trace to check the [three-spin example](WATROUS_BRIDGE.md#three-spins-and-one-hidden-bit). Each pair is uniformly distributed for either message, yet the product of all three signs gives the message exactly. See Watrous §2.1.3.

### M03 · Which local tests must each message pass?

Extend M02 to every subset of a fixed size, including sites far apart. A uniform average over messages can conceal a large bias in each separate encoding. The [input constraint](../science/model.md) therefore applies to each message. See Watrous §§2.1.3 and 3.1.1.

### M04 · What survives one interval of storage?

Mix an initial spin state with the maximally mixed state of M01. The Bloch vector shrinks by a factor called **r**. For a spin prepared and read on the same axis, the expected product of its input and output signs is r. See Watrous §2.2.3 and the [noise model](../science/model.md).

### M05 · Why does independence matter?

Combine M02 and M04. Independent errors multiply the attenuation factors for a product of spin signs. A common random disturbance can preserve an even product perfectly while depolarizing each site. This distinguishes the [assumptions on storage](../science/interpretation.md) from a specification of single-spin decay alone.

### M06 · How is readout quality measured?

Use M03–M05 to identify the two possible noisy output states. With equal priors, their trace distance is twice optimal guessing success minus one. This lets the [optimization](../science/model.md) include every joint measurement without constructing it. See Watrous §3.1.1, Theorem 3.4.

**Thermal test.** Keep one outcome of the measurement. For the event that ten designated spins are empty, compute its probability under independent thermal spins with excitation probability one quarter. Which quantity replaces equal-prior guessing success in the [rare-event problem](../science/rare-events.md)?

### M07 · What does trace distance become for a classical record?

Specialize M06 to states diagonal in the same basis. Reading that basis retains the full total variation distance. The [encoding](../science/encoding.md) exploits this fact to turn a spin experiment into a test on noisy signs. See Watrous §§2.3.1 and 3.1.1.

In the [seven-spin likelihood table](../science/pins.md#start-with-seven), show why the two shuffles give identical decisions. Use the [spin code](../science/spin.md) to test what would be lost by measuring only weight.

### M08 · How much evidence does a known string supply?

Using M04 and M07, multiply each observed sign by its predicted sign and sum. For n spins the mean is n times r and the standard deviation is at most the square root of n. This gives the scale of the [normalized score](../science/encoding.md) before the row is hidden.

### M09 · Can a measurement change what we predict elsewhere?

In M02, observing the first two signs lets us predict the third for a known message. Conditioning can change a prediction about the rest even though averaging over the extra outcomes restores the previous prediction. The [conditioning argument](../science/conditioning.md) uses both facts. See Watrous §§2.1.3 and 2.3.

### M10 · How can small errors in prediction control a joint state?

Combine M06 and M09. Relative entropy to a product of marginals adds up the information each site shares with earlier sites. Bounding that sum controls the error of the whole product approximation in trace distance. See Watrous §§5.1.2 and 5.2 and the [entropy argument](../science/conditioning.md).

### M11 · What would settle the memory problem?

Bring M03, M06, M08 and M10 together. A legal encoding and one successful test give a lower bound. The upper bound must cover all legal encodings, including entangled ones, with the same noise and no external record. Locate both statements in the [scientific account](../science/README.md).

## Narrative and innovation

### M12 · How can many strings jointly look uniform?

Start from the pair in M02 and replace the four parity words by rows of a sign array. Every pattern must appear equally often in any selection of k columns. Check that the [seven-spin example](../verification/README.md) has this property for pairs. Its hidden row supplies the randomness required by M03.

### M13 · Why does the number of exact rows grow in steps?

Use M12 to relate uniform projections to independent binary columns. In the [exact construction](../science/encoding.md), odd powers generate the even power conditions by squaring. An additional parity coordinate handles the next odd group size. This explains why successive even and odd sizes share the exponent h, half of k rounded down.

### M14 · How much does a small local error save?

Relax the exact requirement from M13 to the tolerance in M03 and sample random rows. Sampling error falls like the inverse square root of the row count for each pattern. A logarithmic overhead controls all fixed-size subsets at once. Comparing this size with the [exact array](../science/encoding.md) gives the effective exponent d, the smaller of h and twice the decay exponent of the tolerance.

### M15 · How does one array store two different messages?

With M12–M14, flip a fixed set of columns for the second message. Each local pattern distribution is simply relabeled. Learn why a random choice in the [existence proof](../science/encoding.md) yields a fixed design, while the row alone is sampled anew and then forgotten.

### M16 · How high must a convincing match score be?

Apply M08 to every candidate row of the first array. Averaging over translations makes the second message's output uniform. A tail bound for each candidate and a union bound control false detections even when the scores are dependent. See the [threshold test](../science/encoding.md).

**Orbit.** Use Watrous §2.3 to write the projector onto all X strings within one mismatch of a given seven-spin word from M12. How many strings does it retain? Compare the [two transverse votes](../verification/README.md#coarse-matching) with and without measuring the individual X signs.

### M17 · Where does the Gaussian lower bound come from?

Under the first message, the actual row is among those scanned in M16. Its normalized fluctuations approach a standard normal law. Track how a constant displacement of its mean from the threshold changes the hit probability, then use M06 to convert this into a [success guarantee](../science/encoding.md).

### M18 · Why might a quantum encoder still help?

M17 uses only one basis. An arbitrary encoder in M11 may create correlations that have no description by a single classical row. Identify why the [upper bound](../science/conditioning.md) needs an approximation good for the entire noisy output, including measurements in other bases.

### M19 · How can one simulate a very noisy spin exactly?

Apply M04 to a measurement in a uniformly chosen Pauli basis. The average projected Bloch vector is one third of its original value. Prepare the measured eigenstate with probability three times r and a maximally mixed spin otherwise. This reproduces the channel when r is at most one third. This [simulation](../science/conditioning.md) bounds information available to earlier sites.

### M20 · Why sacrifice a random group of spins in the proof?

Combine M10 and M19. Each discarded noisy spin costs little relative entropy even when the others are available. Measuring the corresponding input sites gives a record useful for predicting the remaining spins. Distinguish these [mathematical operations](../science/conditioning.md) from an intervention during storage.

### M21 · Why does revealing extra outcomes soon help little on average?

Use M09 and M20. The expected squared length of a predicted Bloch vector increases by the mean squared change after more outcomes. It never exceeds one. Averaging over prefix sizes turns this bounded increase into a [bound on predictive gain](../science/conditioning.md).

### M22 · How does the argument retain the correct polarization?

Use M19–M21 in the entropy sum from M10. Balance the prefix cost against the remaining correlations. Resolve each shortened posterior vector as a mixture of unit vectors before attenuation. The [resulting product mixture](../science/conditioning.md) has the physical polarization r in each component.

**Thermal test.** Stop before drawing pure states. Compare the entropy of a thermal qubit with the average entropy of its two pure eigenstates. Use Watrous §5.2 to explain [which entropy survives conditioning](WATROUS_BRIDGE.md#why-keep-the-conditional-states-mixed) and Theorem 5.38 to control the approximation error.

### M23 · Which feature of that mixture records the local constraint?

Draw two independent components of M22 and sum the inner products of their directions. Large alignment means unusually similar candidate patterns. Relate the two draws to two independent copies of the same encoding, as in the [overlap argument](../science/overlap.md). The decoder still receives one register.

### M24 · Why does the local tolerance enter twice?

Combine M03 and M23. On sites outside both prefixes, a two-copy spin observable converts products of expectations into one expectation. Averaging independent records restores squared Pauli coefficients. Their [moment bound](../science/overlap.md) makes the squared tolerance compete with the exact constraint.

### M25 · How often can two components align strongly?

Use M24 to bound the probability of a large absolute overlap. Terms contributing an identity to the moment must repeat each participating site. Count them to recover h from M13, then compare with the tolerance term to recover d from M14. See the [overlap tail](../science/overlap.md).

### M26 · Why discard large likelihoods before taking a second moment?

Combine M23 and M25. Even a rare pair of identical rows can dominate a squared likelihood. A spectral cutoff limits its contribution while retaining a positive part of each approximating mixture. Follow how the [truncated likelihood](../science/profile.md) separates the retained mass from the part that may still reveal the bit.

**Thermal test.** For a test of size $`O(n^{-b})`$, check that a squared norm of $`o(n^b)`$ suffices for the averaged capped likelihood. Derive this using the [thermal inner product](WATROUS_BRIDGE.md#how-does-test-size-enter-the-proof), then identify where the pair constraint saves a factor of order n up to logarithms.

**Orbit.** Rotate the same product mixture of M22 to the two sides of the midpoint. In the [orbit proof](../science/orbit.md), use the disagreement probability of two threshold decisions to estimate the trace error of moving each high projection to the midpoint.

### M27 · How much probability survives the cutoff?

Return to the normal fluctuations in M17, now in the eigenbasis of one product component. The log likelihood is an affine function of the sign sum. Under the component's own law, the [retained mass](../science/profile.md) tends to the complementary normal probability.

### M28 · How can two incompatible eigenbases be compared?

For two components in M26, trace the product of their spectral projections. The local traces give weights for pairs of signs. These are a device for evaluating a trace, with no simultaneous measurement assumption. Use M25 to see why the two sums have independent Gaussian limits for the [typical pairs](../science/profile.md).

**Orbit.** For the upper bound, check that each pure sign state has the same midpoint pass probability. For the lower bound, return to the true word’s own axis in the calculation and pair its signs with the later Y signs. Why does the covariance of the normalized scores vanish? See the [two uses of the projection estimate](../science/orbit.md).

### M29 · Why does the surviving mass limit every decoder?

Combine M26–M28. The retained mixture concentrates around the same multiple of the maximally mixed state for either message. Only the residual mass can contribute appreciably to trace distance. Transfer this [upper bound](../science/profile.md) back through M22 to answer the quantum question in M18.

**Thermal test.** Use M22 to bound the total weight of almost pure branches by the allowed fraction $`\alpha`$ of the thermal entropy, up to vanishing error. In the [rare-event proof](../science/rare-events.md), find the Gaussian tail that multiplies this fraction. Evaluate the bound at $`x=0`$ for $`\alpha=1/2`$ and compare the two experiments in M06.

### M30 · When does local equilibrium cost a readable bit?

Match M17 and M29 using M06. At the center of the transition half the distinguishability remains, so the limiting guessing probability is three quarters. Explain how M14 changes the storage time when the initial marginals may deviate from equilibrium, and why M05 rules out a conclusion for arbitrary correlated noise. See the [physical interpretation](../science/interpretation.md).

**Hidden positions.** Apply M06 twice to the [uniform distance comparison](../science/pins.md#why-a-quantum-encoder-cannot-move-the-transition). Explain why the error remains small after optimization. Rework M15 and M17 for the exact bitwise complement and compute the shift in time.

**Orbit.** Combine M06, M16, M26 and M28. At the center of the transition, the word passes with limiting probability one half. If the conditional vote succeeds with probability three quarters, show that the [overall success](../science/orbit.md) is five eighths. Explain why orthogonality before storage alone cannot guarantee the original three quarters.
