from __future__ import annotations

from fractions import Fraction
from math import gcd, isqrt
import random


def divisors(n: int) -> list[int]:
    out = []
    for d in range(1, isqrt(n) + 1):
        if n % d == 0:
            out.append(d)
            if d * d != n:
                out.append(n // d)
    return sorted(out)


def residual_conductor(q0: int, h: int) -> int:
    return q0 // gcd(q0, h)


def weight(B: int, d: int) -> Fraction:
    return Fraction(gcd(B, d), d)


def bad_divisors(C: int, q0: int, Omega: int) -> list[int]:
    return [
        d for d in divisors(C)
        if residual_conductor(q0, C // d) <= Omega
    ]


def legendre(a: int, p: int) -> int:
    a %= p
    if a == 0:
        return 0
    v = pow(a, (p - 1) // 2, p)
    return -1 if v == p - 1 else v


def test_exceptional_dichotomy() -> None:
    rng = random.Random(538)
    for _ in range(5000):
        C = rng.randint(2, 5000)
        q0 = rng.randint(2, 1000)
        Omega = rng.randint(1, 80)
        ds = divisors(C)
        r0 = residual_conductor(q0, C)
        residuals = [residual_conductor(q0, C // d) for d in ds]

        # d=1 minimizes the residual conductor over every selected C/d.
        assert min(residuals) == r0
        for r in residuals:
            assert r % r0 == 0

        bad = bad_divisors(C, q0, Omega)
        assert bool(bad) == (r0 <= Omega)
        if r0 > Omega:
            assert bad == []
        else:
            assert 1 in bad
            Wbad = sum((weight(rng.randint(1, 5000), d) for d in bad), Fraction(0))
            # This random-B check is only positivity; redo with one fixed B below.
            assert Wbad > 0

        B = rng.randint(1, 5000)
        Wbad = sum((weight(B, d) for d in bad), Fraction(0))
        if r0 > Omega:
            assert Wbad == 0
        else:
            assert Wbad >= 1  # d=1 has exact weight 1.


def test_divisor_monotonicity() -> None:
    rng = random.Random(226538)
    for _ in range(2000):
        C = rng.randint(2, 10000)
        q0 = rng.randint(2, 2000)
        ds = divisors(C)
        residual = {d: residual_conductor(q0, C // d) for d in ds}
        # If d1|d2 then C/d2 | C/d1, so the residual conductor can only grow.
        for d2 in rng.sample(ds, min(10, len(ds))):
            for d1 in ds:
                if d2 % d1 == 0:
                    assert residual[d2] % residual[d1] == 0
                    assert residual[d2] >= residual[d1]


def test_quadratic_phase_alignment() -> None:
    rng = random.Random(9538)
    primes = [p for p in range(3, 200) if all(p % r for r in range(2, isqrt(p) + 1))]
    for _ in range(5000):
        p = rng.choice(primes)
        a = rng.randrange(1, p)
        b = rng.randrange(1, p)
        n = rng.randrange(1, p)
        # Target C' is 0 mod p, so b E + a n = 0 mod p.
        E = (-a * n * pow(b, -1, p)) % p
        assert E != 0
        lhs = legendre(n, p) * legendre(E, p)
        rhs = legendre(-a * b, p)
        assert lhs == rhs


def main() -> None:
    test_exceptional_dichotomy()
    test_divisor_monotonicity()
    test_quadratic_phase_alignment()
    print("PASS exceptional-target dichotomy: 5000 random cases")
    print("PASS divisor residual-conductor monotonicity: 2000 random cases")
    print("PASS quadratic reflected phase alignment: 5000 random cases")


if __name__ == "__main__":
    main()
