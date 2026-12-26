"""Seeded Monte Carlo check, not a proof. Python 3.10+, NumPy 1.20+."""

from math import erf, log, sqrt

import numpy as np

BATCH, TRIALS = 64, 2048
OFFSETS = (-1, 0, 1)


def scores(y):
    """All simplex scores, including row 0. Pad the absent site 0 by zero."""
    h = np.zeros((y.shape[1]+1, len(y)), dtype=np.int16)
    h[1:] = y.T
    width = len(y)
    while width < h.size:
        pairs = h.reshape(-1, 2, width)
        a, b = pairs[:, 0], pairs[:, 1]
        diff = a - b
        a += b
        b[:] = diff
        width *= 2
    return h.T


def wiring(rng, n, count):
    """Keep a uniform k-subset and independently permute its complement."""
    k = n // 2
    wire = np.tile(np.arange(n), (count, 1))
    order = rng.permuted(wire, axis=1)
    free = order[:, k:]
    wire[np.arange(count)[:, None], free] = rng.permuted(free, axis=1)
    return wire, order[:, :k]


def check_small():
    # Exhaust all seven-site readouts against direct dot products.
    words = 1 - 2 * ((np.arange(128)[:, None] >> np.arange(7)) & 1)
    rows = [[(-1)**sum((i >> d & 1)*(a >> d & 1) for d in range(3))
             for i in range(1, 8)] for a in range(8)]
    np.testing.assert_array_equal(scores(words), words @ np.transpose(rows))
    wire, pins = wiring(np.random.default_rng(7), 7, 1024)
    assert pins.shape == (1024, 3) and (np.diff(np.sort(pins), axis=1) > 0).all()
    assert (np.sort(wire) == np.arange(7)).all()
    assert (np.take_along_axis(wire, pins, axis=1) == pins).all()
    assert set((wire == np.arange(7)).sum(axis=1)) == {3, 4, 5, 7}


def simulate(n):
    rng = np.random.default_rng(20261226 + n)
    z = sqrt(2 * log(n))
    cutoff = sqrt(n) * (z + log(log(n)) / z)
    p = (n // 2) / n
    parity = np.array([(-1)**a.bit_count() for a in range(n+1)], dtype=np.int16)
    counts = np.zeros((3, 2, 2), dtype=int)
    for _ in range(TRIALS // BATCH):
        seeds = rng.integers(0, n+1, (BATCH, 1))
        raw = parity[seeds & np.arange(1, n+1)]
        wire, _ = wiring(rng, n, BATCH)
        shuffled = np.take_along_axis(raw, wire, axis=1)
        # Noise commutes in law with wiring. Share random draws across models
        # and offsets. Complementing the observations negates every score.
        u = rng.random(raw.shape)
        for i, x in enumerate(OFFSETS):
            r = 2 * (z + x) / sqrt(n)
            assert 0 <= r <= 1
            for j, (signal, v) in enumerate(((shuffled, r), (raw, p*r))):
                h = scores(np.where(u < (1+v)/2, signal, -signal))
                counts[i, j, 0] += (h.max(axis=1) >= cutoff).sum()
                counts[i, j, 1] += (h.min(axis=1) <= -cutoff).sum()
    for x, pair in zip(OFFSETS, counts / TRIALS):
        limit = .75 + .25 * erf(x / sqrt(2))
        print(f"{n:5d} {x:+2d}", end="")
        for hit, alarm in pair:
            print(f"   {hit:.4f} {alarm:.4f} {(1+hit-alarm)/2:.4f}", end="")
        print(f"   {limit:.4f}")


if __name__ == "__main__":
    check_small()
    print(f"{TRIALS} paired draws per row. Positive means declare first.")
    print("    n  x    pin TP pin FP  Psucc    iid TP iid FP  Psucc    limit")
    for exponent in (7, 9, 11, 13):
        simulate(2**exponent - 1)
