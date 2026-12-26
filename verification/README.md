# Finite checks

Run these commands from the repository root in a Python environment with pip.

```sh
python3 -m pip install -r verification/requirements.txt
python3 verification/verify.py
python3 verification/check_likelihood.py
```

The [script](verify.py) enumerates small systems deterministically. It uses NumPy and the Python standard library. A successful run ends with `All finite checks passed.` Numeric comparisons use an absolute tolerance of 1e-12. The checks were exercised with Python 3.12.16 and NumPy 2.3.5.

| Check | What to look for |
| --- | --- |
| Seven-spin memory | Eight words balance every pair of spins. The script compares the full binary channel matrix with direct word probabilities. It also checks the true-word bound and averages false alarms over all sign translations. |
| Pure inputs | Coherent sums over the two word lists give identity divided by four on all 21 pairs. Their reduced cross terms vanish, which checks the entire two-dimensional span. |
| Marginal error | The first three spins identify a word. Adding a point mass with weight 1/8 gives an independent two-record overlap second moment of 4.1875 on the remaining four spins. |
| Noncommuting likelihoods | Direct spectral truncation of two six-spin matrices agrees with enumeration of tilted sign pairs. The normalized trace at cap 1.3 is about 0.168274216146. |
| Entangled input | Every pair of the five-cycle graph state is maximally mixed. After conditioning on one spin, the script reconstructs the four-spin noisy output from thinned Pauli records and checks one term in the information bound. |

For the seven-spin example, the two messages use the array and its global sign reversal. The decoder accepts the first message within one mismatch of any of its words. At polarization retention 0.75 the success probability is about 0.81908417. The optimal value printed alongside it concerns this fixed pair of diagonal states. The large-system threshold and the converse for arbitrary encodings require the analytical proofs.

## Rare thermal events

[The likelihood check](check_likelihood.py) tests the sparse Pauli preparation on all four matrix units. It compares direct weighted inner products with their product formula on two coherent three-site products that fail to commute. The overlap decreases from 0.998092091 to 0.986097964 under the spectral cap. It also verifies positive order, the thermal cost bound and Cauchy–Schwarz. Two mixed branches with the same mean excitation have different variance coefficients, 0.280888889 and 0.170488889 per site. The [rare-event proof](../science/rare-events.md) explains why one cannot set both coefficients to one.

## Hidden labels

Run `python3 verification/check_pins.py` and `python3 verification/check_window.py` with Python 3.10 or later. The [exact check](check_pins.py) uses integer counts and fractions. It checks accidental fixed points, distinguishes the individual likelihoods from a derangement model, enumerates all fully shuffled diagonal vertices and evaluates the spin projectors by distance.

The [seeded experiment](check_window.py) tests every seven-site transform against direct scores. It then uses 2048 paired draws per row at lengths 127, 511, 2047 and 8191. It compares actual hidden pins against independent visibility $`r\lfloor n/2\rfloor/n`$. Complementing the same samples estimates false alarms. Each success estimate has standard error at most 0.0111. Comparisons share randomness.

At length 8191 the offset-zero run gave about 0.650 for the one-sided test, compared with 0.642 in the product simulation. The extra threshold margin is still 0.518 standard deviations. A planted Gaussian score with this margin and no false alarms predicts about 0.651. These are finite checks of a particular decoder. The [limiting optimum](../science/pins.md) follows from the proof.
