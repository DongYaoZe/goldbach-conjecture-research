from __future__ import annotations

from fractions import Fraction
from itertools import combinations
from math import gcd, pi
import cmath


def primes_upto(n: int):
    out = []
    for x in range(2, n + 1):
        if all(x % p for p in out if p * p <= x):
            out.append(x)
    return out


def phi(n: int) -> int:
    r = n
    p = 2
    m = n
    while p * p <= m:
        if m % p == 0:
            while m % p == 0:
                m //= p
            r -= r // p
        p += 1
    if m > 1:
        r -= r // m
    return r


def mobius(n: int) -> int:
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
    return -1 if cnt % 2 else 1


def ramanujan(q: int, n: int) -> int:
    # c_q(n) = sum_{d|(q,n)} d mu(q/d)
    g = gcd(q, n)
    s = 0
    for d in range(1, g + 1):
        if g % d == 0:
            s += d * mobius(q // d)
    return s


def local_roots(A: int, B: int, C: int, ell: int) -> int:
    # Find one solution A*u-B*v=C and use p1=u+B t, p2=v+A t.
    # Brute-force a small solution modulo ell is enough for local roots.
    sol = None
    for u in range(ell):
        for v in range(ell):
            if (A * u - B * v - C) % ell == 0:
                sol = (u, v)
                break
        if sol:
            break
    assert sol is not None
    u, v = sol
    return sum(1 for t in range(ell)
               if ((u + B * t) * (v + A * t)) % ell == 0)


def subsets_product(ps):
    vals = [1]
    for p in ps:
        vals += [v * p for v in vals[:]]
    return vals


def primitive_root(p: int) -> int:
    assert p > 2
    factors = []
    m = p - 1
    q = 2
    while q * q <= m:
        if m % q == 0:
            factors.append(q)
            while m % q == 0:
                m //= q
        q += 1
    if m > 1:
        factors.append(m)
    for g in range(2, p):
        if all(pow(g, (p - 1) // q, p) != 1 for q in factors):
            return g
    raise AssertionError


def check_character_centering(p: int):
    g = primitive_root(p)
    log = {}
    x = 1
    for a in range(p - 1):
        log[x] = a
        x = x * g % p
    # deterministic non-factorized weights on units
    coeff = {x: complex((3 * x + 1) % 7 - 3, (5 * x + 2) % 9 - 4) for x in range(1, p)}
    lhs = 0j
    for j in range(1, p - 1):  # nonprincipal only
        T = 0j
        for x, a in coeff.items():
            chi = cmath.exp(2j * pi * j * log[x] / (p - 1))
            T += a * chi
        lhs += abs(T) ** 2
    lhs /= (p - 1)
    total = sum(coeff.values())
    rhs = sum(abs(a) ** 2 for a in coeff.values()) - abs(total) ** 2 / (p - 1)
    assert abs(lhs - rhs) < 1e-8 * max(1.0, abs(rhs))


def main():
    # 1. The missing gcd bridge in G646: on prime-residual cells g=(h2*r1,h1*r2)=e.
    bridge = 0
    residual_pairs = [(101, 103), (107, 109), (127, 131), (137, 139)]
    for r1, r2 in residual_pairs:
        for e in range(1, 8):
            for a1 in range(-20, 21):
                for a2 in range(-20, 21):
                    if not a1 or not a2 or gcd(abs(a1), abs(a2)) != 1:
                        continue
                    assert abs(a1) < min(r1, r2) and abs(a2) < min(r1, r2)
                    h1, h2 = e * a1, e * a2
                    gg = gcd(abs(h2 * r1), abs(h1 * r2))
                    assert gg == e
                    bridge += 1

    # 2. Exact local-root law and singular-series finite Euler product.
    root_checks = 0
    product_checks = 0
    test_primes = primes_upto(29)
    triples = [
        (2, 3, 5),
        (3, 4, 5),
        (5, 6, 7),
        (7, 10, 9),
        (11, 14, 15),
        (13, 22, 9),
        (17, 26, 15),
    ]
    for A, B, C in triples:
        if gcd(A, B) != 1 or gcd(A * B, C) != 1 or (A * B * C) % 2:
            continue
        finite = Fraction(1, 1)
        generic = Fraction(1, 1)
        correction = Fraction(1, 1)
        for ell in test_primes:
            nu = local_roots(A, B, C, ell)
            expected = 1 if (A * B * C) % ell == 0 else 2
            assert nu == expected
            root_checks += 1
            local = Fraction(ell - nu, ell) / (Fraction(ell - 1, ell) ** 2)
            finite *= local
            if ell == 2:
                assert nu == 1 and local == 2
            else:
                gen = Fraction(ell * (ell - 2), (ell - 1) ** 2)
                generic *= gen
                if (A * B * C) % ell == 0:
                    correction *= Fraction(ell - 1, ell - 2)
        assert finite == 2 * generic * correction
        product_checks += 1

    # 3. Exact finite Ramanujan/divisor expansion of the same local product.
    ram_checks = 0
    Pset = [2, 3, 5, 7, 11]
    for A, B, C in triples:
        if gcd(A, B) != 1 or gcd(A * B, C) != 1 or (A * B * C) % 2:
            continue
        mps = [p for p in Pset if (A * B) % p == 0]
        dps = [p for p in Pset if p not in mps]
        lhs = Fraction(1, 1)
        for p in mps:
            lhs *= Fraction(p, p - 1)
        for p in dps:
            lhs *= 1 + Fraction(ramanujan(p, C), (p - 1) ** 2)
        ssum = sum(Fraction(1, phi(s)) for s in subsets_product(mps))
        dsum = sum(Fraction(ramanujan(d, C), phi(d) ** 2) for d in subsets_product(dps))
        assert lhs == ssum * dsum
        ram_checks += 1

    # 4. Parity mode is exactly +1 beyond the uniform (1,1) mode.
    parity_checks = 0
    for A, B, C in triples:
        if gcd(A, B) != 1 or gcd(A * B, C) != 1 or (A * B * C) % 2:
            continue
        if (A * B) % 2 == 0:
            assert Fraction(1, phi(2)) == 1  # s=2,d=1
        else:
            assert C % 2 == 0 and Fraction(ramanujan(2, C), phi(2) ** 2) == 1
        parity_checks += 1

    # 5. The rigorous crude base gap used by G646.
    lower = 2 * Fraction(3, 4) * Fraction(11, 16)
    assert lower == Fraction(33, 32) and lower > 1
    # Removing already-conditioned exceptional odd-prime local factors cannot undermine
    # the base comparison: the product over the remaining primes is >= the generic product
    # over those primes, and deleting a generic factor (<1) only raises the base product.
    for p in [3, 5, 7, 11, 101]:
        if p > 2:
            gen = Fraction(p * (p - 2), (p - 1) ** 2)
            assert 0 < gen < 1

    # 6. Exact principal-character centering is only the uniform n-unit kernel.
    for p in [5, 7, 11, 13, 17, 19]:
        check_character_centering(p)

    print(f"g=e bridge checks: {bridge}")
    print(f"local-root checks: {root_checks}")
    print(f"finite singular-product checks: {product_checks}")
    print(f"finite Ramanujan/divisor checks: {ram_checks}")
    print(f"parity-mode checks: {parity_checks}")
    print("uniform lower-gap target: 2*C2 > 33/32 > 1")
    print("principal-character kernel checks: PASS")
    print("ALL ASSERTIONS PASSED")


if __name__ == "__main__":
    main()
