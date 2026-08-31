from __future__ import annotations

import math
from math import gcd


def factor(n: int):
    out = []
    p = 2
    while p * p <= n:
        if n % p == 0:
            e = 0
            while n % p == 0:
                n //= p
                e += 1
            out.append((p, e))
        p += 1 if p == 2 else 2
    if n > 1:
        out.append((n, 1))
    return out


def mu(n: int) -> int:
    s = 0
    for _, e in factor(n):
        if e > 1:
            return 0
        s += 1
    return -1 if s % 2 else 1


def Lambda(n: int) -> float:
    fs = factor(n)
    if len(fs) == 1:
        p, _ = fs[0]
        return math.log(p)
    return 0.0


def divisors(n: int):
    ds = [1]
    for p, e in factor(n):
        ds = [d * p**j for d in ds for j in range(e + 1)]
    return sorted(ds)


def F(m: int, z: float) -> float:
    # A nontrivial smooth-ish diagnostic profile; exact identity only needs values.
    return math.exp(-0.3 * (z - 0.17) ** 2) * (1.0 + 0.07 * math.sin(math.log(m + 2.0)))


def check_integrated_reindex(limit: int = 220):
    err = 0.0
    count = 0
    for m in range(2, limit + 1):
        lhs = 0.0
        for a in divisors(m):
            b = m // a
            la = Lambda(a)
            if la == 0.0:
                continue
            for r in divisors(b):
                lhs += la * mu(r) * F(m, math.log(m / (r * r)))
        rhs = 0.0
        for r in divisors(m):
            rhs += mu(r) * math.log(m / r) * F(m, math.log(m / (r * r)))
        err = max(err, abs(lhs - rhs))
        count += 1
    assert err < 1e-10, err
    return count, err


def check_h1_balanced_localizer(limit: int = 500):
    # At z=log m, the inverse ratio coordinates are E=1,k=m.
    # Any hard E-cell E/E0 in [1/2,2] with E0>=4 kills this point exactly.
    count = 0
    for m in range(2, limit + 1):
        z = math.log(m)
        E = math.sqrt(m) * math.exp(-z / 2.0)
        k = math.sqrt(m) * math.exp(z / 2.0)
        assert abs(E - 1.0) < 1e-12
        assert abs(k - m) < 1e-9
        for E0 in (4.0, 8.0, 16.0, 32.0):
            assert not (0.5 <= E / E0 <= 2.0)
            count += 1
    return count


def check_target_gcd_descent(bound: int = 80):
    count = 0
    for a in range(1, 13):
        for k in range(1, 20):
            for E in range(1, bound + 1):
                if mu(E) == 0:
                    continue
                for n in range(1, bound + 1):
                    if mu(n) == 0:
                        continue
                    c = k * E + a * n
                    if gcd(a, c) != 1:
                        continue
                    d = gcd(E, c)
                    assert n % d == 0
                    E1, n1, c1 = E // d, n // d, c // d
                    assert k * E1 + a * n1 == c1
                    assert gcd(d, E1 * n1) == 1
                    assert gcd(E1, c1) == 1
                    assert gcd(a, k) == 1
                    e = gcd(k, c1)
                    assert n1 % e == 0
                    assert mu(e) != 0
                    assert gcd(d, e) == 1
                    k2, n2, c2 = k // e, n1 // e, c1 // e
                    assert k2 * E1 + a * n2 == c2
                    assert gcd(E1, c2) == 1
                    assert gcd(k2, c2) == 1
                    assert gcd(a, c2) == 1
                    assert gcd(a, k2) == 1
                    assert gcd(d * e, E1 * n2) == 1
                    assert mu(E) * mu(n) == mu(e) * mu(E1) * mu(n2)
                    count += 1
    return count


def check_affine_ratio_spacing():
    # Diagnostic of |Delta log(k/E)| ~ |r|/H on a dyadic fiber.
    checks = 0
    worst_lo = 1e9
    worst_hi = 0.0
    for a in (1, 2, 3, 5, 7):
        E0 = 10000
        H = E0 / a
        k = 137
        for t in range(0, int(H // 4), max(1, int(H // 100))):
            E = E0 + a * t
            for r in (1, 2, 5, 11, 23):
                Ep = E + a * r
                dz = abs(math.log(k / Ep) - math.log(k / E))
                scaled = dz * H / r
                worst_lo = min(worst_lo, scaled)
                worst_hi = max(worst_hi, scaled)
                checks += 1
    assert 0.5 < worst_lo < 2.0
    assert 0.5 < worst_hi < 2.0
    return checks, worst_lo, worst_hi


if __name__ == '__main__':
    n1, err = check_integrated_reindex()
    n2 = check_h1_balanced_localizer()
    n3 = check_target_gcd_descent()
    n4, lo, hi = check_affine_ratio_spacing()
    print(f'PASS integrated Lambda_tau*h_tau reindex cases={n1} maxerr={err:.3e}')
    print(f'PASS balanced h_tau(1) localization exclusions={n2}')
    print(f'PASS target-gcd descent tuples={n3}')
    print(f'PASS affine ratio spacing checks={n4} scaled_range=[{lo:.3f},{hi:.3f}]')
