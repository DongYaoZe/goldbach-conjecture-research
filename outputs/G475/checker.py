from __future__ import annotations

import cmath
from fractions import Fraction
from math import gcd, pi


def mu(n: int) -> int:
    if n == 1:
        return 1
    m = n
    cnt = 0
    p = 2
    while p * p <= m:
        if m % p == 0:
            m //= p
            cnt += 1
            if m % p == 0:
                return 0
            while m % p == 0:
                m //= p
        p += 1
    if m > 1:
        cnt += 1
    return -1 if cnt & 1 else 1


def e(mod: int, x: int) -> complex:
    return cmath.exp(2j * pi * ((x % mod) / mod))


def inv(a: int, m: int) -> int:
    return pow(a % m, -1, m)


def kloosterman_prime(p: int, k: int, B: int) -> complex:
    return sum(e(p, k * x + B * inv(x, p)) for x in range(1, p))


def kloosterman_mod(c: int, k: int, B: int) -> complex:
    return sum(e(c, k * x + B * inv(x, c)) for x in range(1, c) if gcd(x, c) == 1)


def fval(d: int, p: int, q: int) -> complex:
    if gcd(d, p * q) != 1:
        return 0j
    # Deterministic non-smooth Möbius coefficient with a harmless bounded modulation.
    return mu(d) * (1.0 + 0.07 * ((d % 5) - 2))


def check_crt_and_completion() -> int:
    checks = 0
    for p, q in [(5, 7), (5, 11), (7, 11), (7, 13)]:
        C = p * q
        for A in range(1, min(C, 19)):
            if gcd(A, C) != 1:
                continue
            for d in range(1, min(3 * max(p, q), C)):
                if gcd(d, C) != 1:
                    continue
                lhs = e(C, A * inv(d, C))
                rhs = e(p, A * inv(q, p) * inv(d, p)) * e(q, A * inv(p, q) * inv(d, q))
                assert abs(lhs - rhs) < 1e-10, (p, q, A, d, lhs, rhs)
                checks += 1

            D0, D1 = 2, 3 * max(p, q) + 9
            direct = 0j
            for d in range(D0, D1):
                fv = fval(d, p, q)
                if fv:
                    direct += fv * e(C, A * inv(d, C))

            # Complete only the q-reciprocal factor.
            one = 0j
            Bq = (A * inv(p, q)) % q
            Bp = (A * inv(q, p)) % p
            for k in range(q):
                Kq = kloosterman_prime(q, k, Bq)
                inner = 0j
                for d in range(D0, D1):
                    fv = fval(d, p, q)
                    if fv:
                        inner += fv * e(p, Bp * inv(d, p)) * e(q, -k * d)
                one += Kq * inner / q
            assert abs(direct - one) < 1e-9, (p, q, A, direct, one)
            checks += 1

            # Complete p afterwards.
            two = 0j
            for j in range(p):
                Kp = kloosterman_prime(p, j, Bp)
                for k in range(q):
                    Kq = kloosterman_prime(q, k, Bq)
                    F = 0j
                    for d in range(D0, D1):
                        fv = fval(d, p, q)
                        if fv:
                            F += fv * e(p, -j * d) * e(q, -k * d)
                    two += Kp * Kq * F / C
            assert abs(direct - two) < 1e-8, (p, q, A, direct, two)
            checks += 1

            # Direct full product-modulus completion.
            full = 0j
            for r in range(C):
                K = kloosterman_mod(C, r, A)
                F = 0j
                for d in range(D0, D1):
                    fv = fval(d, p, q)
                    if fv:
                        F += fv * e(C, -r * d)
                full += K * F / C
            assert abs(direct - full) < 1e-8, (p, q, A, direct, full)
            assert abs(two - full) < 1e-8
            checks += 1
    return checks


def check_progression_energy() -> int:
    checks = 0
    for p, q in [(7, 11), (11, 13), (13, 17)]:
        for A in [1, 2, 3, 5]:
            if gcd(A, p * q) != 1:
                continue
            D0, D1 = 20, 20 + 4 * q
            Bp = A * inv(q, p) % p
            R = {}
            for b in range(1, q):
                s = 0j
                for d in range(D0, D1):
                    if d % q == b and gcd(d, p * q) == 1:
                        s += mu(d) * e(p, Bp * inv(d, p))
                R[b] = s
            lhs = sum(abs(v) ** 2 for v in R.values())

            rhs = 0j
            for d1 in range(D0, D1):
                if gcd(d1, p * q) != 1:
                    continue
                for d2 in range(D0, D1):
                    if gcd(d2, p * q) != 1 or (d2 - d1) % q:
                        continue
                    r = (d2 - d1) // q
                    # Bp*(1/d1-1/d2) = A*r/(d1*d2) mod p.
                    phase1 = e(p, Bp * (inv(d1, p) - inv(d2, p)))
                    phase2 = e(p, A * r * inv((d1 * d2) % p, p))
                    assert abs(phase1 - phase2) < 1e-10, (p, q, A, d1, d2, r)
                    rhs += mu(d1) * mu(d2) * phase2
                    checks += 1
            assert abs(lhs - rhs.real) < 1e-8 and abs(rhs.imag) < 1e-8, (p, q, A, lhs, rhs)
    return checks


def check_exponents() -> None:
    b0, b1 = Fraction(4, 7), Fraction(7, 12)
    theta0 = (1 - b0) / b0
    theta1 = (1 - b1) / b1
    assert theta0 == Fraction(3, 4)
    assert theta1 == Fraction(5, 7)

    # H/sqrt(L) = N^{(5 beta - 3)/4}; negative throughout the strip.
    delta0 = (3 - 5 * b0) / 4
    delta1 = (3 - 5 * b1) / 4
    assert delta0 == Fraction(1, 28)
    assert delta1 == Fraction(1, 48)
    assert delta0 > 0 and delta1 > 0

    # First single-zero family saving P/Q = N^{-(1-beta)/2}.
    z1_min = (1 - b1) / 2
    assert z1_min == Fraction(5, 24)

    # In the fully completed tensor, one zero + one nonzero saves N^{1/2-3 beta/4}.
    z2_min = Fraction(1, 2) - 3 * b1 / 4
    assert z2_min == Fraction(1, 16)

    # Full nonzero/nonzero Weil+Parseval misses by H^{3/2}.
    miss0 = Fraction(3, 2) * (b0 - Fraction(1, 2))
    miss1 = Fraction(3, 2) * (b1 - Fraction(1, 2))
    assert miss0 == Fraction(3, 28)
    assert miss1 == Fraction(1, 8)

    print('theta L relative to P:', theta1, 'to', theta0)
    print('diagonal-energy closure margin:', delta1, 'to', delta0)
    print('single-zero minimum saving:', z1_min)
    print('one-zero tensor minimum saving:', z2_min)
    print('full dual nonzero miss exponent:', miss0, 'to', miss1)


if __name__ == '__main__':
    c1 = check_crt_and_completion()
    c2 = check_progression_energy()
    check_exponents()
    print('CRT/completion checks:', c1)
    print('progression-energy term checks:', c2)
    print('all checks: OK')
