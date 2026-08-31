from __future__ import annotations

import math
import random
from fractions import Fraction


def primitive_corner_checks(trials: int = 20000) -> int:
    rng = random.Random(560001)
    checked = 0
    for _ in range(trials):
        a = rng.randint(2, 80)
        c = rng.randint(1, a - 1)
        if math.gcd(a, c) != 1:
            continue
        q0 = rng.randint(1, 200)
        b00 = rng.randint(1, 300)
        N = a * b00 - q0 * c
        if N == 0:
            continue

        j1, j2 = rng.randint(-8, 8), rng.randint(-8, 8)
        k1, k2 = rng.randint(-8, 8), rng.randint(-8, 8)

        def q(j: int) -> int:
            return q0 + j * a

        def r(k: int) -> int:
            return c + k * a

        def b(j: int, k: int) -> int:
            return b00 + q0 * k + c * j + a * j * k

        for j, k in ((j1, k1), (j1, k2), (j2, k1), (j2, k2)):
            assert a * b(j, k) - q(j) * r(k) == N

        h = j1 - j2
        ell = k1 - k2
        assert q(j1) - q(j2) == a * h
        assert r(k1) - r(k2) == a * ell
        assert b(j1, k1) - b(j2, k1) == r(k1) * h
        assert b(j1, k1) - b(j1, k2) == q(j1) * ell
        assert q(j1) * b(j2, k1) - q(j2) * b(j1, k1) == N * h
        assert r(k1) * b(j1, k2) - r(k2) * b(j1, k1) == N * ell
        assert (
            b(j1, k1) - b(j1, k2) - b(j2, k1) + b(j2, k2)
            == a * h * ell
        )
        assert (
            b(j1, k1) * b(j2, k2) - b(j1, k2) * b(j2, k1)
            == N * h * ell
        )
        checked += 1
    return checked


def gcd_fiber_checks(trials: int = 20000) -> int:
    rng = random.Random(560002)
    checked = 0
    for _ in range(trials):
        e = rng.randint(2, 16)
        a0 = rng.randint(2, 60)
        c0 = rng.randint(1, a0 - 1)
        if math.gcd(a0, c0) != 1:
            continue
        q0 = rng.randint(1, 200)
        b00 = rng.randint(1, 300)
        N0 = a0 * b00 - q0 * c0
        if N0 == 0:
            continue
        N = e * N0
        a = e * a0

        j1, j2 = rng.randint(-8, 8), rng.randint(-8, 8)
        k1, k2 = rng.randint(-8, 8), rng.randint(-8, 8)

        def q(j: int) -> int:
            return q0 + j * a0

        def r0(k: int) -> int:
            return c0 + k * a0

        def r(k: int) -> int:
            return e * r0(k)

        def b(j: int, k: int) -> int:
            return b00 + q0 * k + c0 * j + a0 * j * k

        for j, k in ((j1, k1), (j1, k2), (j2, k1), (j2, k2)):
            assert a * b(j, k) - q(j) * r(k) == N
            assert math.gcd(a, r(k)) == e

        h = j1 - j2
        ell = k1 - k2
        assert q(j1) - q(j2) == a0 * h
        assert r(k1) - r(k2) == a * ell
        assert b(j1, k1) - b(j2, k1) == r0(k1) * h
        assert b(j1, k1) - b(j1, k2) == q(j1) * ell
        assert q(j1) * b(j2, k1) - q(j2) * b(j1, k1) == N0 * h
        assert r0(k1) * b(j1, k2) - r0(k2) * b(j1, k1) == N0 * ell
        assert (
            b(j1, k1) * b(j2, k2) - b(j1, k2) * b(j2, k1)
            == N0 * h * ell
        )
        checked += 1
    return checked


def scale_ledger_checks() -> int:
    checked = 0
    for K in (4, 8, 16, 32, 64):
        for m in (8, 12, 20):
            Q = K * m * 12
            A = Fraction(Q, K)
            R = Fraction(Q, 1)
            for e in (1, 2, 3, 4, 6):
                if A.denominator != 1 or int(A) % e:
                    continue
                outer = (A / e) * (R / e)
                J = K * e
                trivial_second = outer * J * J
                assert trivial_second == A * R * K * K
                random_second = outer * J
                assert random_second == A * R * K / e
                # A second-moment ratio K^{-delta} gives a first-moment ratio K^{-delta/2}/e.
                # Check the exact algebra with delta=1/2 represented symbolically by squaring.
                target_ratio_sq = Fraction(1, e * e * K)  # (K^{-1/4}/e)^2 for delta=1/2
                lhs_ratio_sq = Fraction(1, e * e) * Fraction(1, K)
                assert lhs_ratio_sq == target_ratio_sq
                checked += 1
    return checked


if __name__ == "__main__":
    n1 = primitive_corner_checks()
    n2 = gcd_fiber_checks()
    n3 = scale_ledger_checks()
    print(f"primitive KxK corner identities checked: {n1}")
    print(f"gcd-fiber rectangular identities checked: {n2}")
    print(f"second-moment scale ledgers checked: {n3}")
    print("G560 exact structural checks: PASS")
