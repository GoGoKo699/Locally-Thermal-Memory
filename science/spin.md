# Seven spins beyond a classical weight test

At visibility $`3/4`$, a [fully shuffled simplex code](pins.md#start-with-seven) reaches 69.2913%. With no pins this is the best possible for states diagonal in the common computational basis. A quantum encoding reaches **72.3840%** even when every label is lost. The same quantum code is unaffected by retaining any number of labels.

## The classical bound with no pins

Write $`W`$ for the input Hamming weight. Pair uniformity gives $`\mathbb E W=7/2`$ and $`\mathbb E W^2=14`$. Conversely, choose any law with these moments and sample uniformly at the chosen weight. Exchangeability gives fair marginals and probability $`\mathbb E[W(W-1)]/42=1/4`$ of two ones. Thus this is exactly the feasible weight polytope. Complete shuffling removes every other classical distinction, since it commutes with the noise.

A vertex has at most three support points. Four positive masses admit a nonzero perturbation preserving normalization and both moments in either direction. On distinct weights $`i,j,k`$ the mass at $`i`$ follows by taking the expectation of $`(W-j)(W-k)`$,

```math
q_i=\frac{28-7(j+k)+2jk}{2(i-j)(i-k)}.
```

Include zero masses, discard negative ones and deduplicate. This gives 14 vertices. Given input weight $`w`$, output weight is the sum of independent binomials with parameters $`(w,7/8)`$ and $`(7-w,1/8)`$. Total variation is convex, so some pair of vertices is optimal. The [exact enumeration](../verification/check_pins.py) compares all 91 pairs. The mixtures on weights 0 and 4 with masses 1/8 and 7/8 and their reflections attain the maximum $`181643/262144`$ in success. With three pins the output need not be uniform within a weight class, so this upper bound does not follow.

## An invariant quantum code

Let $`J_a=\tfrac12\sum_i\sigma_a^{(i)}`$. Label a joint eigenspace of $`4J^2`$ and $`2J_z`$ by $`(j,z)`$, with eigenvalues $`j(j+2)`$ and $`z`$. Each state in the following mixture is the **normalized projector** onto the entire indicated space, including every multiplicity.

| Doubled spin $`j`$ | Doubled magnetic number $`z`$ | Probability for zero |
| --- | --- | --- |
| 1 | −1 | 40/72 |
| 3 | −3 | 13/72 |
| 7 | 3 | 8/72 |
| 7 | 5 | 11/72 |

For one, reverse every $`z`$. Permutations preserve each projector. For each message the three moments are

```math
\mathbb E z=0,\qquad \mathbb E z^2=7,\qquad
\mathbb E j(j+2)=21 .
```

Axial symmetry and the first moment kill all one-site means. The second gives zero pair ZZ correlation. The third and axial symmetry give zero XX and YY correlations. Permutation symmetry makes the two-site correlation matrix symmetric, so axial symmetry also kills the off-diagonal entries. This proves every pair is $`I/4`$.

Measure the same two commuting spin observables after noise. Choose the more likely message given the outcome. The signed probabilities for message zero minus message one, multiplied by 5242880, are as follows. Negative $`z`$ reverses the sign by the global bit flip.

| $`j`$ | $`z=1`$ | $`z=3`$ | $`z=5`$ | $`z=7`$ |
| --- | --- | --- | --- | --- |
| 1 | −692208 | | | |
| 3 | −141876 | −655140 | | |
| 5 | 69156 | 169470 | −33750 | |
| 7 | 46953 | 213735 | 285675 | 39165 |

Adding a quarter of the absolute differences over both signs to one half gives $`948751/1310720`$. This is an achievable score. We leave the unrestricted finite optimum open.

## Reproducing the fractions

On the strings of weight $`w=(7-z)/2`$, write $`A`$ for the matrix joining strings that differ by moving one excitation. Expanding the spin square gives $`4J^2=(z^2+14)I+4A`$. Hence the projector has adjacency eigenvalue $`\theta=[j(j+2)-z^2-14]/4`$. Its entries after trace normalization depend only on half the Hamming distance $`d`$. The diagonal entry is $`f_0=1/\binom7w`$. Counting adjacent strings one step nearer, equally far and one step farther gives

```math
\begin{aligned}
(w-d)(7-w-d) f_{d+1}
&=(\theta-d(7-2d)) f_d\\
&\quad-d^2 f_{d-1}.
\end{aligned}
```

Start with $`f_{-1}=0`$ and stop at radius $`\min(w,7-w)`$. For $`u=(7-j)/2`$ the multiplicity is $`\binom7u-\binom7{u-1}`$ with the second term zero at $`u=0`$. This follows by subtracting consecutive weight-space dimensions, since each spin contributes once at each allowed magnetic number.

The channel multiplies each off-diagonal one-spin matrix unit by $`6/8`$. Each equal bit in a row-column pair flips with probability $`1/8`$. The script sums these alternatives and traces against the outcome projector, restoring the multiplicity. Uniform shuffling cannot erase this spin information.

[Back to the asymptotic result](pins.md) · [Verification](../verification/README.md)
