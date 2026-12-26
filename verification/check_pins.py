"""Exact seven-qubit checks at visibility 3/4. Run with Python 3.10+."""

from collections import Counter
from fractions import Fraction as F
from functools import lru_cache
from itertools import combinations, permutations
from math import comb

SITES = range(7)
WORDS = range(128)
SIMPLEX = tuple(sum(((a & i).bit_count() % 2) << (i-1) for i in range(1, 8))
                for a in range(8))


def pilot(k, derange=False):
    """Average over pin sets and free permutations before the likelihood test."""
    fixed, inputs = Counter(), Counter()
    for free in combinations(SITES, 7-k):
        for perm in permutations(free):
            if derange and any(i == j for i, j in zip(free, perm)):
                continue
            wire = list(SITES)
            for i, j in zip(free, perm):
                wire[i] = j
            fixed[sum(i == j for i, j in enumerate(wire))] += 1
            for x in SIMPLEX:
                inputs[sum(((x >> i) & 1) << j for i, j in enumerate(wire))] += 1
    counts = [sum(m * 7**(7-(x ^ y).bit_count()) for x, m in inputs.items())
              for y in WORDS]
    total = sum(counts)
    assert total == sum(fixed.values()) * 8 * 8**7
    # Complement commutes with noise and permutations.
    delta = [F(counts[y]-counts[127-y], total) for y in WORDS]
    success = F(1, 2) + sum(map(abs, delta)) / 4
    # A Fano line is the complement of a nonzero simplex word.
    table = {}
    for y, d in enumerate(delta):
        if y.bit_count() <= 3:
            key = y.bit_count() + int((127-y) in SIMPLEX)
            assert table.setdefault(key, d * 2**20) == d * 2**20
    return success, fixed, [table[i] for i in range(5)]


def check_pilot():
    for i, j in combinations(SITES, 2):
        assert Counter(((x >> i) & 1, (x >> j) & 1) for x in SIMPLEX) == {
            (0, 0): 2, (0, 1): 2, (1, 0): 2, (1, 1): 2}
    expected = {3: [F(-194049, 35), F(-332289, 35)],
                0: [F(-31671, 5)] * 2, 7: [4725, -50571]}
    for k in (3, 0, 7):
        p, fixed, table = pilot(k)
        assert table == [50571, 4725, -4725] + expected[k]
        assert p == (F(107359, 131072) if k == 7 else F(181643, 262144))
        if k == 3:
            assert fixed == {3: 315, 4: 280, 5: 210, 7: 35}
            # Success alone fails to detect the incorrect derangement channel.
            wrong_p, wrong_fixed, wrong_table = pilot(k, derange=True)
            assert wrong_p == p and wrong_fixed == {3: 315}
            assert wrong_table[3:] == [F(-240129, 35), F(-147969, 35)]
        print(f"Simplex, {k} pins: {p}")


def shell_vertices():
    # Mean W=7/2, second moment 14. A vertex has at most three weights.
    # Evaluate the quadratic Lagrange polynomials and drop zero masses.
    vertices = set()
    for triple in combinations(range(8), 3):
        q = []
        for i in triple:
            j, k = (x for x in triple if x != i)
            q.append((i, F(28-7*(j+k)+2*j*k, 2*(i-j)*(i-k))))
        if all(p >= 0 for _, p in q):
            vertices.add(tuple((i, p) for i, p in q if p))
    return vertices


def noisy_shell(x, y):
    # a of the x original ones stay one and y-a zeroes flip.
    return F(sum(comb(x, a) * comb(7-x, y-a) * 7**(7-x-y+2*a)
                 for a in range(max(0, x+y-7), min(x, y)+1)), 8**7)


def check_diagonal():
    vertices = shell_vertices()
    assert len(vertices) == 14
    outputs = [[sum(p * noisy_shell(x, y) for x, p in q) for y in range(8)]
               for q in vertices]
    assert all(sum(q) == 1 for q in outputs)
    best = max(sum(map(max, v, w))/2 for v, w in combinations(outputs, 2))
    assert best == F(181643, 262144)
    print(f"Zero pins, diagonal optimum over 14 vertices: {best}")


# j and z are twice the spin and magnetic number. Each block is the
# normalized projector, including all multiplicities. Message 1 flips z.
MIX = {(1, -1): 40, (3, -3): 13, (7, 3): 8, (7, 5): 11}
SPINS = (1, 3, 5, 7)


@lru_cache(None)
def kernel(j, w):
    """Entries of the normalized (j,7-2w) projector by half-distance d."""
    u = (7-j)//2
    radius = min(w, 7-w)
    if u > radius:
        return [F(0)] * (radius+1)
    # On weight w, 4 J^2 = (7-2w)^2 I + 14 I + 4 A for the Johnson
    # adjacency A. At distance d, the counts of neighbors one step nearer,
    # equally far, and one step farther are d^2, d(7-2d), (w-d)(7-w-d).
    theta = (w-u)*(7-w-u)-u
    f = [F(1, comb(7, w))]
    for d in range(radius):
        nearer = d*d*f[d-1] if d else 0
        f.append(((theta-d*(7-2*d))*f[d]-nearer) / ((w-d)*(7-w-d)))
    return f


def entry(w, d):
    z = 7-2*w
    return sum((MIX.get((j, z), 0)-MIX.get((j, -z), 0)) * kernel(j, w)[d]
               for j in SPINS) / 72


@lru_cache(None)
def noisy_entry(w, d):
    # 2d off-diagonal factors each gain 6/8. Among the common bits
    # flip a of the ones and b of the zeroes in the backward sum.
    return F(6**(2*d), 8**7) * sum(
        comb(w-d, a)*comb(7-w-d, b)*7**(7-2*d-a-b)*entry(w-a+b, d)
        for a in range(w-d+1) for b in range(7-w-d+1))


def outcome_difference(j, z):
    w, u = (7-z)//2, (7-j)//2
    rank = comb(7, u) - (comb(7, u-1) if u else 0)
    # Trace against the unnormalized outcome projector.
    return rank * comb(7, w) * sum(
        comb(w, d)*comb(7-w, d)*kernel(j, w)[d]*noisy_entry(w, d)
        for d in range(min(w, 7-w)+1))


def check_quantum():
    # Permutation and axial invariance reduce the pair constraints to these.
    assert sum(MIX.values()) == 72
    assert sum(m*z for (j, z), m in MIX.items()) == 0
    assert sum(m*z*z for (j, z), m in MIX.items()) == 7*72
    assert sum(m*j*(j+2) for (j, z), m in MIX.items()) == 21*72
    pos = [outcome_difference(j, z) for j in SPINS for z in range(1, j+1, 2)]
    neg = [outcome_difference(j, -z) for j in SPINS for z in range(1, j+1, 2)]
    assert neg == [-p for p in pos]
    assert [5242880*p for p in pos] == [
        -692208, -141876, -655140, 69156, 169470, -33750,
        46953, 213735, 285675, 39165]
    success = F(1, 2) + sum(map(abs, pos+neg))/4
    assert success == F(948751, 1310720)
    print(f"Invariant quantum witness, any pin count: {success}")


if __name__ == "__main__":
    check_pilot()
    check_diagonal()
    check_quantum()
