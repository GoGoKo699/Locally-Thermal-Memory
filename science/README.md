# How correlations keep a bit readable

A word drawn from a short list can look random on every small group of sites. Its identity is still visible in a noisy global match. The central question is whether a genuinely quantum input can avoid the cost of searching such a list.

[The theorem](model.md) gives the same limiting transition for arbitrary quantum inputs as for the classical search. The proof has two directions.

## How to keep the bit

[Encoding](encoding.md) builds a short list of balanced words. A sign translation supplies the second message. If the true word scores above the largest plausible accidental match, the reader can identify the first message. The normal fluctuations of that score set the transition profile.

[Pure inputs](pure.md) shows how to choose well-separated lists. Replacing a random row by a coherent sum then preserves all required marginals, including for superpositions of the two messages.

## Why no readout does better

1. [Conditioning](conditioning.md) uses a small random sample of the input to describe the entire noisy output by a mixture of products. The sample exists only in the proof. The estimate keeps the physical polarization of each product component.
2. [Overlap](overlap.md) draws two components independently from the same message. The k-spin constraint makes strong alignment rare. Two copies enter this calculation because a local expectation and its square have different dependence on the allowed error.
3. [The transition profile](profile.md) cuts off the largest eigenvalues of each likelihood. The retained part approaches a common multiple of the uniform state. Its trace is the portion no measurement can use to distinguish the two messages.

## Two messages on one orbit

[Reading the first orthogonal image](orbit.md) pairs each noisy product with its rotation. A common projection isolates the part that survives the cutoff. Independent signs bound how much information that part contains about the tilt. A coarse search and a transverse vote attain the bound with one binary measurement.

## Thermal tests with a smaller false alarm probability

[Detecting rare thermal events](rare-events.md) uses a quarter-filled bath and an initial correlation budget. The thermal likelihood bound accounts for the input entropy and an acceptance probability that vanishes at equilibrium. The companion reset construction attains this bound.

## Hidden labels

[The pinned memory](pins.md) begins with the exact likelihoods of seven-spin parity words and ends with a fast decoder for the Gaussian transition. [Total spin and magnetic number](spin.md) retain more information than a classical weight at seven spins. The asymptotic upper bound covers both kinds of input.

## What the result tells us

[Interpretation](interpretation.md) works through seven spins, compares the loss time with repetition and explains why common noise can preserve a bit indefinitely. It also derives the corresponding distance from infinite-temperature equilibrium.

For the supporting evidence see the [finite checks](../verification/README.md) and [related work](../references/RELATED_WORK.md). To build the background, start with the [three-spin example](../learning/WATROUS_BRIDGE.md) and the [30 milestones](../learning/MILESTONES.md).

[Repository overview](../README.md)
