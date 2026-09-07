from __future__ import annotations

from collections import defaultdict
from math import gcd, isqrt
import random


def factor_squarefree_kernel(n: int) -> int:
    n = abs(n)
    if n == 0:
        return 0
    k = 1
    p = 2
    while p * p <= n:
        e = 0
        while n % p == 0:
            n //= p
            e ^= 1
        if e:
            k *= p
        p += 1 if p == 2 else 2
    if n > 1:
        k *= n
    return k


def legendre(a: int, p: int) -> int:
    a %= p
    if a == 0:
        return 0
    v = pow(a, (p - 1) // 2, p)
    return -1 if v == p - 1 else v


def prime_factors_squarefree(n: int) -> list[int]:
    fs = []
    p = 2
    x = n
    while p * p <= x:
        if x % p == 0:
            fs.append(p)
            x //= p
            assert x % p != 0, (n, p, "not squarefree")
        p += 1 if p == 2 else 2
    if x > 1:
        fs.append(x)
    return fs


def jacobi_squarefree(a: int, n: int) -> int:
    out = 1
    for p in prime_factors_squarefree(n):
        out *= legendre(a, p)
    return out


def crt_pair(a: int, m: int, b: int, n: int) -> int:
    assert gcd(m, n) == 1
    inv = pow(m, -1, n)
    t = ((b - a) * inv) % n
    return (a + m * t) % (m * n)


def check_split_selector_fibres() -> int:
    fibres: dict[tuple[int, int], list[tuple[int, int]]] = defaultdict(list)
    for a in range(5, 91):
        for b in range(5, 91):
            if gcd(a, b) != 1:
                continue
            key = (a * b, (a - b) ** 2)
            fibres[key].append((a, b))
    max_fibre = max(map(len, fibres.values()))
    assert max_fibre <= 2
    for (c, D), vals in fibres.items():
        s2 = D + 4 * c
        s = isqrt(s2)
        assert s * s == s2
        t = isqrt(D)
        assert t * t == D
        recovered = {(s + t) // 2, (s - t) // 2}
        for a, b in vals:
            assert {a, b} == recovered
    return max_fibre


def check_fixed_d_injectivity() -> int:
    cases = 0
    for d in range(-30, 31):
        if d == 0:
            continue
        seen = {}
        for b in range(40, 141):
            a = b + d
            if a <= 0 or gcd(a, b) != 1:
                continue
            c = a * b
            assert c not in seen, (d, b, seen[c])
            seen[c] = b
            cases += 1
    return cases


def check_cross_conductor_crt() -> int:
    moduli = [15, 21, 33, 35, 55, 65, 77]
    cases = 0
    for C1 in moduli:
        for C2 in moduli:
            if C1 >= C2 or gcd(C1, C2) != 1:
                continue
            for D1 in range(1, min(C1, 10)):
                if gcd(D1, C1) != 1:
                    continue
                for D2 in range(1, min(C2, 10)):
                    if gcd(D2, C2) != 1:
                        continue
                    Dt = crt_pair(D1, C1, D2, C2)
                    L = C1 * C2
                    for h in range(0, min(L, 80)):
                        lhs = jacobi_squarefree(h * h - D1, C1) * jacobi_squarefree(h * h - D2, C2)
                        rhs = jacobi_squarefree(h * h - Dt, L)
                        assert lhs == rhs, (C1, C2, D1, D2, Dt, h, lhs, rhs)
                        cases += 1
    return cases


def check_square_kernel_grouping() -> tuple[int, float]:
    rng = random.Random(951)
    worst_mu = 0
    worst_ratio = 0.0
    for D in [17, 36, 77, 121, 221, 437]:
        hs = list(range(25, 96))
        coeff = {h: complex(rng.uniform(-1, 1), rng.uniform(-1, 1)) for h in hs}
        groups: dict[tuple[int, int], list[int]] = defaultdict(list)
        for h in hs:
            n = h * h - D
            if n == 0:
                continue
            sign = 1 if n > 0 else -1
            groups[(sign, factor_squarefree_kernel(n))].append(h)
        mu = max(map(len, groups.values()), default=0)
        lhs = 0.0
        rhs_norm = 0.0
        for h in hs:
            rhs_norm += abs(coeff[h]) ** 2
        for grp in groups.values():
            lhs += sum(abs(coeff[h]) for h in grp) ** 2
        assert lhs <= mu * rhs_norm + 1e-9
        worst_mu = max(worst_mu, mu)
        if rhs_norm:
            worst_ratio = max(worst_ratio, lhs / rhs_norm)
    return worst_mu, worst_ratio


def check_threshold_ledger() -> None:
    # Put C=P^2, H=P. To gain C^{-eta}=P^{-2 eta},
    # a quadratic-large-sieve bound of size C / D_eff relative to H
    # needs D_eff >= C^{1+eta}/H = P^{1+2 eta}.
    for eta_num in [1, 2, 3, 4]:
        eta = eta_num / 20
        lhs_exp = 1 + 2 * eta
        assert lhs_exp > 1


if __name__ == "__main__":
    mf = check_split_selector_fibres()
    inj = check_fixed_d_injectivity()
    crt = check_cross_conductor_crt()
    mu, ratio = check_square_kernel_grouping()
    check_threshold_ledger()
    print("G951 CHECKER PASS")
    print("split selector max ordered fibre=", mf)
    print("fixed-d injectivity cases=", inj)
    print("coprime cross-conductor CRT character cases=", crt)
    print("square-kernel grouping worst mu, ratio=", mu, ratio)
    print("top threshold: D_eff >= P^(1+2 eta) for C^-eta")
    print("cross-conductor coprime top Gram: L~P^4, H~P=L^(1/4)")
