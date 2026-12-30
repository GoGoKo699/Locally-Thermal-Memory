# Reading the first orthogonal image

A writer wants to store a bit with every pair of spins maximally mixed. This time the two messages must lie on a single orbit. How much distinguishability survives a short pulse followed by strong depolarization?

## The sharp limit

For a known pulse time $`t`$, choose a pure $`n`$-spin state $`|\psi\rangle`$ with every pair $`I/4`$. Require $`t`$ to be the first positive zero of $`\langle\psi|e^{-isH}|\psi\rangle`$ as a function of $`s`$, where $`H=\sum_i Z_i`$. Send this state or its image at time $`t`$ with equal priors. All spins then undergo independent [depolarization](model.md) of polarization retention $`r`$. Here $`t`$ denotes **field time**. The storage time in the earlier convention is $`-\ln r`$.

The receiver gets one register, no side information, and one arbitrary collective binary measurement. Write $`P_n`$ for optimal success, including optimization of the initial state. For every sequence with $`z_n=\sqrt{2\ln n}`$, $`r\sqrt n-z_n\to x`$ real and $`t z_n\to c`$ finite and positive,

```math
\boxed{P_n\ \longrightarrow \tfrac12+\Phi(x)\big(\Phi(c)-\tfrac12\big).}
```

Here $`\Phi`$ is the standard normal CDF. The [unrestricted profile](profile.md) says that only mass $`\Phi(x)`$ can carry the distinction. The orbit constraint limits the advantage **within** that mass. Separate upper bounds on mass and angle would only give their minimum.

[Locally Thermal Orthogonality](https://github.com/GoGoKo699/Locally-Thermal-Orthogonality/blob/f90fb4cee66a1db0440c5fd486f4d4d37273522b/science/clock.md) supplies the exact first zero and the all-length array. This page proves the sharp upper bound and the readout that attains it. We first establish a projection estimate used in both directions.

## Moving a coarse threshold

Consider $`N`$ independent spins with common polarization length $`r`$ and unit directions $`U_i`$. Write $`R(v)=(I+v\cdot\sigma)/2`$ and $`\rho=\bigotimes_i R(rU_i)`$. Choose unit axes $`A_i`$ with $`U_i\cdot A_i=a_i\ge\cos t`$. Take $`N=n`$ or $`N=n-O(\ln n)`$. Compare two projections at the same normalized threshold $`h=z_n+o(1)`$,

```math
\begin{aligned}
Q&=\mathbf 1\!\left\{\sum_i U_i\cdot\sigma_i>h\sqrt N\right\},\\
P&=\mathbf 1\!\left\{\sum_i A_i\cdot\sigma_i>h\sqrt N\right\}.
\end{aligned}
```

Subtract the two sandwiches one factor at a time and apply Hilbert–Schmidt Cauchy–Schwarz with $`\sqrt\rho`$. For any two projections this gives

```math
\|Q\rho Q-P\rho P\|_1
\le 2\sqrt{\mathrm{Tr}\,\rho(Q-P)^2}.
```

Here $`Q`$ commutes with $`\rho`$. The expression under the square root is exactly the probability of different decisions if one reads the individual $`U_i`$ signs first and the $`A_i`$ signs second. Indeed the first measurement leaves the diagonal state unchanged on average and the probability of two passes is $`\mathrm{Tr}(P Q\rho Q)`$. Expand the square to obtain the disagreement probability.

The first signs have mean $`r`$. The second are obtained by independent flips with probabilities $`(1-a_i)/2`$. The change in the normalized sum has mean of magnitude at most $`r\sqrt N(1-\cos t)=o(1)`$ and variance at most $`2(1-\cos t)=o(1)`$. The first score minus $`z_n`$ tends to a normal with mean $`x`$ and variance one. A vanishing change crosses the threshold with probability tending to zero, by first excluding a fixed narrow interval about it and then shrinking that interval. All estimates are uniform in the directions.

Thus either projection passes with probability $`\Phi(x)+o(1)`$, and the two unnormalized projected states differ by $`o(1)`$ in trace norm. This conclusion does **not** allow a physical readout to resolve the individual signs and keep the resulting state. The sequential experiment only evaluates a trace.

## Why the two penalties multiply

The upper bound works even for mixed inputs with the same pair constraint and without a return zero. Undo half the pulse at the output. By rotation covariance of depolarization, the two noisy states are rotations by Bloch angles $`-t,+t`$ of the noisy initial state.

**First remove the common part.** Apply [conditioning](conditioning.md) once to the initial state. At this noise level the prefix size parameter $`\lfloor n^{3/4}\rfloor`$ gives a uniform trace error $`o(1)`$. Rotate the **same** mixture of unit-vector fields in the two directions, obtaining paired products $`\rho_-,\rho_+`$. For each product retain the high projection $`Q_\pm`$ where the likelihood $`2^n\rho_\pm`$ exceeds $`B=n/(\ln n)^6`$.

By the [overlap bound](overlap.md) and [common-part proof](profile.md) with exact pairs, the averaged low part approaches $`\Phi(-x)I/2^n`$ in trace norm. This remains true after either rotation. In that proof the two draws used to compute a second moment are independent. Here the paired products used to compare the messages have the same underlying field. Since the cut is spectral, there are no cross terms. The low parts cancel up to vanishing error.

The log likelihood from the [profile calculation](profile.md) puts the high projection at normalized sign threshold

```math
h=\frac{\ln B-(n/2)\ln(1-r^2)}
{\sqrt n\,\mathrm{arctanh}(r)}
=z_n+o(1).
```

Indeed with $`u=r\sqrt n`$ the leading quotient is $`(z_n^2+u^2)/(2u)`$, differing from $`z_n`$ by $`(u-z_n)^2/(2u)`$. The log correction costs $`O(\ln\ln n/u)`$.

**Move both cuts to the same axes.** At each site choose orthogonal unit vectors along the sum and difference of the two directions. Thus

```math
U_i^\pm=a_i A_i\pm b_i B_i,\quad
0\le b_i\le\sin t,\quad a_i=\sqrt{1-b_i^2}.
```

The difference has length twice the original transverse length times $`\sin t`$. If it vanishes, choose any perpendicular $`B_i`$. The projection estimate replaces both high parts by $`P\rho_\pm P`$ at cost $`o(1)`$ for this field. The same $`P`$ works for its two images. Different fields may have different projections.

**Bound what remains after passing.** For independent signs $`s_i`$ use the pure local states with Bloch vectors

```math
r a_i A_i+s_i\sqrt{1-r^2a_i^2}\,B_i .
```

Set $`\mathbb E_\pm s_i=\pm\eta_i`$ with $`\eta_i=r b_i/\sqrt{1-r^2a_i^2}`$. Averaging their products gives $`\rho_\pm`$ exactly. This is a [reverse test](../references/RELATED_WORK.md). All sign strings induce the **same** independent midpoint signs of means $`ra_i`$, hence the same pass mass $`p=\Phi(x)+o(1)`$. Write $`\mu_\pm`$ for the two string laws. Each projected pure term is positive with trace p, so the triangle inequality gives

```math
\tfrac12\|P(\rho_+-\rho_-)P\|_1
\le p\,\mathrm{TV}(\mu_+,\mu_-).
```

All biases are bounded by $`\eta=r\sin t/\sqrt{1-r^2}`$, eventually below one. Starting with independent signs of bias $`\pm\eta`$, flipping each independently with probability $`(1-\eta_i/\eta)/2`$ produces the desired laws. Total variation contracts. For the homogeneous signs the likelihood ratio is monotone in their sum, so majority with fair ties is optimal. Since $`\sqrt n\,\eta\to c`$, the central limit theorem gives success $`\Phi(c)+o(1)`$ and total variation $`2\Phi(c)-1+o(1)`$.

Average the trace bound over fields and restore the vanishing errors. The output trace distance is at most $`\Phi(x)(2\Phi(c)-1)+o(1)`$, uniformly. The [binary decision rule](model.md) converts this to the claimed upper bound. Neither the field nor the signs used to prepare a product are available to the reader.

## One binary test, with no word supplied or revealed

Use the [clock and X array](https://github.com/GoGoKo699/Locally-Thermal-Orthogonality/blob/f90fb4cee66a1db0440c5fd486f4d4d37273522b/science/clock.md). On $`q^2=O(\ln n)`$ clock spins two quadratic cosets give return amplitudes $`z`$ and $`(1+z^2)/2`$, where $`z=\cos(qs)`$. Choosing the least power of two $`q\ge\pi/(2t)`$ and balancing these at $`s=t`$ gives the first zero exactly. The data return stays nonzero through that time. All pairs are maximally mixed. Discard the clock at readout.

On $`m=n-q^2`$ spins the input is the coherent sum of X words $`w`$ from binary linear forms on distinct nonzero columns. Take all columns starting with one in the smallest binary space of size strictly greater than m, then fill the remaining sites. The resulting list $`C`$ has at most $`2m`$ words and is a group under coordinatewise multiplication. The companion proof gives distance greater than $`m/4`$. Thus the noisy coherences cost at most $`(|C|-1)r^{m/4}=o(1)`$ in trace norm. After the midpoint rotation it suffices to analyze a uniform hidden word with local Bloch vectors

```math
r w_i(\cos t,\ \pm\sin t,\ 0).
```

Here minus denotes the original message. Define the observables and threshold

```math
X_v=\frac{1}{\sqrt m}\sum_i v_i X_i,\qquad
Y_v=\frac{1}{\sqrt m}\sum_i v_i Y_i,\qquad
h'=z_n+\frac{\ln\ln n}{z_n}.
```

All X scores commute. Let $`P_v`$ project onto the joint X strings where v is the **only** candidate with $`X_v>h'`$. The two effects are

```math
E_\pm=\frac12\left(I\pm
\sum_{v\in C} P_v\,\mathrm{sgn}(Y_v)\,P_v\right).
```

Take $`\mathrm{sgn}(0)=0`$. Orthogonality of the match spaces makes the sum a Hermitian contraction, so these effects are positive and sum to identity. Missing or ambiguous matches and ties give fair guesses. The sole output is a bit. Applying Z on the negative positions of any codeword permutes the summands and translates the word. Hence the answer law at a fixed tilt is identical for all rows of the mixture.

One implementation computes a unique match label coherently from the X basis, uncomputes all score scratch space and uses the label internally to control the Y vote. A reversible scan of at most $`2m`$ words uses $`O(m^2)`$ additions and comparisons on $`O(\log m)`$-bit counters, including reversal up to constant factors. This is readout work only. No auxiliary record traverses the noise. Measuring all X signs first would give identical classical laws under both tilts and erase the signal.

### Competitors do not spoil the match

Fix the true row w in the analysis. For $`\alpha_v=w\cdot v/m`$, the [array bounds](https://github.com/GoGoKo699/Locally-Thermal-Orthogonality/blob/f90fb4cee66a1db0440c5fd486f4d4d37273522b/science/clock.md) give $`\alpha_v\le1/2`$ for rivals and $`\sum_v\alpha_v^2\le2`$. Under either tilt the X-score mean for v is $`\alpha_v r\sqrt m\cos t`$, with $`r\sqrt m\cos t=z_n+x+o(1)`$.

At most $`2(\ln n)^4`$ rivals have $`\alpha_v>1/(\ln n)^2`$. Each has upper tail at most $`\exp[-(z_n/2-O(1))^2/2]=n^{-1/4+o(1)}`$ by Hoeffding. The rest have mean bounded above by $`O(z_n^{-3})`$, including any strongly negative rivals. Their total hit probability is at most

```math
2m\exp\!\left[-\tfrac12(h'-O(z_n^{-3}))^2\right]
=O(1/\ln n).
```

Thus any false trigger has probability $`o(1)`$. All wrong summands together contribute at most that probability in absolute expectation. Since $`P_w`$ is a subprojection of the single threshold $`P=\mathbf 1\{X_w>h'\}`$, their squared difference is a projection of probability $`o(1)`$. The sandwich estimate allows us to use P in the remaining vote.

### Why the transverse vote survives

Apply the projection estimate again, this time replacing P in the calculation by the threshold on the true product eigenaxes $`w_i(\cos t,\pm\sin t,0)`$. This replacement costs $`o(1)`$ even when tested against the transverse sign, which has norm one. It depends on the true hypothesis and is used only for the proof.

The product is diagonal in these axes. After the replacement we may evaluate the pass and vote by independent site pairs $`(L_i,T_i)`$ of signs. The eigenaxis sign $`L_i`$ has mean r and the signed Y outcome has conditional mean $`\mathbb E[T_i\mid L_i]=\pm L_i\sin t`$. Thus

```math
\begin{aligned}
\mathbb E T_i &= \pm r\sin t,\\
\mathrm{Cov}(L_i,T_i)&=\pm(1-r^2)\sin t\to0.
\end{aligned}
```

Both variances tend to one. By the bounded triangular-array central limit theorem applied to each linear combination, the pair

```math
\left(m^{-1/2}\sum_i L_i-z_n,\quad
m^{-1/2}\sum_i T_i\right)
```

converges to independent unit-variance normals of means $`x`$ and $`\pm c`$. Indeed $`r\sqrt m-z_n\to x`$ and $`r\sqrt m\sin t\to c`$. The moving pass boundary tends to zero and both limiting boundaries have zero probability. Passing and voting correctly therefore have joint probability tending to $`\Phi(x)\Phi(c)`$. Guessing on the complement of the pass event adds $`(1-\Phi(x))/2`$. This proves attainment.

The result concerns one classical bit. No preservation of arbitrary superpositions or optimality at finite length is asserted.

[Seven-spin check](../verification/README.md#coarse-matching) · [Proof map](README.md) · [Learning route](../learning/WATROUS_BRIDGE.md#why-keep-a-coarse-match)
