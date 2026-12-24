# A memory with locally uniform inputs

Take a register in which any two spins, wherever chosen, give all four classical outcomes with equal probability in every pair of measurement bases. A third spin may still carry their parity. How robust can the **whole** record be if the same constraint holds on every group of a prescribed size?

## The experiment

Choose a fair bit $`b`$. Prepare any density matrix $`\rho_b`$ on $`n`$ qubits. Write $`\tau_j=I/2^j`$ and use trace distance $`D(A,B)=\|A-B\|_1/2`$. For each message separately require

```math
D((\rho_b)_S,\tau_k)\le \delta_n
\quad (|S|=k).
```

Here $`S`$ ranges over **all** subsets of that size, including disconnected sets. Smaller subsets inherit the bound by partial trace. The comparator is infinite-temperature equilibrium. The constraint applies to the density matrix after averaging the encoder's private randomness. The reader has no copy of that randomness.

During storage there are no controls, extra registers, error flags or interventions. Each spin undergoes the same independent channel

```math
\mathcal D_r(A)=rA+(1-r)\mathrm{Tr}(A)I/2,
\qquad r=e^{-t}.
```

Time is measured in single-spin polarization decay times. The reader receives only $`\omega_b=\mathcal D_r^{\otimes n}(\rho_b)`$ and may perform any joint measurement. Let $`D_n^*(r)`$ be the supremum of the output trace distance over admissible pairs. By binary state discrimination, the optimal success probability is

```math
P_n^*(r)=\frac{1+D_n^*(r)}{2}.
```

Indeed the positive spectral subspace of the difference attains the maximum over binary effects. The [source guide](../references/RELATED_WORK.md) identifies the standard ingredients. All logarithms here are natural.

## The cutoff theorem

Fix an integer $`k\ge 2`$ independent of $`n`$ and put $`h=\lfloor k/2\rfloor`$. Define the exponent $`d`$ by the accuracy of the local constraint.

| Allowed trace distance | Exponent |
| --- | --- |
| Exactly zero | $`d=h`$ |
| $`\delta_n=n^{-\beta}`$ for fixed $`\beta\gt0`$ | $`d=\min(h,2\beta)`$ |

Set $`z_n=\sqrt{2d\ln n}`$. For each fixed real $`x`$ and every sequence satisfying $`\sqrt n\,r-z_n\to x`$,

```math
D_n^*(r)\longrightarrow\Phi(x),
\qquad
P_n^*(r)\longrightarrow\frac{1+\Phi(x)}2.
```

Here $`\Phi`$ is the cumulative distribution function of a standard normal variable. The upper bound is uniform over input states, including entangled ones. A random choice of a classical word, one computational-basis measurement per spin and a classical threshold test attain the limit.

For an offset tending to positive infinity the optimal success tends to one. For an offset tending to negative infinity it tends to one half. To see this, sandwich the sequence against any fixed offset and then send that offset to the relevant infinity. Success is monotone in $`r`$ because extra depolarization simulates any smaller retention.

## Reading the time scale

The midpoint of the drop from one to one half occurs asymptotically at

```math
t_*=\frac12\ln\frac{n}{2d\ln n}.
```

At $`t=t_*+y/z_n`$ the offset converges to $`-y`$, so the transition has width of order $`1/\sqrt{\ln n}`$ in time. In particular $`P_n^*(e^{-t_*})\to3/4`$. This is a limit, with no finite-size equality implied.

For the lower bound, follow [the word decoder](encoding.md). The upper bound proceeds through [conditioning](conditioning.md), [a two-copy moment](overlap.md) and [the Gaussian profile](profile.md). The [physical interpretation](interpretation.md) compares unconstrained storage and identifies failure cases.
