# The same cutoff for pure encodings

Does the writer need to discard a secret row choice to reach the [optimal profile](model.md)? No. For sufficiently large n the two messages can be encoded into orthogonal pure states. In fact **every normalized superposition of the two states** meets the same marginal constraint. The performance claim concerns reading the classical labels of the two basis states.

The bridge between arrays and pure states uses the [irredundant orthogonal array principle](../references/RELATED_WORK.md). We need this principle together with a bound on the number of rows and a single translation that works throughout the transition.

## From words to amplitudes

Take the two lists of words in [the encoding](encoding.md), with the fixed translation obeying the absolute cross-correlation bound. Require that distinct words of their union differ in more than k coordinates, with the two lists disjoint. Combine repetitions within each list, giving probability $`p_b(w)`$ to each distinct word. Prepare

```math
|\psi_b\rangle=\sum_w\sqrt{p_b(w)}\,|w\rangle .
```

Here $`|w\rangle`$ is the corresponding computational basis state. Disjointness gives orthogonality. When reducing to any k sites, every off-diagonal term between distinct words vanishes because at least one disagreement lies outside the retained sites. The reduction of any superposition is therefore a convex combination of the two original diagonal reductions. Convexity of trace distance gives the claim.

Depolarization followed by Z measurements has diagonal input effects for each output string. Thus all word probabilities at readout are unchanged. The converse already covers pure states.

## Separation of the words

Between lists, the absolute inner-product bound gives a distance of at least $`(n-C\sqrt{n\ln n})/2`$, eventually greater than k. Translation preserves distances inside a list.

For the sampled approximate array, a pair of rows has distance at most k with probability

```math
2^{-n}\sum_{j=0}^k\binom nj .
```

The number of pairs is polynomial, so separation holds together with the required marginal accuracy with probability tending to one.

For the exact construction, first consider the columns indexed by **all** nonzero field elements. Each binary difference of two rows is a Boolean polynomial in the a coordinates of the field element, of degree at most $`D=2h-1`$. Field multiplication is bilinear, taking coordinates is linear and the extra bit for odd k contributes a constant. Reduce powers of binary variables to obtain a multilinear polynomial.

A nonzero multilinear polynomial of degree at most D over the binary field is nonzero on at least a fraction $`2^{-D}`$ of all inputs. To see this, choose a highest-degree monomial. For every assignment of the other variables its coefficient remains one, so at least one assignment on that monomial's variables makes the polynomial nonzero. Excluding the zero field element still leaves a fraction at least $`c=2^{-D-1}`$ for large n.

Now select n of the nonzero elements uniformly without replacement. For any fixed nonzero difference, the chance of observing at most k disagreements is at most

```math
\binom nk(1-c)^{n-k}.
```

Indeed remove k positions that could contain all disagreements and require the remaining sample to avoid the support. Sampling without replacement can only decrease this avoidance probability. A union bound over polynomially many row pairs proves existence of a selection separating all distinct words. Identically zero differences give repetitions, which were combined above. Every such selection keeps the exact strength established by column independence.

These choices can be tested by pairwise distance checks before use. One may prepare the pure states by successive conditional rotations on the prefixes of their finite lists, with at most n times the list size many controlled rotations. At each prefix the squared amplitudes of the two branches are their conditional probabilities. This counts ideal controlled operations, without a fault-tolerant compilation claim. The simpler [diagonal implementation](encoding.md) needs no coherent state preparation.

[Physical meaning and limits](interpretation.md) · [Proof map](README.md)
