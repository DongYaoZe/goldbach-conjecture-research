from __future__ import annotations

import math
import random

# G1068 diagnostic checker.
# This verifies only the finite algebra/combinatorics of the heavy/light
# determinant-diagonal lemma.  The H4 scale and polylog envelope inputs are
# inherited analytic statements recorded in RESULT.md, not finite computations.

rng = random.Random(1068)


def diag_ratio(weights):
    m = sum(abs(z) for z in weights)
    if m == 0:
        return 0.0
    return sum(abs(z) ** 2 for z in weights) / m

# 1. Exact slice inequality: sum |K|^2 / sum |K| <= ||K||_infty.
for n in range(1, 80):
    for _ in range(50):
        ws = [complex(rng.uniform(-3, 3), rng.uniform(-3, 3)) for _ in range(n)]
        lhs = diag_ratio(ws)
        rhs = max(abs(z) for z in ws)
        assert lhs <= rhs + 1e-12 * max(1.0, rhs)
print('PASS slice diagonal <= Linfinity cases=', 79 * 50)

# 2. Difference slices from two integer intervals have at most J1+J2-1 values.
for j1 in range(1, 60):
    for j2 in range(1, 60):
        a0 = rng.randint(-30, 30)
        b0 = rng.randint(-30, 30)
        A = range(a0, a0 + j1)
        B = range(b0, b0 + j2)
        hs = {u - t for t in A for u in B}
        assert len(hs) == j1 + j2 - 1
print('PASS exact interval difference-slice count cases=', 59 * 59)

# 3. Packet diagonal bound D <= (# populated h) * Kmax on arbitrary sparse support.
for _ in range(2500):
    j1 = rng.randint(1, 30)
    j2 = rng.randint(1, 30)
    a0 = rng.randint(-10, 10)
    b0 = rng.randint(-10, 10)
    A = list(range(a0, a0 + j1))
    B = list(range(b0, b0 + j2))
    by_h = {}
    kmax = 0.0
    for t in A:
        for u in B:
            if rng.random() < 0.32:  # literal zero extension / sparse support
                continue
            z = complex(rng.uniform(-2, 2), rng.uniform(-2, 2))
            by_h.setdefault(u - t, []).append(z)
            kmax = max(kmax, abs(z))
    D = sum(diag_ratio(ws) for ws in by_h.values())
    assert D <= len(by_h) * kmax + 1e-10
    assert len(by_h) <= j1 + j2 - 1
print('PASS zero-extended packet diagonal bound cases=2500')

# 4. Heavy/light algebra.  Envelope A*T^2, sup <= A*L^C, #h <= c*T.
# Heavy threshold M > A*T^2*L^-B implies D/M <= c*L^(B+C)/T.
for _ in range(5000):
    L = rng.uniform(10.0, 100.0)
    Aenv = rng.uniform(0.01, 8.0)
    T = rng.uniform(50.0, 10000.0)
    B = rng.uniform(0.1, 5.0)
    C = rng.uniform(0.1, 4.0)
    c = rng.uniform(1.0, 4.0)
    threshold = Aenv * T * T * L ** (-B)
    M = threshold * rng.uniform(1.0001, 20.0)
    D_upper = c * Aenv * T * L ** C
    rhs = c * L ** (B + C) / T
    assert D_upper / M < rhs * (1 + 1e-12)
print('PASS heavy-packet Gate-D ratio algebra cases=5000')

# 5. Light packets are deletable before energy by triangle inequality:
# |S| <= M <= envelope*L^-B.  Aggregate statement is linear.
for _ in range(1000):
    L = rng.uniform(10.0, 100.0)
    B = rng.uniform(1.0, 7.0)
    envs = [rng.uniform(0.0, 100.0) for _ in range(rng.randint(1, 50))]
    masses = [e * L ** (-B) * rng.random() for e in envs]
    assert sum(masses) <= sum(envs) * L ** (-B) + 1e-10
print('PASS light-packet absolute deletion algebra cases=1000')

# 6. Demonstrate no contradiction with G1006's arbitrary-weight warning:
# a singleton slice has participation 1 and D=M; it is simply classified
# light unless its mass is comparable with its T^2 envelope.
T = 10_000.0
Aenv = 1.0
singleton_mass = 1.0
D = singleton_mass
assert math.isclose(D / singleton_mass, 1.0)
assert singleton_mass <= Aenv * T * T * T ** (-1)  # illustrative light threshold 1/T
print('PASS concentrated-weight warning preserved (heavy/light bypass, not refutation)')

print('ALL_G1068_DIAGNOSTIC_CHECKS_PASSED')
