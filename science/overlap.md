# What local equilibrium forces on two copies

The [conditional product lemma](conditioning.md) associates a distribution of unit-vector fields to each input. How often can two such fields point mostly the same way? A fully polarized product input would give two fields that agree everywhere outside their two prefixes. Local equilibrium rules out such concentration.

Draw U and V **independently from the same encoding**, including separate prefix lengths, sets, bases, outcomes and unit-vector choices. Define

```math
Q=\sum_{i=1}^n U_i\cdot V_i.
```

For $`h=\lfloor k/2\rfloor`$, the needed estimate is

```math
\mathbb E Q^{2h}\le C_k(n^h+n^{2h}\delta_n^2).
```

The constant is independent of the state, n and the prefix length distribution in the construction. The square on the local tolerance determines the accuracy crossover.

## Remove the final randomization

Fix both prefix sets and records. The unit-vector completions are independent across sites conditional on these data. Write u and v for their conditional means, respectively. The conditional mean of Q is

```math
Q_0=\sum_{i\in J} u_i\cdot v_i,
```

where J excludes the **union** of both prefixes. A discarded site has zero mean in at least one copy. The centered summands of $`Q-Q_0`$ are independent and bounded by two. In the expansion of their sum to power $`2h`$, any term containing a singleton index has zero conditional mean. The other terms use at most h indices. Their total contribution is $`O_k(n^h)`$. By the power triangle inequality it remains to bound the moment of $`Q_0`$.

## Put the conditional means back into the input

On two copies of site i consider the observable

```math
F_i=X_i\otimes X_i+Y_i\otimes Y_i+Z_i\otimes Z_i
=2\,\mathrm{Swap}_i-I .
```

Here X, Y and Z are Pauli operators. The observables on distinct sites commute. Given both records, take the tensor product of the two conditional states restricted to J. The expectation of $`F=\sum_{i\in J}F_i`$ is exactly $`Q_0`$. Scalar Jensen applied to the spectral measure of F bounds $`Q_0^{2h}`$ by the conditional expectation of $`F^{2h}`$.

Keep the sets fixed and average over both records. No measurement was performed on J. Forgetting the records restores **two independent copies** of the original reduction on J. Thus

```math
\mathbb E[Q_0^{2h}\mid\text{sets}]
\le \mathrm{Tr}[(\rho_J\otimes\rho_J)F^{2h}].
```

Using one shared outcome would invalidate this step. The measurement may reveal a classical latent variable, as in the [finite overlap check](../verification/README.md).

## Count the surviving terms

There are at most $`n^{2h}`$ ordered index tuples in the expansion. Since $`F_i^2=3I-2F_i`$, every local power reduces to a linear combination of I and $`F_i`$ with coefficients bounded in terms of k alone. Only tuples with every site appearing at least twice can contribute an identity term. These number $`O_k(n^h)`$.

Every other term expands into products $`P\otimes P`$ for a nonidentity Pauli string of weight at most $`2h\le k`$. The marginal assumption and the unit operator norm of P imply

```math
|\mathrm{Tr}(\rho P)|\le2\delta_n.
```

The two-copy expectation is its square. Summing absolute bounds on coefficients gives the claimed moment, including the contribution from the unit-vector completions.

For $`d`$ from the [model](model.md), Markov's inequality now gives

```math
\Pr\!\left(|Q|\gt\frac{n}{(\ln n)^2}\right)
\le C_k n^{-d}(\ln n)^{4h}.
```

The exponent is h at exact equilibrium and the smaller of h and $`2\beta`$ for tolerance $`n^{-\beta}`$. Only this probability estimate and the product representation enter the [last step of the converse](profile.md).
