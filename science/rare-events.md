# Detecting rare events in a thermal memory

An observer receives one noisy register. A positive answer must be rare on a genuine thermal product. How often can a bath with hidden correlations trigger that answer?

The [binary readout theorem](model.md) permits any false-positive probability. A reset of a growing register imposes a smaller allowance. A thermal register of ten targets is empty with probability $`(3/4)^{10}`$, and every extra target multiplies that probability by $`3/4`$. This changes the leading constant in the transition.

## A bound for all tests

Let $`q=1/4`$, $`\tau=\mathrm{diag}(1-q,q)`$ and $`\Gamma=\tau^{\otimes n}`$. Require every pair of input spins to have state $`\tau\otimes\tau`$. Write entropy in bits and bound the initial total correlation by

```math
n h_2(q)-S(\rho)\le\alpha n h_2(q),
\qquad 0\le\alpha\le1 .
```

The noisy output is $`\omega=\mathcal N_r^{\otimes n}(\rho)`$ with $`\mathcal N_r(A)=rA+(1-r)\tau\,\mathrm{Tr}(A)`$. The test is any effect $`0\le F\le I`$ on that output. For fixed $`b\gt0`$ and $`C\gt0`$, suppose

```math
\mathrm{Tr}(\Gamma F)\le C n^{-b},
\qquad
\sqrt n\,r-z_n\to x,\quad
z_n=\sqrt{2(1+b)\ln n}.
```

Then, uniformly over all allowed inputs and effects,

```math
\mathrm{Tr}(\omega F)\le\alpha\Phi(x)+o(1).
```

Here $`x`$ is fixed and $`\Phi`$ is the standard normal CDF. The proof allows entanglement and energy coherence. The [reset construction](https://github.com/GoGoKo699/Locally-Thermal-Correlation-Cooling/blob/main/science/noisy-reset.md) attains this profile for a test with thermal probability $`(3/4)^{\lfloor b\log_{4/3} n\rfloor}`$. That companion account gives the sector capacities, the classical words and the all-input channel guarantee.

Two constraints determine the answer. Pair thermality limits the chance of strong agreement between two independent descriptions of the stored state. The entropy budget limits how much weight those descriptions can place on nearly pure factors. Keeping the conditional states mixed until the end is essential.

## 1. Conditional products that keep their entropy

Use the [random prefix argument](conditioning.md) with the following changes. Let $`m=\lfloor n^{3/4}\rfloor`$. Choose $`s`$ uniformly from zero through $`m-1`$ and sample a uniform set $`J`$ of $`s`$ spins. Measure each in a uniformly random Pauli basis. Given the set, axes and outcomes, let $`\rho_i`$ be each remaining conditional one-site input and put $`\rho_i=\tau`$ on $`J`$. All this randomness is internal to the proof. Write $`\Delta_i=\rho_i-\tau`$ and

```math
W=\bigotimes_i(\tau+r\Delta_i).
```

The two estimates below use trace distance $`D`$,

```math
\begin{aligned}
D(\omega,\mathbb E W)
&\le O\!\left(\sqrt{mr^2}+\sqrt{n^2r^3/m}\right)=o(1),\\
\mathbb E\sum_i S(\rho_i)&\ge S(\rho)-m .
\end{aligned}
```

For the first, a random Pauli measurement with axis $`P`$ and sign $`a`$ has reconstruction matrix $`H=(I+3aP)/2`$. Its mean is the measured input by the Pauli expansion. For $`r\le1/8`$ reveal the outcome and axis with probability $`8r`$ and prepare $`\tau+(H-\tau)/8`$ on a reveal, otherwise prepare $`\tau`$. The revealed state is positive since $`\|H-\tau\|\le7/4`$ and $`\tau\ge I/4`$. This exactly implements the channel, including on one subsystem by linearity.

The relative entropy of any output spin from $`\tau`$ is $`O(r^2)`$. More generally, for any ensemble of inputs the entropy of the mean output minus the mean output entropy is at most $`C_0 r^2`$ times the mean squared Hilbert–Schmidt distance of the inputs from their mean. Taylor expansion proves both bounds, since the output segment stays in a compact full-rank set and the linear terms cancel.

Thus replacing the prefix by independent thermal spins costs $`O(mr^2)`$ in relative entropy by the chain rule, conditioning each spin on the classical records that prepare the others. For the remaining sites condition on the prefix. The relative entropy to the product of their marginals is a sum of mutual informations with earlier noisy sites. Reveal the thinned records of all other remaining sites to bound each term from above by data processing. The entropy estimate bounds it by $`C_0 r^2`$ times the mean squared change in that site's conditional input.

For each site the expected squared norm of its conditional input after $`j`$ other measurements is nondecreasing in $`j`$ and at most one. By the martingale identity its increment is the mean squared change. The number of extra measurements is dominated by $`H'\sim\mathrm{Bin}(n,8r)`$. For a fixed extra count $`d`$, summing the increments over all $`s`$ gives at most $`d`$ by telescoping, extending the sequence constantly at its end. Here one first fixes $`s`$ and conditions on the site being outside the prefix, then bounds this event's probability by one. Averaging gives at most $`8nr/m`$ per site. Sum over sites and apply Pinsker and convexity of trace distance as in the [original lemma](conditioning.md).

For the second estimate, fix the set and axes. Dephasing the measured spins cannot lower entropy. The resulting entropy is the outcome entropy, at most $`s`$ bits, plus the mean conditional entropy of the remaining register. Subadditivity gives the claim. Refining every mixed conditional state into pure components would destroy this estimate even on the product input.

## 2. How often can two products agree?

Let $`u`$ collect the three real Pauli coordinates of every $`\Delta_i`$. Its second moment matrix satisfies $`\mathbb E uu^\top\le C_1 I`$. Indeed, for fixed $`J`$, imagine measuring the remaining spins too. Each centered reconstruction $`H_i-\tau`$ has bounded coordinates of mean zero. Different sites have zero cross moments by pair thermality. Pad with zeros on $`J`$. Conditioning this vector on the prefix gives $`u`$, so scalar Jensen in every direction proves the matrix bound.

Write $`p_i=\langle1|\rho_i|1\rangle`$ and take an independent copy with primed variables. Put

```math
\begin{aligned}
K&=\sum_i(p_i-q),\\
Q&=\sum_i\mathrm{Tr}
  (\Delta_i\tau^{-1/2}\Delta_i'\tau^{-1/2}).
\end{aligned}
```

Then $`\mathbb E K^2=O(n)`$ and $`\mathbb E Q^2=O(n)`$. The first is a linear form with squared coefficient norm $`O(n)`$. For the second, condition on the first copy. Each local coefficient on the second copy is bounded, so the same argument applies. Sharing a prefix outcome between copies would break the independence used here.

## 3. Cut off the relative likelihood

Use the positive operator $`L=\Gamma^{-1/2} W\Gamma^{-1/2}`$ and a spectral cap

```math
B=\frac{n^{1+b}}{(\ln n)^7},
\qquad A=\min(L,BI).
```

Thus $`0\le A\le L`$ and $`A\le BI`$. Use the following real inner product on Hermitian operators,

```math
[X,Y]=\mathrm{Tr}(\Gamma^{1/2}X\Gamma^{1/2}Y).
```

This is the Hilbert–Schmidt product after conjugating both arguments by $`\Gamma^{1/4}`$. It is nonnegative on any two positive operators. In particular, if either positive argument increases in positive order, the pairing cannot decrease. The thermal factors on both sides matter for coherent inputs.

Take independent copies as above. Factoring the trace over spins and using $`\mathrm{Tr}(\Delta_i)=0`$ gives

```math
\begin{aligned}
[A,A']&\le [L,L']\\
&=\prod_i\left(1+r^2\mathrm{Tr}
(\Delta_i\tau^{-1/2}\Delta_i'\tau^{-1/2})\right)\\
&\le e^{r^2 Q}.
\end{aligned}
```

This is bounded on $`|Q|\le n/(\ln n)^2`$. The exceptional probability is $`O((\ln n)^4/n)`$ by step 2. On exceptional draws use $`[A,A']\le B[I,L']=B`$. With $`\bar A=\mathbb E A`$, independence now yields

```math
[\bar A,\bar A]\le O(1)+O(n^b/(\ln n)^3)=o(n^b).
```

Since $`[F,F]\le[I,F]\le C n^{-b}`$, Cauchy–Schwarz gives $`[F,\bar A]=o(1)`$. The remaining response satisfies

```math
\mathrm{Tr}(F\omega)
\le o(1)+\mathbb E\,\mathrm{Tr}
\left(\Gamma L\,\mathbf 1_{\{L\gt B\}}\right).
```

Indeed $`L-A`$ is positive and bounded by the displayed upper spectral tail of $`L`$. The estimate applies even if the test was chosen after optimizing the input.

## 4. The upper tail of a single product

Fix the prefix record. Factor $`L`$ into $`I+rD_i`$ with $`D_i=\tau^{-1/2}\Delta_i\tau^{-1/2}`$. For each distinct eigenvalue $`d`$ of $`D_i`$, let $`P_{id}`$ be its spectral projector. Independently draw $`d_i=d`$ with probability

```math
(1+rd)\,\mathrm{Tr}(\tau P_{id}).
```

These probabilities sum to one as $`\mathrm{Tr}(\tau D_i)=0`$. Expanding the trace in the product eigenbasis identifies the upper tail in step 3 with $`\Pr(\ell\gt\ln B)`$, where $`\ell=\sum_i\ln(1+rd_i)`$. This is a scalar description of a trace valid even when $`W`$ and $`\Gamma`$ do not commute.

Put $`V=\sum_i\mathrm{Tr}(\tau D_i^2)`$. Taylor expansion under these weights, using uniformly bounded eigenvalues, gives

```math
\mathbb E\ell=\tfrac12 r^2 V+O(nr^3),
\qquad
\mathrm{Var}(\ell)=r^2 V+O(nr^3).
```

For example, the first two coefficients of $`(1+y)\ln(1+y)`$ are $`1`$ and $`1/2`$ at orders one and two. The linear terms vanish. Here $`nr^3=o(1)`$.

For the crucial identity write $`c_i`$ for the off-diagonal entry of $`\rho_i`$ and $`v=q(1-q)`$,

```math
\begin{aligned}
V&=\sum_i\frac{(p_i-q)^2+|c_i|^2}{v}\\
 &=n+\frac{(1-2q)K-\sum_i\det\rho_i}{v}.
\end{aligned}
```

In fact $`\Delta_i^2`$ is a scalar matrix and $`\det\rho_i=p_i(1-p_i)-|c_i|^2`$. This explicitly accounts for coherences. Replacing $`V`$ by $`n`$ for every mean-matched product would even give the wrong variance on $`\Gamma`$, where $`V=0`$.

By step 2, $`|K|\le n^{2/3}`$ except with probability $`O(n^{-1/3})`$. Work on this typical set.

* If $`\sum_i\det\rho_i\ge n/(\ln n)^{1/4}`$, the mean falls below $`\ln B`$ by at least a constant times $`(\ln n)^{3/4}`$ for large $`n`$. Indeed $`nr^2/2=z_n^2/2+O(\sqrt{\ln n})`$, whereas $`\ln B=z_n^2/2-7\ln\ln n`$. The variance is $`O(\ln n)`$, so Chebyshev gives a vanishing tail.
* Otherwise $`V/n\to1`$ and $`V\le n+O(n^{2/3})`$. The standard deviation is asymptotic to $`z_n`$. The standardized threshold is at least $`-x-o(1)`$, using the upper bound on $`V`$ in the mean. Each centered summand is $`O(r)`$, so Berry–Esseen gives a uniform normal approximation with error $`O(nr^3/z_n^3)`$. The tail is at most $`\Phi(x)+o(1)`$.

## 5. How much weight can approach purity?

Let $`w`$ be the probability of the second typical case. The smaller eigenvalue of a qubit state is at most twice its determinant. In that case concavity of binary entropy bounds the average one-site entropy by $`h_2(2/(\ln n)^{1/4})=o(1)`$ for large $`n`$. On every typical draw dephasing and concavity give

```math
\frac1n\sum_i S(\rho_i)
\le h_2(q+K/n)=h_2(q)+o(1).
```

The exceptional draws contribute $`o(1)`$ to the average per site. By step 1 and the input constraint,

```math
(1-\alpha)h_2(q)-m/n
\le (1-w)h_2(q)+o(1).
```

Hence $`w\le\alpha+o(1)`$. Averaging the two tails proves the claimed $`\alpha\Phi(x)`$ bound. The prefactor comes from the initial entropy, while the shift from $`\sqrt{2\ln n}`$ to $`\sqrt{2(1+b)\ln n}`$ comes from the smaller thermal probability allowed for the test.

[Check the noncommuting products](../verification/check_likelihood.py) · [Return to the proof map](README.md)
