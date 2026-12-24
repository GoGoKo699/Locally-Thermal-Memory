# Why a Gaussian fraction of the record survives

Fix the transition window of the [theorem](model.md), so $`a_n=\sqrt n\,r=z_n+x+o(1)`$. Write $`q=\Phi(-x)`$. We prove that for **each** allowed input, the approximating output contains a positive part of trace approaching q which approaches $`q\tau_n`$ in trace norm. Both messages therefore share this much indistinguishable mass. Taking separate distance bounds to equilibrium and adding them would lose a factor of two.

Use normalized trace $`\langle A\rangle=2^{-n}\mathrm{Tr}(A)`$. For the random field U in the [product approximation](conditioning.md), write

```math
L_U=\bigotimes_i(I+r U_i\cdot\sigma),
\qquad \widetilde\omega=2^{-n}\mathbb E L_U .
```

Every $`L_U`$ is a positive likelihood relative to the uniform state, with normalized trace one.

## A cutoff on eigenvalues

Take a spectral projection separately for each field,

```math
B_n=\frac{n^d}{(\ln n)^{4h+2}},
\qquad A_U=L_U\,\mathbf 1_{\{L_U\le B_n\}} .
```

Thus $`0\le A_U\le L_U`$ and $`A_U\le B_n I`$. We retain the eigenvalues at or below the cutoff and set the others to zero.

Why discard anything? For a classical uniform array with N rows, the uncut normalized second moment of the mixture is at least $`(1+r^2)^n/N`$ from equal-row pairs alone. For exact equilibrium with $`N=O_k(n^h)`$ this diverges even at $`nr^2=(3h/2)\ln n`$, below the transition. Rare large eigenvalues dominate that test.

## The mass retained by one field

In the eigenbasis for U the eigenvalues are products of $`1+r a_i`$ with $`a_i=\pm1`$. Weighting by the eigenvalues in normalized trace makes the signs independent with means r. The log eigenvalue is

```math
\ell(a)=\frac n2\ln(1-r^2)+\lambda\sum_i a_i,
\quad \lambda=\frac12\ln\frac{1+r}{1-r}.
```

Its mean is $`a_n^2/2+O(nr^4)`$ and its standard deviation is $`\lambda\sqrt{n(1-r^2)}=a_n(1+O(r^2))`$. Since $`nr^4\to0`$ and $`\ln\ln n=o(z_n)`$,

```math
\frac{\ln B_n-\mathbb E\ell(a)}
{\lambda\sqrt{n(1-r^2)}}\longrightarrow -x .
```

The central limit theorem for bounded independent signs gives $`\langle A_U\rangle\to q`$. The retained mass is the same for every field, even before taking the limit.

## Two fields need not commute

Take independent draws U and V for the same input. Put $`c_i=U_i\cdot V_i`$, $`Q=\sum_i c_i`$. Call a pair typical when $`|Q|\le n/(\ln n)^2`$. For all other pairs, positivity and the spectral cutoff give

```math
0\le\langle A_U A_V\rangle
\le B_n\langle A_V\rangle\le B_n .
```

The [overlap bound](overlap.md) makes their total contribution $`O_k((\ln n)^{-2})`$.

For a typical pair the two local eigenprojectors with labels a and b have ordinary trace of their product $`(1+c_i ab)/2`$. Expand the two spectral sums **inside the trace**. At each site use the probability law

```math
p_i(a,b)=
\frac{(1+ra)(1+rb)(1+c_i ab)}{4(1+r^2c_i)}
\quad (a,b=\pm1).
```

Under the product of these pair laws we have the exact identity

```math
\begin{aligned}
\langle A_U A_V\rangle
&=Z\,\Pr\{\ell(a)\le\ln B_n,\ \ell(b)\le\ln B_n\},\\
Z&=\prod_i(1+r^2 c_i).
\end{aligned}
```

This probability represents a trace of two operators. It makes no assertion about simultaneous measurement of noncommuting observables. The [six-spin check](../verification/README.md) evaluates both sides directly.

## Why typical pairs separate in the limit

First, $`\ln Z=r^2 Q+O(nr^4)=o(1)`$ uniformly on typical pairs. The exact site moments under the tilted law are

```math
\begin{aligned}
\mathbb E a_i=\mathbb E b_i&=\frac{r(1+c_i)}{1+r^2 c_i},\\
\mathrm{Cov}(a_i,b_i)&=\frac{c_i(1-r^2)^2}{(1+r^2c_i)^2}.
\end{aligned}
```

The shift of either sign sum from mean $`nr`$ is $`O(r|Q|+nr^3)=o(\sqrt n)`$. Each variance sum is $`n+O(nr^2)`$ and the covariance sum is $`Q+O(nr^2)=o(n)`$. Individual sign pairs may even agree or disagree deterministically.

For any deterministic sequence of typical pairs, every fixed nonzero linear combination of the two centered sign sums has variance asymptotic to n times the squared coefficient norm. The independent site contributions are bounded, so the Lindeberg condition holds. By Cramér–Wold, after subtracting $`nr`$ from both sums and scaling by $`\sqrt n`$, the joint limit is two independent standard normal variables. The two moving thresholds both converge to $`-x`$ on this scale. The joint probability tends to $`q^2`$. This convergence is uniform over typical pairs, since a violating subsequence would itself give a deterministic sequence contradicting the argument.

## The common part and the optimal test

Put $`A=\mathbb E A_U`$. Independence, the preceding bounds and the vanishing probability of atypical pairs give

```math
\langle A^2\rangle\to q^2,\qquad
\langle(A-qI)^2\rangle\to0 .
```

By Cauchy–Schwarz, $`\langle|A-qI|\rangle\to0`$. Thus $`2^{-n} A`$ is a positive part of $`\widetilde\omega`$ approaching $`q\tau_n`$ in trace norm. The remaining positive operator has trace $`1-q+o(1)`$. When taking the difference between the two approximating outputs, the two uniform parts cancel up to vanishing error. The trace norm of the difference of the remainders is at most the sum of their traces.

The product approximation adds vanishing trace distance for each input. Consequently the actual output distance is at most $`1-q+o(1)=\Phi(x)+o(1)`$. All constants and limits are uniform over admissible states, so this also bounds the supremum. The [word decoder](encoding.md) attains the matching lower limit. This proves the [cutoff theorem](model.md).

[What changes if the assumptions change?](interpretation.md)
