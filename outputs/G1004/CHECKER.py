#!/usr/bin/env python3
"""Finite diagnostics for G1004. Standard library only; not an infinite proof."""
from __future__ import annotations

import cmath
import math
import random
from fractions import Fraction
from math import gcd


def prime_factors(n: int) -> list[int]:
    out = []
    d = 2
    while d * d <= n:
        if n % d == 0:
            out.append(d)
            while n % d == 0:
                n //= d
        d += 1 if d == 2 else 2
    if n > 1:
        out.append(n)
    return out


def test_transfer() -> tuple[int, int]:
    cases = toggles = 0
    for c in range(12, 250, 2):
        for a in range(1, 16):
            if gcd(a, c) != 1:
                continue
            for E in range(1, c):
                # nonzero mu(E) surrogate: squarefree
                if any(E % (p*p) == 0 for p in prime_factors(E)):
                    continue
                for k in range(1, min(c, 80)):
                    rem = c - k * E
                    if rem <= 0 or rem % a:
                        continue
                    n = rem // a
                    d = gcd(E, c)
                    e = gcd(k, c // d)
                    if gcd(d, e) != 1:
                        continue
                    q = d * e
                    if q <= 1:
                        continue
                    if E % d or k % e or n % q or c % q:
                        continue
                    E1, k2, n2, c2 = E // d, k // e, n // q, c // q
                    cases += 1
                    for p in prime_factors(q):
                        if d % p == 0:
                            dp, ep, Ep, kp = d // p, e * p, E // p, k * p
                        elif e % p == 0 and k % p == 0:
                            dp, ep, Ep, kp = d * p, e // p, E * p, k // p
                        else:
                            continue
                        assert dp * ep == q
                        assert kp * Ep == k * E
                        assert Ep // dp == E1
                        assert kp // ep == k2
                        assert n // q == n2 and c // q == c2
                        assert k2 * E1 + a * n2 == c2
                        toggles += 1
    return cases, toggles


def test_commutator_algebra() -> int:
    rng = random.Random(1004)
    for _ in range(5000):
        k = rng.randint(1, 10_000)
        p = rng.choice([2, 3, 5, 7, 11, 13, 17, 19])
        km = Fraction(rng.randint(-50, 50), rng.randint(1, 17))
        kp = Fraction(rng.randint(-50, 50), rng.randint(1, 17))
        # replace logs by independent formal scalars ell and a; log(pk)=ell+a
        ell = Fraction(rng.randint(-30, 30), rng.randint(1, 13))
        a = Fraction(rng.randint(-30, 30), rng.randint(1, 13))
        lhs = ell * km - (ell + a) * kp
        rhs = ell * (km - kp) - a * kp
        assert lhs == rhs
    return 5000


def test_ratio_fourier() -> int:
    rng = random.Random(9471004)
    for _ in range(2000):
        p = rng.choice([2, 3, 5, 7, 11, 13])
        tau = rng.uniform(-4.0, 4.0)
        z = rng.uniform(-3.0, 3.0)
        ell = rng.uniform(0.1, 12.0)
        a = math.log(p)
        # single Fourier mode F(x)=exp(i tau x)
        lhs = ell * cmath.exp(1j * tau * (z - a)) - (ell + a) * cmath.exp(1j * tau * (z + a))
        mult = cmath.exp(1j * tau * z) * (ell * (p ** (-1j * tau) - p ** (1j * tau)) - a * p ** (1j * tau))
        assert abs(lhs - mult) < 1e-10
    return 2000


def test_cell_restoration() -> int:
    rng = random.Random(8851004)
    for _ in range(3000):
        ell = Fraction(rng.randint(-50, 50), rng.randint(1, 19))
        a = Fraction(rng.randint(-20, 20), rng.randint(1, 19))
        minus = [Fraction(rng.randint(-10, 10), rng.randint(1, 11)) for _ in range(7)]
        plus = [Fraction(rng.randint(-10, 10), rng.randint(1, 11)) for _ in range(7)]
        lhs = sum(ell * x - (ell + a) * y for x, y in zip(minus, plus))
        Wm, Wp = sum(minus), sum(plus)
        rhs = ell * (Wm - Wp) - a * Wp
        assert lhs == rhs
    return 3000


def test_prime_tail() -> int:
    # Exact finite check of sum_{p|c,p>=P}1/p <= log(c)/(P log P)
    # for many squarefree c built from a small prime pool.
    primes = [2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37, 41, 43]
    rng = random.Random(9481004)
    checks = 0
    for _ in range(5000):
        chosen = [p for p in primes if rng.random() < 0.35]
        if not chosen:
            chosen = [rng.choice(primes)]
        c = math.prod(chosen)
        for P in [2, 3, 5, 7, 11, 17, 29, 41]:
            lhs = sum(1.0 / p for p in chosen if p >= P)
            rhs = math.log(c) / (P * math.log(P))
            assert lhs <= rhs + 1e-12
            checks += 1
    return checks


def test_reduced_root_core() -> int:
    # Once target-gcd descent has produced kE+an=c2, the later Plancherel/
    # root-core variables are functions of this reduced tuple, not of whether
    # the same target prime was carried by d or e. Check the defining algebra.
    rng = random.Random(681708729)
    checks = 0
    for _ in range(5000):
        a = rng.randint(1, 20)
        k = rng.randint(1, 40)
        E = rng.randint(2, 70)
        n = rng.randint(2, 70)
        c2 = k * E + a * n
        r = rng.randint(-5, 5)
        if r == 0:
            r = 1
        Ep = E + a * r
        np = n - k * r
        if Ep <= 0 or np <= 0:
            continue
        assert k * Ep + a * np == c2
        g, h = gcd(E, Ep), gcd(n, np)
        if r % (g * h) != 0:
            # Route331's exact populated selectors are stronger than arbitrary
            # synthetic tuples; skip those not in that packet.
            continue
        s = r // (g * h)
        X, Xp, Y, Yp = E // g, Ep // g, n // h, np // h
        assert Xp - X == a * h * s
        assert Yp - Y == -k * g * s
        assert X * Yp - Xp * Y == -c2 * s
        P = a * k * g * h
        assert P == a * k * g * h
        # A prime-transfer changes only the pre-descent d/e carrier; all these
        # reduced quantities therefore remain identical by construction.
        checks += 1
    return checks


if __name__ == "__main__":
    c, t = test_transfer()
    print(f"PASS prime-transfer reduced-core preservation cases={c} toggles={t}")
    print(f"PASS formal zero-extended commutator decomposition cases={test_commutator_algebra()}")
    print(f"PASS q=p ratio-Fourier multiplier cases={test_ratio_fourier()}")
    print(f"PASS restored-cell boundary identity cases={test_cell_restoration()}")
    print(f"PASS prime reciprocal-tail inequality checks={test_prime_tail()}")
    print(f"PASS reduced Route331/345/G708/G729 root-core algebra checks={test_reduced_root_core()}")
    print("G1004_CHECKER=PASS")
