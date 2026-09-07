from __future__ import annotations

import math
import random
from itertools import product


def divisors(n: int) -> list[int]:
    out = []
    for d in range(1, int(math.isqrt(n)) + 1):
        if n % d == 0:
            out.append(d)
            if d * d != n:
                out.append(n // d)
    return sorted(out)


def d_k(n: int, k: int) -> int:
    x = n
    ans = 1
    p = 2
    while p * p <= x:
        if x % p == 0:
            a = 0
            while x % p == 0:
                x //= p
                a += 1
            ans *= math.comb(a + k - 1, k - 1)
        p += 1
    if x > 1:
        ans *= k
    return ans


def restricted_triples(z: int, H: int) -> int:
    c = 0
    for h in divisors(z):
        if h >= H:
            continue
        w = z // h
        for v in divisors(w):
            n = w // v
            if h * v * n == z:
                c += 1
    return c


def check_prime_power_inequality() -> int:
    checks = 0
    for a in range(0, 3000):
        lhs = math.comb(a + 2, 2) ** 2
        rhs = math.comb(a + 8, 8)
        assert lhs <= rhs, (a, lhs, rhs)
        if a >= 0:
            num = (a + 9) * (a + 1)
            den = (a + 3) ** 2
            assert num >= den
        checks += 1
    return checks


def check_second_moment() -> tuple[int, int]:
    cases = 0
    points = 0
    for Z in (25, 50, 100, 180, 300):
        for H in (2, 4, 8, 16, 40):
            vals = [restricted_triples(z, H) for z in range(1, Z + 1)]
            for z, d in enumerate(vals, 1):
                assert d <= d_k(z, 3)
                assert d * d <= d_k(z, 9)
                points += 1
            lhs = sum(d * d for d in vals)
            rhs = sum(d_k(z, 9) for z in range(1, Z + 1))
            coarse = Z * (1.0 + math.log(Z)) ** 8
            assert lhs <= rhs + 1e-12
            assert rhs <= coarse + 1e-9, (Z, H, rhs, coarse)
            for T in (1, 2, 3, 5, 10):
                tail = sum(d for d in vals if d > T)
                assert tail <= sum(d * d for d in vals) / T + 1e-12
            cases += 1
    return cases, points


def squarefree_product(primes: list[int], mask: int) -> int:
    x = 1
    for i, p in enumerate(primes):
        if mask >> i & 1:
            x *= p
    return x


def check_fb_to_m_bijection() -> int:
    rng = random.Random(941)
    pool = [2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31]
    trials = 0
    for _ in range(1000):
        rng.shuffle(pool)
        nt = rng.randrange(0, 5)
        na = rng.randrange(0, 5)
        Tpr = sorted(pool[:nt])
        Apr = sorted(pool[nt:nt + na])
        assert set(Tpr).isdisjoint(Apr)
        T = math.prod(Tpr)
        A1 = math.prod(Apr)
        H0 = rng.randrange(1, 40)
        H = rng.randrange(2, 1000)

        pairs = []
        for mt in range(1 << len(Tpr)):
            f = squarefree_product(Tpr, mt)
            for ma in range(1 << len(Apr)):
                b = squarefree_product(Apr, ma)
                if H0 * f * b < H:
                    pairs.append((f, b, f * b))

        mvals = []
        union = T * A1
        for m in divisors(union):
            if H0 * m < H:
                f = math.gcd(m, T)
                b = math.gcd(m, A1)
                assert f * b == m
                assert f in divisors(T)
                assert b in divisors(A1)
                mvals.append((f, b, m))

        assert sorted(pairs) == sorted(mvals)
        if H0 >= H:
            assert not pairs
        trials += 1
    return trials


def check_synthetic_state_bound() -> int:
    rng = random.Random(1941)
    trials = 0
    for _ in range(500):
        # Disjoint optional prime sets and a forced H0.
        Tpr = rng.sample([2, 3, 5, 7, 11], rng.randrange(0, 4))
        remaining = [p for p in [13, 17, 19, 23, 29] if p not in Tpr]
        Apr = rng.sample(remaining, rng.randrange(0, 4))
        T = math.prod(Tpr)
        A1 = math.prod(Apr)
        H0 = rng.randrange(1, 20)
        H = rng.randrange(5, 500)
        z = rng.randrange(1, 1500)

        nonzero_m = []
        raw = 0
        for m in divisors(T * A1):
            h = H0 * m
            if h >= H or z % h:
                continue
            w = z // h
            # Synthetic physical amplitude is declared nonzero exactly when
            # at least one positive v*n factorization exists; every w>=1 has one.
            vcount = len(divisors(w))
            if vcount:
                nonzero_m.append(m)
                raw += vcount
        assert len(nonzero_m) <= raw
        trials += 1
    return trials


def main() -> None:
    pp = check_prime_power_inequality()
    cases, points = check_second_moment()
    bij = check_fb_to_m_bijection()
    syn = check_synthetic_state_bound()
    print(f"prime-power d3^2<=d9 checks: {pp}")
    print(f"second-moment cases: {cases}; point checks: {points}")
    print(f"(f,b)<->m bijection trials: {bij}")
    print(f"synthetic nonzero-m <= raw-state trials: {syn}")
    print("G941 CHECK PASS")


if __name__ == "__main__":
    main()
