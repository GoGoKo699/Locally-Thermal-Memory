"""Small matrix checks for the midpoint bound and the parity-array readout.

The seven-spin test isolates the noisy word mixture. It does not include the
orthogonality clock or estimate the large-register limit.
"""
from itertools import product

import numpy as np
from numpy.testing import assert_allclose


I = np.eye(2)
X = np.array([[0, 1], [1, 0]])
Y = np.array([[0, -1j], [1j, 0]])
Z = np.diag([1, -1])
TOL = 2e-12


def tensor(factors):
    result = np.ones((1, 1))
    for factor in factors:
        result = np.kron(result, factor)
    return result


def basis(angle):
    """Columns diagonalize cos(angle) X + sin(angle) Y, in +, - order."""
    phase = np.exp(1j * angle)
    return np.array([[1, 1], [phase, -phase]]) / np.sqrt(2)


def distance(a, b):
    return np.abs(np.linalg.eigvalsh(a - b)).sum() / 2


def check_midpoint():
    r = 0.61
    angles = np.array([0.11, 0.53, 0.21, 0.42, 0.31])
    a, b = np.cos(angles), np.sin(angles)
    eta = r * b / np.sqrt(1 - (r * a) ** 2)
    signs = np.array(list(product((1, -1), repeat=len(a))))
    high = signs.sum(axis=1) >= 1
    ex = tensor(basis(0) for _ in a)
    ey = tensor(basis(np.pi / 2) for _ in a)
    p = ex[:, high] @ ex[:, high].conj().T
    weights = np.prod((1 + signs * r * a) / 2, axis=1)
    mass = weights[high].sum()
    root = (ex * np.sqrt(weights)) @ ex.conj().T
    # Every transverse column has the same squared norm after projection.
    columns = np.sqrt(len(signs)) * root @ ey
    assert_allclose(np.linalg.norm(p @ columns, axis=0) ** 2, mass, atol=TOL, rtol=0)

    # Independently enumerate sequential tilted-axis and midpoint outcomes.
    joint = np.prod((1 + r * signs[:, None, :]) *
                    (1 + signs[:, None, :] * signs[None, :, :] * a) / 4, axis=2)
    mismatch = joint[high[:, None] != high[None, :]].sum()
    projected, laws = [], []
    for s in (1, -1):
        rho = tensor((I + r * (u * X + s * v * Y)) / 2 for u, v in zip(a, b))
        law = np.prod((1 + s * signs * eta) / 2, axis=1)
        assert_allclose((columns * law) @ columns.conj().T, rho, atol=TOL, rtol=0)
        tilted = tensor(basis(s * angle) for angle in angles)
        q = tilted[:, high] @ tilted[:, high].conj().T
        assert_allclose(np.trace(rho @ (q - p) @ (q - p)), mismatch, atol=TOL, rtol=0)
        assert distance(q @ rho @ q, p @ rho @ p) <= np.sqrt(mismatch) + TOL
        projected.append(p @ rho @ p)
        laws.append(law)
    actual = distance(*projected)
    bound = mass * np.abs(laws[0] - laws[1]).sum() / 2
    assert 0 < actual <= bound + TOL
    print(f"Midpoint disagreement {mismatch:.8f}, projected distance {actual:.8f}, "
          f"bound {bound:.8f}")


def check_readout():
    # Seven nonempty parities of three bits. Radius-one balls are disjoint.
    bits = np.array(list(product((0, 1), repeat=3)))
    words = 1 - 2 * ((bits @ bits[1:].T) % 2)
    signs = np.array(list(product((1, -1), repeat=7)))
    ex = tensor([basis(0)] * 7)
    ey = tensor([basis(np.pi / 2)] * 7)
    scores = words @ signs.T
    assert np.max((scores >= 5).sum(axis=0)) == 1
    vote = np.zeros((128, 128), dtype=complex)
    for score in scores:
        ball = ex[:, score >= 5]
        p = ball @ ball.conj().T
        majority = (ey * np.sign(score)) @ ey.conj().T
        vote += p @ majority @ p
    # Return one binary result. Outside all balls the answer is a fair coin.
    plus = (np.eye(128) + vote) / 2
    assert_allclose(plus, plus.conj().T, atol=TOL, rtol=0)
    eig = np.linalg.eigvalsh(plus)
    assert -TOL <= eig.min() and eig.max() <= 1 + TOL
    for word in words:
        translate = tensor(I if w == 1 else Z for w in word)
        assert_allclose(translate @ plus @ translate, plus, atol=TOL, rtol=0)

    r, t = 0.75, 0.36
    success = fine = 0.0
    for s in (1, -1):
        axis = np.cos(t) * X + s * np.sin(t) * Y
        rho = sum(tensor((I + r * w * axis) / 2 for w in word)
                  for word in words) / len(words)
        answer = plus if s == 1 else np.eye(128) - plus
        success += np.trace(answer @ rho).real / 2
        # Resolving the full X string before the same vote destroys its signal.
        diagonal = np.diag(ex.conj().T @ rho @ ex)
        fine += np.dot(diagonal, np.diag(ex.conj().T @ answer @ ex)).real / 2
    assert_allclose(fine, 0.5, atol=TOL, rtol=0)
    assert success > fine + 0.05
    print(f"Seven spins, coarse vote {success:.8f}, fine X then vote {fine:.8f}")


if __name__ == "__main__":
    check_midpoint()
    check_readout()
