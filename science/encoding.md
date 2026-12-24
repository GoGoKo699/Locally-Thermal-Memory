# Hiding a bit in a short list of words

A long parity check can hide a bit perfectly from any small group. It is fragile because one sign error reverses the answer. Instead, give each message many possible words. Small groups see a balanced sample, while the full register still identifies a word by its unusually high correlation with the readout.

We use $`h,d,z_n`$ from [the theorem](model.md). All choices of arrays and sign translations below are made before the bit is supplied.

## Exact equilibrium

A sign array has **strength k** if sampling a row uniformly gives independent fair signs in every set of k columns. A diagonal mixture of the corresponding computational words therefore has exactly uniform quantum marginals.

Here is the classical [Alon–Babai–Itai construction](../references/RELATED_WORK.md), with the dimensions made explicit. Choose the smallest power $`q=2^a`$ exceeding $`n`$. Select distinct nonzero elements $`\alpha_i`$ of the field of order q. Form columns

```math
v_i=(\alpha_i,\alpha_i^3,\ldots,\alpha_i^{2h-1})
```

and expand each coordinate in a fixed binary basis. For odd k append a single binary 1 to each column. Take a uniform binary seed of the resulting length. Use sign +1 when the binary inner product of the seed and its column is zero, and sign −1 otherwise.

To check independence, suppose a nonempty set of $`j\le 2h`$ columns sums to zero. All odd power sums through degree $`2h-1`$ vanish. Repeated squaring in characteristic two gives all power sums of degrees 1 to j. But the j by j matrix of these powers is a Vandermonde matrix multiplied by an invertible diagonal matrix. It cannot annihilate the all-ones vector. The appended bit excludes any dependence of odd size, including $`2h+1`$. Thus every k-column map from seeds onto binary strings has full rank. There are at most $`2q^h=O_k(n^h)`$ rows, counting repetitions.

## Approximate equilibrium

When $`2\beta\ge h`$, use the same exact construction. For $`2\beta\lt h`$, take N independent uniform sign words. For each k-subset and each local pattern, the frequency deviates from its mean by more than $`2^{-k}\delta_n`$ with probability at most

```math
2\exp(-2N\,4^{-k}\delta_n^2)
```

by Hoeffding's inequality. There are at most $`2^k n^k`$ tests. With $`N=\lceil C_k n^{2\beta}\ln n\rceil`$ for a sufficiently large constant, they all pass with probability tending to one. Fix a passing array. Summing the pattern errors gives total variation at most $`\delta_n/2`$, hence the required trace-distance bound for the diagonal marginal. In both cases

```math
N=O_k(n^d\ln n).
```

## Two messages and one threshold

For message zero choose a uniform row of the array A. For message one do the same and multiply the row coordinatewise by a fixed sign vector g. A sign flip permutes local patterns and leaves the local error bound unchanged. Send the signs as Z eigenstates. Forget the row choice.

Measure each output in Z. For input word w, the readout Y has independent coordinates with $`\Pr(Y_i=w_i)=(1+r)/2`$. Declare zero exactly when

```math
\max_{v\in A}\frac{v\cdot Y}{\sqrt n}
\ \ge\ u_n,\qquad
u_n=z_n+\frac{3\ln\ln n}{z_n}.
```

This specifies the asymptotic test for sufficiently large n. Under zero the score of the true word has mean $`\sqrt n\,r`$ and variance $`1-r^2`$. The bounded independent summands obey the central limit theorem. Since $`u_n-z_n\to0`$, this word alone gives a hit probability tending to $`\Phi(x)`$ in the window.

Under one, average temporarily over a uniformly random g. Even conditional on the sampled row, the resulting Y is uniform. Hoeffding and the union bound give a mean false-alarm probability at most

```math
N e^{-u_n^2/2}=O_k((\ln n)^{-2}).
```

Fix a translation with at most this error. The zero-message law is independent of g. The success lower limit is therefore $`(1+\Phi(x))/2`$. The [upper bound](profile.md) shows that accidental extra hits cannot improve the limiting optimum.

## Choosing one translation for the whole window

A stronger implementation avoids selecting g at a particular noise level. With probability tending to one a random g obeys

```math
|v\cdot(gw)|\le C\sqrt{n\ln n}
\quad (v,w\in A).
```

Indeed the failure probability is at most $`2N^2 n^{-C^2/2}`$, which vanishes for a sufficiently large fixed C. Choose any passing g. For any message-one row w, every candidate score then has absolute mean at most $`Cr\sqrt{\ln n}`$. In the window this is $`O(\ln n/\sqrt n)`$. Multiplying by $`u_n`$ still gives a vanishing quantity. The one-sided Hoeffding bound with the shifted mean thus changes the preceding false-alarm estimate by a factor tending to one. This construction also makes the two word sets disjoint for large n.

## Costs and access

The only physical memory during storage consists of the n spins. Preparation uses a random row, ordinary basis preparation and sign flips. Each run needs n single-spin readouts. An explicit stored array and a linear scan cost $`O(nN)`$ classical signs and $`O(nN)`$ additions or comparisons on integers of $`O(\log n)`$ bits. The score comparison can use an integer cutoff rounded upward. A uniform row uses $`O(\log N)`$ expected unbiased random bits by rejection sampling.

The approximate array can be checked before use by enumerating all k-subsets and counting patterns in $`O_k(n^k N)`$ operations. The translation test costs $`O(nN^2)`$. Independent retries have bounded expected count for large n. These are polynomial costs at fixed k, with no assertion of optimal decoding time. No external system carries the selected word to the reader.

[Next, the quantum upper bound](conditioning.md) · [Seven-spin example](interpretation.md)
