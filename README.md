# Locally Thermal Memory

**How long can a bit survive when every pair of spins already looks completely random?**

A seven-spin example shows how a bit can hide. Pick three fair bits and write their seven nonempty parities onto seven spins. To store the other message, flip all seven spins. Any two spins still give four equally likely outcomes, yet the two sets of words are disjoint. With independent noise that retains 75% of each polarization, a reader who counts mismatches guesses the bit correctly about **81.9%** of the time.

What happens as the register grows? For $`n`$ qubits subject to independent depolarization, with polarization retention $`e^{-t}`$, the best readout falls through **75% success** near

```math
t_*=\frac12\ln\frac{n}{2\ln n}.
```

This is the large-system midpoint when every pair is maximally mixed for each message. The transition narrows as the register grows. Unconstrained repetition keeps its signal for an additional time of roughly $`(\ln\ln n)/2`$.

## What if one pulse must write the bit?

Choose a pure state with every pair maximally mixed. Encode the other message by its **first orthogonal image** in a uniform Z field. Let t be the pulse duration and r the independent polarization retention during subsequent storage. Write zₙ = √(2 ln n).

When r√n − zₙ → x and t zₙ → c > 0, the [optimal success](science/orbit.md) tends to **½ + Φ(x) [Φ(c) − ½]**. At x = 0 and c = 1, this gives 67.07% instead of the 75% available with unrestricted messages.

[Locally Thermal Orthogonality](https://github.com/GoGoKo699/Locally-Thermal-Orthogonality/blob/f90fb4cee66a1db0440c5fd486f4d4d37273522b/science/clock.md) sets the first zero exactly with a quadratic clock on O(ln n) spins. The remaining spins carry a hidden parity word. A single binary measurement makes a coarse match and takes a transverse vote. Reading every X sign first would destroy the vote. The converse bounds how much of the surviving signal can distinguish two nearby orientations.

## What if half the labels are lost?

Secretly pin half the positions, rounded down, then uniformly shuffle the rest. In the seven-spin example, three hidden pins give exactly the same **69.2913%** as a full shuffle. A [quantum code based on total spin](science/spin.md) reaches **72.3840%** in both cases.

For growing registers the [75% threshold](science/pins.md) becomes $`r\sqrt n/2\simeq\sqrt{2\ln n}`$, with $`r=e^{-t}`$. The whole Gaussian profile survives this change of scale, even allowing entangled encodings. [Partial Shuffle Entanglement](https://github.com/GoGoKo699/Partial-Shuffle-Entanglement/blob/1e9751488df3620c8e2b8848f9c769da5fae99cb/science/visibility.md) proves the uniform approximation that makes the intact-label result applicable. At lengths one less than a power of two, the original complemented parity construction attains the limit.

## What if a false alarm must be rare?

Consider a bath with excitation probability one quarter and a test with thermal acceptance probability of order $`1/n`$. Suppose every pair is a thermal product and the initial total correlation is at most half the entropy of the thermal product. When $`\sqrt n\,r-2\sqrt{\ln n}\to x`$, the [rare-event bound](science/rare-events.md) limits acceptance on the stored bath to $`\Phi(x)/2+o(1)`$, even for entangled inputs.

[Locally Thermal Correlation Cooling](https://github.com/GoGoKo699/Locally-Thermal-Correlation-Cooling) shows why this test arises. A register of $`\lfloor\log_{4/3} n\rfloor`$ thermal targets is empty with probability of order $`1/n`$. Its [sector construction](https://github.com/GoGoKo699/Locally-Thermal-Correlation-Cooling/blob/main/science/noisy-reset.md) attains the bound with classical bath states and one energy-conserving unitary.

## The full binary transition for freely chosen messages

Require the same local equilibrium on every group of $`k\ge2`$ spins, with $`k`$ fixed. Let $`h=\lfloor k/2\rfloor`$.

| Local requirement | Exponent $`d`$ |
| --- | --- |
| Exactly maximally mixed | $`h`$ |
| Trace distance at most $`n^{-\beta}`$, fixed $`\beta\gt0`$ | $`\min(h,2\beta)`$ |

If $`\sqrt n\,e^{-t}-\sqrt{2d\ln n}\to x`$, the optimal equal-prior success tends to $`(1+\Phi(x))/2`$, where $`\Phi`$ is the standard normal cumulative distribution function. For pairs, the full leading penalty already applies once the local error is at most $`1/\sqrt n`$.

**Classical words and single-spin measurements attain this limit.** The upper bound allows arbitrary entangled inputs and collective readout. Nothing intervenes during storage, and the reader has no side information. The same limit holds for [orthogonal pure inputs](science/pure.md), even when every superposition must look locally thermal. The guarantee concerns one classical bit.

## Read the argument

- [The experiment and theorem](science/model.md) specify the optimization and time window.
- [Encoding and readout](science/encoding.md) give the word construction and its cost.
- [The converse](science/README.md) explains how a little local information controls a measurement on the whole register.
- [Examples and limitations](science/interpretation.md) show why independent noise and the two-spin condition matter.

Start from [Watrous and the memory problem](learning/WATROUS_BRIDGE.md) or the [30 milestones](learning/MILESTONES.md). See [related work](references/RELATED_WORK.md) for comparisons and [llms.txt](llms.txt) for a question-by-question guide.

## Reproduce the finite checks

```sh
python3 -m pip install -r verification/requirements.txt
python3 verification/verify.py
python3 verification/check_pins.py
python3 verification/check_window.py
python3 verification/check_likelihood.py
python3 verification/check_orbit.py
```

The [verification notes](verification/README.md) describe the seven-spin example, a five-spin entangled input and two checks of the proof. The asymptotic result follows from the analytical argument.

## Purpose and contact

This repository serves as a record of the work and a guide for the author’s self-directed learning. For discussion or potential collaboration, please contact Ruge Lin at [gogoko699@gmail.com](mailto:gogoko699@gmail.com).
