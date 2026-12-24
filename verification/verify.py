"""Small deterministic checks of passive bit storage and its quantum converse."""

from itertools import combinations, product
from math import sqrt

import numpy as np


I = np.eye(2)
X = np.array([[0, 1], [1, 0]])
Y = np.array([[0, -1j], [1j, 0]])
Z = np.diag([1, -1])
TOL = 1e-12


def close(actual, expected):
    np.testing.assert_allclose(actual, expected, rtol=0, atol=TOL)


def require(condition, message):
    if not condition:
        raise AssertionError(message)


def tensor(factors):
    result = np.ones((1, 1))
    for factor in factors:
        result = np.kron(result, factor)
    return result


def sign_array():
    """Seven coordinates indexed by nonzero binary triples, basis vectors first."""
    labels = sorted(product([0, 1], repeat=3), key=sum)
    rows = (-1) ** (np.array(labels) @ np.array(labels[1:]).T)
    for i, j in combinations(range(7), 2):
        for a, b in product([-1, 1], repeat=2):
            close(np.mean((rows[:, i] == a) & (rows[:, j] == b)), 0.25)
    return rows


def check_readout(rows):
    """Compare a threshold test with optimal discrimination for one fixed pair."""
    n = rows.shape[1]
    outputs = np.array(list(product([1, -1], repeat=n)))
    score = np.max(outputs @ rows.T, axis=1)
    # Illustrative finite threshold, accepting at most one mismatch with any word.
    accept = score >= n - 2
    for r in (0.0, 0.25, 0.75, 1.0):
        transition = tensor([np.array([[1 + r, 1 - r], [1 - r, 1 + r]]) / 2] * n)

        def law(code):
            match = np.all(code[:, None] == outputs[None, :], axis=-1)
            distribution = match.mean(axis=0) @ transition
            direct = np.prod((1 + r * code[:, None] * outputs[None, :]) / 2, axis=2)
            close(distribution, direct.mean(axis=0))
            close(distribution.sum(), 1)
            return distribution

        p, q = law(rows), law(-rows)
        optimum = np.maximum(p, q).sum() / 2
        close(optimum, 0.5 + 0.25 * np.abs(p - q).sum())
        threshold = (p[accept].sum() + q[~accept].sum()) / 2
        close(threshold, optimum)  # Verified here only for this array and these four r values.
        # True-word detection and translation-averaged false alarms.
        hit = (1 + r) / 2
        require(p[accept].sum() + TOL >= hit**n + n * hit**(n-1) * (1-hit),
                "True word gives a lower bound on acceptance")
        translated = (outputs[:, None, :] * rows[None, :, :]).reshape(-1, n)
        close(law(translated)[accept].sum(), accept.mean())
        if r in (0, 1):
            close(optimum, (1 + r) / 2)
            close(threshold, optimum)
        print(f"r={r:.2f}   threshold={threshold:.8f}   optimal for pair={optimum:.8f}")


def check_pure_span(rows):
    """Test all pair reductions, including the logical cross operator."""
    words = np.vstack([rows, -rows])
    distance = np.sum(words[:, None] != words[None, :], axis=2)
    require(distance[np.triu_indices(16, 1)].min() == 3, "Word separation")
    # Equal-weight coherent superpositions of the two lists.
    weights = 2 ** np.arange(6, -1, -1)
    labels = ((1 - words) // 2) @ weights
    psi = np.zeros((2, 128))
    for i, addresses in enumerate(labels.reshape(2, 8)):
        psi[i, addresses] = 1 / sqrt(8)
    close(psi @ psi.T, I)
    for pair in combinations(range(7), 2):
        flat = [np.moveaxis(v.reshape((2,) * 7), pair, (0, 1)).reshape(4, 32)
                for v in psi]
        for i, j in product(range(2), repeat=2):
            close(flat[i] @ flat[j].T, I[i, j] * np.eye(4) / 4)
    print("pure span: all 21 pair reductions and cross terms passed")


def check_overlap(rows):
    """Contaminate the array with one all-positive word and observe three sites."""
    require(len(np.unique(rows[:, :3], axis=0)) == len(rows), "Prefix must identify row")
    rest = rows[:, 3:]
    overlap = rest @ rest.T
    for xi in (0.0, 0.125, 0.5):
        p = np.full(len(rows), (1 - xi) / len(rows))
        p[0] += xi
        for i, j in combinations(range(7), 2):
            pair = [p[(rows[:, i] == a) & (rows[:, j] == b)].sum()
                    for a, b in product([-1, 1], repeat=2)]
            close(np.abs(np.asarray(pair) - 0.25).sum() / 2, 3 * xi / 4)
        moment = p @ (overlap ** 2) @ p
        close(moment, 4 + 12 * xi**2)
        print(f"contamination={xi:.3f}   independent overlap second moment={moment:.6f}")


def cut(matrix, cap):
    values, basis = np.linalg.eigh(matrix)
    require(np.min(abs(values - cap)) > 1e-8, "Ambiguous cutoff")
    return (basis * np.where(values <= cap, values, 0)) @ basis.conj().T


def check_tilt():
    """Test the projected trace using noncommuting local directions."""
    r = 0.24
    c = np.array([1, -1, 0.3, 0.6, -0.2, -0.7])
    n = len(c)
    left = tensor([I + r * Z] * n)
    right = tensor(I + r * (u * Z + sqrt(1 - u*u) * X) for u in c)
    require(np.linalg.norm(left @ right - right @ left) > 0.01, "Commuting test case")
    signs = np.array(list(product([1, -1], repeat=n)))
    a, b = signs[:, None, :], signs[None, :, :]
    factors = (1 + r*a) * (1 + r*b) * (1 + c*a*b) / (4 * (1 + r*r*c))
    tilted = np.prod(factors, axis=2)
    close(tilted.sum(), 1)
    for cap in (0.8, 1.3, 5.0):
        keep = np.prod(1 + r * signs, axis=1) <= cap
        predicted = np.prod(1 + r*r*c) * tilted[np.ix_(keep, keep)].sum()
        measured = np.trace(cut(left, cap) @ cut(right, cap)) / 2**n
        close(measured, predicted)
        print(f"cap={cap:.1f}   normalized truncated trace={measured:.12f}")


def entropy(state):
    eigenvalues = np.linalg.eigvalsh(state)
    require(eigenvalues.min() >= -TOL, "Negative state eigenvalue")
    positive = eigenvalues[eigenvalues > 0]
    return -positive @ np.log(positive)


def check_information():
    """Condition a five-cycle graph state on one Y outcome and test a chain term."""
    bits = np.array(list(product([0, 1], repeat=5)))
    parity = (bits * np.roll(bits, 1, axis=1)).sum(axis=1)
    graph = ((-1)**parity / sqrt(32)).reshape((2,) * 5)
    for pair in combinations(range(5), 2):
        flat = np.moveaxis(graph, pair, (0, 1)).reshape(4, 8)
        close(flat @ flat.T, np.eye(4) / 4)

    # The first spin has +Y with probability 1/2. The last spin is the target.
    psi = (graph[0] - 1j * graph[1]).reshape(8, 2)
    close(psi.conj().T @ psi, I / 2)
    r = 0.24
    noisy = np.outer(psi.ravel(), psi.ravel().conj())
    for site in range(4):
        terms = [tensor([I]*site + [p] + [I]*(3-site)) for p in (I, X, Y, Z)]
        noisy = r * noisy + (1-r) * sum(p @ noisy @ p for p in terms) / 4
    previous = np.trace(noisy.reshape(8, 2, 8, 2), axis1=1, axis2=3)
    mutual = entropy(previous) + np.log(2) - entropy(noisy)

    # A retained record specifies a uniform axis and sign. Erasure prepares I/2.
    records = [((1-3*r)*I, I/2)]
    for pauli, sign in product((X, Y, Z), (-1, 1)):
        projector = (I + sign * pauli) / 2
        records.append((r * projector, projector))
    rebuilt = np.zeros_like(noisy)
    information, energy = 0.0, 0.0
    for triples in product(records, repeat=3):
        effect, prepared = map(tensor, zip(*triples))
        branch = psi.T @ effect.T @ psi.conj()
        prob = np.trace(branch).real
        if prob <= TOL:
            continue
        posterior = branch / prob
        target = r * posterior + (1-r) * I/2
        rebuilt += prob * np.kron(prepared, target)
        information += prob * (np.log(2) - entropy(target))
        energy += prob * sum(np.trace(posterior @ p).real**2 for p in (X, Y, Z))
    close(rebuilt, noisy)
    require(0 < mutual <= information + TOL, "Data processing failed")
    require(information <= r*r*energy + TOL, "Posterior bound failed for uniform target")
    print(f"chain term={mutual:.10f}   record information={information:.10f}"
          f"   squared-mean bound={r*r*energy:.10f}")


if __name__ == "__main__":
    array = sign_array()
    check_readout(array)
    check_pure_span(array)
    check_overlap(array)
    check_tilt()
    check_information()
    print("All finite checks passed.")
