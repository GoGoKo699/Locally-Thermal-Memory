# Related work and proof ingredients

[Structured bibliography](references.bib) · [Model](../science/model.md) · [Proof map](../science/README.md)

The question here is an optimization over **input pairs**. Each input separately has to look thermal on every k sites. The reader gets one noisy register and no external reference. This combination changes which comparisons can establish a sharp upper bound.

## Equilibration and communication

[Kastoryano, Reeb and Wolf](https://arxiv.org/abs/1111.2123) study convergence of tensor powers of quantum Markov evolutions. Their Theorem 7 and Proposition 9 give the general pre-cutoff and a cutoff with separable inputs, respectively. A worst-case convergence time over separable states allows fully polarized words. Such words are powerful witnesses precisely because individual spins show a bias. Here they fail the local constraint.

[Šmíd, Meister, Berta and Bondesan](https://arxiv.org/abs/2608.28451) study equilibration of sums of geometrically local observables under rapid mixing. Their stated distinction between local and global relaxation motivates a complementary question. When the local marginals are already stationary, how much memory can correlations retain?

[Song, Wang, Tomamichel and Fang](https://arxiv.org/abs/2609.37240) compare output spectra of the depolarizing channel with a pure product reference. Theorem 1 gives an approximate majorization statement at fixed channel parameters. Even exact domination by a polarized product output would leave the local penalty undetermined. At our transition a polarized string is still overwhelmingly distinguishable from uniform by magnetization alone. Our noise also changes with n.

[Pastawski, Kay, Schuch and Cirac](https://arxiv.org/abs/0904.4861) analyze passive protection of quantum information, including a protecting Hamiltonian. Here no interaction acts during storage. The information recovered is classical, even for the coherent encoding.

The [passive mixing calculation in Quantum Mixing Depth](https://github.com/GoGoKo699/Quantum-Mixing-Depth/blob/754b965b3d5f340884c4449e73aa4439b787aa8d/science/passive.md) uses a complete-channel criterion with access to a reference. It supplies a useful unrestricted time scale. [Quantum Purity Noise Budget](https://github.com/GoGoKo699/Quantum-Purity-Noise-Budget/blob/26f8a84960aa8a4321b83c599842571273b70935/science/model.md) asks how many copies suffice to test an unknown pure source. Here the encoder optimizes a known pair for one readout.

## Balanced words and pure states

The short binary arrays in [the construction](../science/encoding.md) are classical. [Alon, Babai and Itai](https://doi.org/10.1016/0196-6774%2886%2990019-2), Section 6, especially Propositions 6.4–6.5, give the bounded-independence construction. We include the rank proof. The sampling and decoding arguments use [Hoeffding's bound](https://doi.org/10.1080/01621459.1963.10500830) for sums of independent bounded variables.

[Kłobus and coauthors](https://arxiv.org/abs/1906.01311) study k-uniform mixed states. [Goyeneche and Życzkowski](https://arxiv.org/abs/1404.3586) explain the correspondence between irredundant arrays and uniform reductions. [Yan and coauthors](https://pmc.ncbi.nlm.nih.gov/articles/PMC10137479/), Theorem 1, give a code construction from orthogonal partitions. The seven-spin supports are the two cosets familiar from [Steane's coding framework](https://arxiv.org/abs/quant-ph/9605021). We use the separation mechanism to keep the same number of candidate words, the same noisy Z readout and the same asymptotic profile even for an entire [locally constrained span](../science/pure.md).

## Techniques for the upper bound

[Brandão and Harrow](https://arxiv.org/abs/1310.0017) use local measurement and conditioning for product-state approximations, including control of reduced states in Theorem 17. Good agreement on a small subsystem alone would not suffice here. The [entropy chain and thinned records](../science/conditioning.md) bound the trace error of the whole noisy output at the physical polarization.

[Pathegama and Barg](https://arxiv.org/abs/2308.11009) study smoothing of binary codes under noise. Proposition 4.6 uses a positive relative dual distance. Fixed-strength arrays need only constant dual distance. [Derksen, Ivanov, Lee and Viola](https://arxiv.org/abs/2405.13143), Theorem 7, control symmetric tests. A search against a specific list of words can depend on the positions and signs of all coordinates.

[Niles-Weed and Zadik](https://arxiv.org/abs/2007.11138), Theorem 2 and Section 4, use overlap rates and conditional second moments for discrete signals in additive Gaussian noise. Here the input can be quantum, the marginal hypothesis must imply the overlap estimate, and the target is the entire trace-distance profile in the transition window. The [spectral cutoff](../science/profile.md) uses a joint sign law inside a trace to handle pairs of incompatible eigenbases.

[Watrous](https://cs.uwaterloo.ca/~watrous/TQI/) supplies the state discrimination and entropy background. The [reading guide](../learning/WATROUS_BRIDGE.md) gives section-level pointers. The probabilistic limit steps use the Lindeberg central limit theorem and Cramér–Wold with the boundedness and covariance conditions verified in the proof.

These comparisons identify the ingredients used and the limits of the nearby statements. They do not establish exhaustive priority.

## Reading the first orthogonal image

[Matsumoto, §4](https://arxiv.org/abs/1010.1030) defines a reverse test by preparing a pair of quantum states from two classical laws through one channel. The [orbit argument](../science/orbit.md) uses this idea with independent signs. The extra property needed here is that every pure preparation passes the common midpoint projection with the same probability. This gives a product bound on the trace distance left after the projection. The matching readout groups X strings into disjoint sets and takes a transverse vote, keeping coherence within each set. The [unrestricted memory profile](../science/profile.md) alone bounds only the mass available for that vote.

## Tests on a quarter-filled bath

The [rare-event result](../science/rare-events.md) reuses the prefix and overlap ideas above. Its input has an entropy floor and its reference state has unequal eigenvalues. The weighted positive pairing handles incompatible measurement bases. Keeping the mixed conditional factors lets the entropy floor bound the weight of almost pure branches. The [companion reset proof](https://github.com/GoGoKo699/Locally-Thermal-Correlation-Cooling/blob/main/science/noisy-reset.md) derives the thermal test size from energy conservation and constructs a single permutation in each sector. Its list of candidate words uses the elementary projective construction of pairwise independent linear forms over a finite field.

## Partially lost labels

[Tang and Polyanskiy](https://arxiv.org/abs/2111.00559) study classical communication through noisy uniform permutations. Here a uniform subset keeps its labels, and the message itself must leave every pair maximally mixed. [Partial Shuffle Entanglement](https://github.com/GoGoKo699/Partial-Shuffle-Entanglement/blob/1e9751488df3620c8e2b8848f9c769da5fae99cb/science/visibility.md) controls the whole output in trace distance. The [pinned memory argument](../science/pins.md) combines that estimate with the intact-label result and checks the specific complementary translation. The [spin example](../science/spin.md) separates one finite quantum encoding from the full-shuffle optimum among computational-basis mixtures.
