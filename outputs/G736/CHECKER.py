from __future__ import annotations

from fractions import Fraction
from math import gcd
import random


def inv(a: int, m: int) -> int:
    return pow(a % m, -1, m)


def physical_checks() -> int:
    rng = random.Random(736)
    checks = 0
    for _ in range(5000):
        a = rng.randint(2, 30)
        q0 = rng.randint(1, 40)
        c0 = rng.randint(1, 30)
        B0 = rng.randint(20, 100)
        N0 = a * B0 - q0 * c0
        if N0 == 0:
            continue
        k = rng.randint(1, 20)
        j1 = rng.randint(1, 20)
        j2 = rng.randint(1, 20)
        if j1 == j2:
            continue
        r0 = c0 + a * k
        q1 = q0 + a * j1
        q2 = q0 + a * j2
        b1 = B0 + c0 * j1 + q1 * k
        b2 = B0 + c0 * j2 + q2 * k
        E1 = a * b1 - q1 * r0 - N0
        E2 = a * b2 - q2 * r0 - N0
        assert E1 == E2 == 0
        Delta = j2 - j1
        assert q2 * b1 - q1 * b2 == N0 * Delta
        checks += 1
    return checks


def phase_checks() -> int:
    rng = random.Random(1736)
    checks = 0
    for _ in range(5000):
        a = rng.randint(1, 30)
        b1 = rng.randint(1, 100)
        b2 = rng.randint(1, 100)
        q1 = rng.randint(1, 80)
        q2 = rng.randint(1, 80)
        r = rng.randint(1, 80)
        N = rng.randint(1, 100)
        c1 = rng.randint(2, 30)
        c2 = rng.randint(2, 30)
        h1 = rng.randint(1, c1 - 1)
        h2 = rng.randint(1, c2 - 1)
        E1 = a * b1 - q1 * r - N
        E2 = a * b2 - q2 * r - N
        lhs = Fraction(h1 * E1, c1) - Fraction(h2 * E2, c2)
        rhs = (
            a * (Fraction(h1 * b1, c1) - Fraction(h2 * b2, c2))
            - r * (Fraction(h1 * q1, c1) - Fraction(h2 * q2, c2))
            - N * (Fraction(h1, c1) - Fraction(h2, c2))
        )
        assert lhs == rhs
        checks += 1
    return checks


def dual_congruence_checks() -> int:
    rng = random.Random(2736)
    checks = 0
    for _ in range(10000):
        c1 = rng.randint(3, 80)
        c2 = rng.randint(3, 80)
        q1 = rng.randint(2, 100)
        q2 = rng.randint(2, 100)
        if gcd(q1 * c2, c1) != 1 or gcd(q2 * c1, c2) != 1:
            continue
        h1 = rng.randrange(1, c1)
        h2 = rng.randrange(1, c2)
        if gcd(h1, c1) != 1 or gcd(h2, c2) != 1:
            continue
        m = rng.randint(-3, 3)
        nu = h1 * q1 * c2 - h2 * q2 * c1 + m * c1 * c2
        assert h1 % c1 == (nu * inv(q1 * c2, c1)) % c1
        assert h2 % c2 == (-nu * inv(q2 * c1, c2)) % c2
        checks += 1
    return checks


def near_resonance_count_checks() -> tuple[int, float]:
    # Favorable coprime circle-modulus sector.  The crude proven counting bound is
    # O(c1*c2*H/R + c1 + c2), with an absolute constant.  We verify a generous
    # finite constant on small examples only as a diagnostic.
    cases = 0
    max_ratio = 0.0
    for c1 in range(11, 32):
        for c2 in range(11, 32):
            R = min(c1, c2)
            H = 1
            for q1 in range(c1, c1 + 8):
                for q2 in range(c2, c2 + 8):
                    if gcd(q1, c1) != 1 or gcd(q2, c2) != 1:
                        continue
                    n = 0
                    for h1 in range(1, c1):
                        if gcd(h1, c1) != 1:
                            continue
                        x = Fraction((h1 * q1) % c1, c1)
                        for h2 in range(1, c2):
                            if gcd(h2, c2) != 1:
                                continue
                            y = Fraction((h2 * q2) % c2, c2)
                            d = x - y
                            # distance to nearest integer
                            dist = min(abs(d), abs(d - 1), abs(d + 1))
                            if dist <= Fraction(H, R):
                                n += 1
                    denom = c1 * c2 * H / R + c1 + c2
                    ratio = n / denom
                    max_ratio = max(max_ratio, ratio)
                    assert ratio < 4.0
                    cases += 1
    return cases, max_ratio


def exponent_checks() -> int:
    # Strict-M1 notation from G563:
    # sigma1=3 beta-3/2-eps, kappa=tau+3 beta-2-eps.
    # Therefore tau+sigma1 = 1/2+kappa, i.e. P*T1 = Q*K.
    vals = [
        (Fraction(23, 40), Fraction(7, 25), Fraction(1, 1000)),
        (Fraction(69, 120), Fraction(31, 120), Fraction(1, 2000)),
        (Fraction(7, 12) - Fraction(1, 1000), Fraction(1, 4), Fraction(1, 3000)),
    ]
    checks = 0
    for beta, tau, eps in vals:
        sigma = 3 * beta - Fraction(3, 2) - eps
        kappa = tau + 3 * beta - 2 - eps
        assert tau + sigma == Fraction(1, 2) + kappa
        # B exponent = Q*K exponent = 1/2+kappa = R*K at fixed-power scale.
        Bexp = Fraction(1, 2) + kappa
        assert Bexp == tau + sigma
        checks += 1
    # Pure scale identity for the square-root criticality ledger:
    # two beta square-root gains = B^{-1}; two q-row square-root gains = K^{-1};
    # common-r Poisson codimension = R^{-1}. Since B=R*K, total = B^{-2},
    # exactly the two-delta density and no extra K power.
    for R, K in [(101, 7), (1009, 31), (10007, 73)]:
        B = R * K
        assert B * B == B * R * K
        checks += 1
    return checks


if __name__ == '__main__':
    p = physical_checks()
    ph = phase_checks()
    dc = dual_congruence_checks()
    nr_cases, nr_max = near_resonance_count_checks()
    ex = exponent_checks()
    print('ALL G736 DIAGNOSTIC CHECKS PASSED')
    print('physical_two_delta_checks', p)
    print('two_circle_phase_checks', ph)
    print('dual_congruence_checks', dc)
    print('near_resonance_count_cases', nr_cases, 'max_ratio', f'{nr_max:.6f}')
    print('scale_exponent_checks', ex)
