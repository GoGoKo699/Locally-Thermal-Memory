"""Deterministic finite checks for thermal likelihoods. Run with Python and NumPy."""

from functools import reduce

import numpy as np


Q, R, CAP = 0.25, 0.1, 1.1
TAU = np.diag([1 - Q, Q])
INV = np.diag(1 / np.sqrt(TAU.diagonal()))
I = np.eye(2)
PAULI = (np.array([[0, 1], [1, 0]]), np.array([[0, -1j], [1j, 0]]), np.diag([1, -1]))
TOL = 1e-12


def close(actual, expected):
    np.testing.assert_allclose(actual, expected, atol=TOL, rtol=0)


def require(condition, message):
    if not condition:
        raise AssertionError(message)


def positive(a):
    close(a, a.conj().T)
    require(np.linalg.eigvalsh(a).min() >= -TOL, "Positive order failed")


def check_thinning():
    """Test the channel on an operator basis, including the off-diagonal units."""
    outcomes = []
    for axis in PAULI:
        for sign in (-1, 1):
            effect = (I + sign * axis) / 6
            prepared = TAU + ((I + 3 * sign * axis) / 2 - TAU) / 8
            positive(prepared)
            close(np.trace(prepared), 1)
            outcomes.append((effect, prepared))
    close(sum(e for e, _ in outcomes), I)
    for a in np.eye(4).reshape(4, 2, 2):
        reset = np.trace(a) * TAU
        revealed = sum(np.trace(e @ a) * b for e, b in outcomes)
        close((1 - 8 * R) * reset + 8 * R * revealed, (1 - R) * reset + R * a)


def qubit(p, c):
    state = np.array([[1 - p, c], [np.conj(c), p]])
    positive(state)
    return state


def proxy(state):
    """Check the second moment and the leading tilted log-variance coefficient."""
    p, c = state[1, 1].real, state[0, 1]
    v = ((p - Q) ** 2 + abs(c) ** 2) / (Q * (1 - Q))
    close(v, 1 + ((1 - 2 * Q) * (p - Q) - np.linalg.det(state)) / (Q * (1 - Q)))
    h = INV @ (state - TAU) @ INV
    close(np.trace(TAU @ h @ h), v)
    values, vectors = np.linalg.eigh(h)
    eps = 1e-5
    weights = (vectors.conj().T @ TAU @ vectors).diagonal().real * (1 + eps * values)
    close(weights.sum(), 1)
    logs = np.log1p(eps * values)
    var = weights @ (logs - weights @ logs) ** 2
    np.testing.assert_allclose(var / eps**2, v, atol=1e-9, rtol=1e-4)
    return v


def check_products():
    # Both branches have mean excitation q, but their one-site states are mixed.
    a = [qubit(.10, .12j), qubit(.40, .15 + .20j), qubit(.25, -.19)]
    b = [qubit(.30, .18), qubit(.20, -.12j), qubit(.25, .21j)]
    for states in (a, b):
        close(np.mean([s[1, 1] for s in states]), Q)
        v = np.mean([proxy(s) for s in states])
        require(0 < v < .9, "Mixed branch should have a strict variance deficit")
        print(f"Mean variance coefficient at mean excitation q = {v:.9f}")
    close(proxy(TAU), 0)
    close(proxy(qubit(Q, np.sqrt(Q * (1 - Q)))), 1)

    root = reduce(np.kron, [np.sqrt(TAU)] * len(a))

    def inner(x, y):
        z = np.trace(root @ x @ root @ y)
        close(z.imag, 0)
        return z.real

    def likelihood(states):
        return reduce(np.kron, [I + R * INV @ (s - TAU) @ INV for s in states])

    def capped(x):
        d, u = np.linalg.eigh(x)
        require(d.min() < CAP < d.max(), "Cap must cut through the spectrum")
        y = (u * np.minimum(d, CAP)) @ u.conj().T
        positive(y)
        positive(x - y)
        positive(CAP * np.eye(len(x)) - y)
        return y

    x, y = likelihood(a), likelihood(b)
    require(np.linalg.norm(x @ y - y @ x) > 1e-5, "Commuting test pair")
    require(np.linalg.norm(root @ x - x @ root) > 1e-5, "Thermally diagonal test")
    factors = [1 + R**2 * np.trace((s - TAU) @ INV @ (t - TAU) @ INV)
               for s, t in zip(a, b)]
    close(inner(x, y), np.prod(factors))
    u, v = capped(x), capped(y)
    require(0 <= inner(u, v) <= min(CAP, inner(x, y)) + TOL, "Cross bound failed")
    test = reduce(np.kron, [(I + axis) / 2 for axis in PAULI])
    mean = (u + v) / 2
    cost = np.trace(root @ root @ test).real
    require(inner(test, test) <= cost + TOL, "Test cost bound failed")
    require(inner(test, mean)**2 <= inner(test, test) * inner(mean, mean) + TOL,
            "Weighted Cauchy-Schwarz failed")
    print(f"Overlap before and after capping = {inner(x, y):.9f}, {inner(u, v):.9f}")


if __name__ == "__main__":
    check_thinning()
    check_products()
    print("All finite likelihood and thinning checks passed.")
