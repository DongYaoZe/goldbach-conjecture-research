from __future__ import annotations

import math
from fractions import Fraction


def divisors(n: int) -> list[int]:
    out = []
    r = int(math.isqrt(n))
    for d in range(1, r + 1):
        if n % d == 0:
            out.append(d)
            if d * d != n:
                out.append(n // d)
    return sorted(out)


def prime_factors_distinct(n: int) -> list[int]:
    out = []
    p = 2
    while p * p <= n:
        if n % p == 0:
            out.append(p)
            while n % p == 0:
                n //= p
        p += 1
    if n > 1:
        out.append(n)
    return out


def mobius(n: int) -> int:
    if n == 1:
        return 1
    sign = 1
    p = 2
    while p * p <= n:
        if n % p == 0:
            n //= p
            sign = -sign
            if n % p == 0:
                return 0
            while n % p == 0:
                n //= p
        p += 1
    if n > 1:
        sign = -sign
    return sign


def kappa(n: int) -> int:
    return sum(mobius(d) * mobius(n // d) for d in divisors(n))


def von_mangoldt(n: int) -> float:
    ps = prime_factors_distinct(n)
    if len(ps) != 1:
        return 0.0
    p = ps[0]
    m = n
    while m % p == 0:
        m //= p
    return math.log(p) if m == 1 else 0.0


def canonical_split(u: int) -> tuple[int, int]:
    """One explicit deterministic version of G356.A for squarefree u."""
    ps = prime_factors_distinct(u)
    lo = u ** (1.0 / 3.0)
    hi = math.sqrt(u)
    candidates = [p for p in ps if p + 1e-12 >= lo and p < hi - 1e-12]
    if candidates:
        d = min(candidates)
        return d, u // d
    d = 1
    for p in sorted(ps):
        d *= p
        if d + 1e-12 >= lo:
            return d, u // d
    raise AssertionError("canonical split failed")


def check_log_lift_and_endpoint(limit: int = 1000) -> None:
    for y in range(2, limit + 1):
        full = sum(kappa(m) * math.log(y // m) for m in divisors(y))
        target = -mobius(y) * math.log(y)
        assert abs(full - target) < 1e-9, (y, full, target)

        endpoint = sum(mobius(e) * math.log(y // e) for e in divisors(y))
        lam = von_mangoldt(y)
        assert abs(endpoint - lam) < 1e-9, (y, endpoint, lam)


def check_prime_peel(limit: int = 5000) -> None:
    for u in range(2, limit + 1):
        if mobius(u) == 0:
            continue
        ps = prime_factors_distinct(u)
        lhs = kappa(u)
        rhs = -2.0 / math.log(u) * sum(kappa(u // p) * math.log(p) for p in ps)
        assert abs(lhs - rhs) < 1e-10, (u, lhs, rhs)


def check_balanced_factorization(limit: int = 50000) -> int:
    count = 0
    for u in range(2, limit + 1):
        if mobius(u) == 0:
            continue
        ps = prime_factors_distinct(u)
        if max(ps) >= math.sqrt(u):
            continue
        d, e = canonical_split(u)
        lo = u ** (1.0 / 3.0)
        hi = u ** (2.0 / 3.0)
        assert lo - 1e-9 <= d <= hi + 1e-9, (u, d, e)
        assert lo - 1e-9 <= e <= hi + 1e-9, (u, d, e)
        assert math.gcd(d, e) == 1, (u, d, e)
        assert kappa(u) == kappa(d) * kappa(e), (u, d, e)
        count += 1
    return count


def check_selector_nonproduct() -> tuple[int, int, int, int, int, int]:
    # A toy H5-like cell: M>A and every prime factor is below sqrt(A).
    A = 5000
    Mlo, Mhi = 7000, 30000
    pairs: list[tuple[int, int, int]] = []
    support: set[tuple[int, int]] = set()
    for u in range(Mlo, Mhi + 1):
        if mobius(u) == 0:
            continue
        ps = prime_factors_distinct(u)
        if not ps or max(ps) >= math.sqrt(A):
            continue
        d, e = canonical_split(u)
        pairs.append((d, e, u))
        support.add((d, e))

    for i, (d1, e1, u1) in enumerate(pairs):
        for d2, e2, u2 in pairs[i + 1 :]:
            if d1 == d2 or e1 == e2:
                continue
            if (d1, e2) not in support and (d2, e1) not in support:
                # A rank-one product selector nonzero on the two diagonal entries
                # would have to be nonzero on both cross entries, contradiction.
                return d1, e1, u1, d2, e2, u2
    raise AssertionError("no non-product witness found")


def check_exponents() -> None:
    alpha = Fraction(1, 2)
    beta1 = Fraction(10, 19)
    beta2 = Fraction(13, 24)
    exp1 = Fraction(3, 2) * alpha + Fraction(1, 2) * beta1
    exp2 = Fraction(3, 2) * alpha + Fraction(1, 2) * beta2
    assert exp1 == Fraction(77, 76), exp1
    assert exp2 == Fraction(49, 48), exp2


if __name__ == "__main__":
    check_log_lift_and_endpoint()
    check_prime_peel()
    balanced = check_balanced_factorization()
    witness = check_selector_nonproduct()
    check_exponents()
    print(f"balanced cases checked: {balanced}")
    print("non-product selector witness:", witness)
    print("G370 exact finite checks passed")
