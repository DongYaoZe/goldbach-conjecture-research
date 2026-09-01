from __future__ import annotations

import cmath
import math
from math import gcd


def primitive_root_prime_power(p: int, t: int) -> int:
    n = p ** t
    phi = (p - 1) * p ** (t - 1)
    fac = []
    x = phi
    d = 2
    while d * d <= x:
        if x % d == 0:
            fac.append(d)
            while x % d == 0:
                x //= d
        d += 1
    if x > 1:
        fac.append(x)
    for g in range(2, n):
        if gcd(g, n) != 1:
            continue
        if all(pow(g, phi // ell, n) != 1 for ell in fac):
            return g
    raise RuntimeError("no primitive root found")


def primitive_character_table(p: int, t: int) -> dict[int, complex]:
    n = p ** t
    phi = (p - 1) * p ** (t - 1)
    g = primitive_root_prime_power(p, t)
    table: dict[int, complex] = {}
    cur = 1
    for a in range(phi):
        table[cur] = cmath.exp(2j * math.pi * a / phi)
        cur = (cur * g) % n
    assert len(table) == phi
    return table


def R_prime_power_bruteforce(p: int, e: int, t: int, d: int) -> complex:
    q = p ** e
    if t == 0:
        vals = {a: 1.0 + 0.0j for a in range(1, q) if gcd(a, q) == 1}
        return sum(vals[r] * cmath.exp(-2j * math.pi * d * r / q) for r in vals) / q
    chars = primitive_character_table(p, t)
    mod = p ** t
    s = 0j
    for r in range(1, q):
        if gcd(r, q) == 1:
            s += chars[r % mod].conjugate() * cmath.exp(-2j * math.pi * d * r / q)
    return s / q


def vp(n: int, p: int) -> int:
    if n == 0:
        return 99
    n = abs(n)
    v = 0
    while n % p == 0:
        n //= p
        v += 1
    return v


def tau(n: int) -> int:
    n = abs(n)
    ans = 1
    d = 2
    while d * d <= n:
        if n % d == 0:
            e = 0
            while n % d == 0:
                n //= d
                e += 1
            ans *= e + 1
        d += 1
    if n > 1:
        ans *= 2
    return ans


def check_local_formulas() -> None:
    tol = 2e-9
    cases = 0
    for p in (3, 5):
        for e in (1, 2, 3):
            q = p ** e
            for t in range(0, e + 1):
                for d in range(1, min(5 * q, 350)):
                    z = R_prime_power_bruteforce(p, e, t, d)
                    lhs = abs(z) ** 2
                    v = vp(d, p)
                    if t == 0:
                        if v < e - 1:
                            expected = 0.0
                        elif v == e - 1:
                            expected = p ** -2
                        else:
                            expected = (1 - 1 / p) ** 2
                    else:
                        expected = p ** (-t) if v == e - t else 0.0
                    if abs(lhs - expected) > tol:
                        raise AssertionError((p, e, t, d, lhs, expected, z))
                    rhs = gcd(q, d) / q
                    if lhs > rhs + tol:
                        raise AssertionError(("gcd bound", p, e, t, d, lhs, rhs))
                    cases += 1
    print("local twisted-Ramanujan cases=", cases)


def check_q_bessel_arithmetic() -> None:
    # Verify the elementary dyadic divisor bound numerically on a representative range.
    worst_ratio = 0.0
    worst = None
    for Q in (8, 16, 32, 64, 128):
        for d in range(1, 2001):
            s = sum(gcd(q, d) / q for q in range(Q, 2 * Q))
            ratio = s / tau(d)
            if ratio > worst_ratio:
                worst_ratio = ratio
                worst = (Q, d, s, tau(d))
            # A deliberately loose absolute constant; theorem only needs O(tau(d)).
            if s > 4.0 * tau(d) + 1e-12:
                raise AssertionError(("dyadic gcd sum", Q, d, s, tau(d)))
    print("worst dyadic gcd/tau ratio=", worst_ratio, "at", worst)


def check_overlap_incidence() -> None:
    # If q=m f, m|d and m>=H, the active q multiplicity is O((Q/H+1) tau(d)).
    worst_ratio = 0.0
    worst = None
    for Q in (16, 32, 64, 128):
        for H in (1, 2, 4, 8, 16, 32, 64, 128):
            if H > 2 * Q:
                continue
            for d in range(1, 1001):
                active = set()
                for m in range(H, 2 * Q + 1):
                    if d % m != 0:
                        continue
                    lo = max(1, (Q + m - 1) // m)
                    hi = (2 * Q - 1) // m
                    for f in range(lo, hi + 1):
                        active.add(m * f)
                denom = (Q / H + 1.0) * tau(d)
                ratio = len(active) / denom
                if ratio > worst_ratio:
                    worst_ratio = ratio
                    worst = (Q, H, d, len(active), denom)
                if len(active) > 2.0 * denom + 1e-12:
                    raise AssertionError(("incidence", Q, H, d, len(active), denom))
    print("worst overlap incidence ratio=", worst_ratio, "at", worst)


if __name__ == "__main__":
    check_local_formulas()
    check_q_bessel_arithmetic()
    check_overlap_incidence()
    print("G837 CHECKER PASS")
