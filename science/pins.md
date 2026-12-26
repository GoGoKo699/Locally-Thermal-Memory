# Reading a bit after half the labels are lost

Label the positions by the nonzero binary vectors of length $`j`$, so $`n=2^j-1`$. A uniform seed $`a`$ gives a word of signs

```math
w_a(i)=(-1)^{a\cdot i}
```

with the dot product taken modulo two. Store message zero as this word of Z eigenstates and message one as its negative. Forget the seed. Two distinct labels are independent linear forms, so each message gives $`I/4`$ on every pair.

Apply independent depolarization of visibility $`r`$. Pin a uniform $`k=\lfloor n/2\rfloor`$ positions. Uniformly permute **all** remaining positions, allowing accidental matches. Neither the wiring nor any other record goes to the reader. The bit is fair. The reader may use any joint measurement.

## Start with seven

At $`r=3/4`$, each bit flips with probability $`1/8`$. For the two specified encodings, the exact optimal readouts are

| Wiring | Success | Percent |
| --- | --- | --- |
| Three hidden pins | 181643/262144 | 69.2913% |
| Uniform shuffle, no pins | 181643/262144 | 69.2913% |
| Labels intact | 107359/131072 | 81.9084% |

The equality in the first two rows conceals a change in the likelihoods. For output $`y`$, let $`d`$ be its Hamming distance to a routed zero-message word. Average $`7^{7-d}/8^7`$ over all seeds and wirings to get $`P_0(y)`$. Complementing $`y`$ gives $`P_1(y)`$. The states are diagonal. Choose the larger **averaged** likelihood at every output. Averaging successes after optimizing separately for each permutation would give the reader the wiring.

The table gives $`2^{20}(P_0-P_1)`$ **per string**. A line is a weight-three support whose three binary labels sum to zero. There are seven lines. The values at complementary strings have opposite signs.

| Weight or support | Three pins | No pins | Intact |
| --- | --- | --- | --- |
| 0 | 50571 | 50571 | 50571 |
| 1 | 4725 | 4725 | 4725 |
| 2 | −4725 | −4725 | −4725 |
| 3, line | −332289/35 | −31671/5 | −50571 |
| 3, other | −194049/35 | −31671/5 | 4725 |

For either shuffle, choose zero exactly at weights 0, 1, 4 and 5. This test depends only on the weight, which routing preserves. With intact labels the positive entries on the other triples let the reader do better. Among the 840 equally weighted pin-set and permutation choices, 315, 280, 210 and 35 have respectively 3, 4, 5 and 7 fixed sites. Forcing exactly three fixed sites changes the table even though it happens to preserve this score.

A [quantum example](spin.md) reaches 72.3840% under either shuffle. The table optimizes the measurement for a specified code.

## The optimum in the window

Now allow arbitrary quantum encodings, subject only to the same pair constraint for each message, and write $`P_n^*(r)`$ for the optimal success with half pinning. For every sequence of lengths, with $`z_n=\sqrt{2\ln n}`$,

```math
\frac{r\sqrt n}{2}-z_n\to x
\quad\Longrightarrow\quad
P_n^*(r)\to\frac{1+\Phi(x)}2 .
```

Here $`\Phi`$ is the standard normal CDF and $`x`$ is fixed. Thus the 75% crossing is at $`r=2(z_n+o(1))/\sqrt n`$. In units of polarization decay time the midpoint moves earlier by $`\ln 2+o(1)`$. At offsets tending to minus or plus infinity success tends to one half or one. These statements follow by squeezing between fixed offsets, since the reader can add depolarization to simulate a smaller visibility.

### Why a quantum encoder cannot move the transition

Put $`p=k/n`$. The [whole-register comparison in Partial Shuffle Entanglement](https://github.com/GoGoKo699/Partial-Shuffle-Entanglement/blob/1e9751488df3620c8e2b8848f9c769da5fae99cb/science/visibility.md) bounds the trace distance to the intact experiment at visibility $`s=pr`$ by

```math
\epsilon(r)=r\sqrt{\frac{3}{2(1-r)}}+
\frac{3r^2}{8(1-r)} .
```

For a fixed pin set, the mean of any Pauli on $`L`$ remaining unpinned sites has second moment $`1/L`$ by pair uniformity. The entropy chain retains the current noisy spin, so its cost is at most $`3r^2/L`$ nats even with earlier surviving spins present. Summing and applying Pinsker permits white replacement on the complement. A separate second-difference bound on the Pauli error probabilities removes the fixed pin count after the set is hidden. A one-site return probability of $`(k+1)/n`$ alone cannot justify an independent channel.

For **each** encoder pair and test the change in mean success is at most $`\epsilon(r)`$. Taking suprema preserves this bound in both directions. In the window $`r\to0`$ and $`s\sqrt n=z_n+x+o(1)`$. Apply the [intact theorem](model.md#the-cutoff-theorem) for exactly uniform pairs. Its [upper bound](profile.md) controls arbitrary entangled inputs by finding the common mass of the two noisy states. Its [construction](encoding.md) works at every length. This proves the optimum. The same transfer applies to [orthogonal pure encodings whose whole span is locally uniform](pure.md), since each candidate still satisfies the pair condition.

### One explicit decoder for the complemented rows

The general construction allows a chosen sign translation. Here the bitwise complement itself works at $`n=2^j-1`$. Measure every qubit in Z, obtaining signs $`Y`$. Declare zero if

```math
\max_b\frac{w_b\cdot Y}{\sqrt n}
\ge u_n=z_n+\frac{\ln\ln n}{z_n}
```

and one otherwise. Analyze the intact comparison at visibility $`s`$. Under zero the true score has mean $`s\sqrt n`$ and variance $`1-s^2`$. Independent bounded summands and $`u_n-z_n\to0`$ give hit probability at least $`\Phi(x)+o(1)`$.

Under one, conditional on seed $`a`$, the same-row mean is $`-s\sqrt n`$. Every other mean is $`s/\sqrt n`$ because summing a nontrivial binary character over all nonzero labels gives $`-1`$. By Hoeffding the false alarm probability is at most

```math
(n+1)\exp\big[-(u_n-s/\sqrt n)^2/2\big]
=O(1/\ln n).
```

The trace bound transfers this very test back to the routed experiment. No independence of the routed observations has been assumed. The upper bound forces equality in the limit.

A uniform seed uses $`j`$ random bits. Pad the measured signs with a zero at the missing label. The Walsh–Hadamard transform computes all row scores in $`O(n\log n)`$ additions and subtractions on $`O(\log n)`$-bit integers and $`O(n)`$ words of storage. The threshold can be rounded up after multiplication by $`\sqrt n`$. The [finite experiment](../verification/README.md) illustrates the slow decay of the extra threshold margin.

[Scientific map](README.md) · [Seven-spin quantum encoding](spin.md)
