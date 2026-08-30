from fractions import Fraction
from math import gcd, log


def mobius(n: int) -> int:
    if n == 1:
        return 1
    m = n
    omega = 0
    p = 2
    while p * p <= m:
        if m % p == 0:
            m //= p
            omega += 1
            if m % p == 0:
                return 0
            while m % p == 0:
                m //= p
        p += 1
    if m > 1:
        omega += 1
    return -1 if omega % 2 else 1


def divisors(n: int):
    return [d for d in range(1, n + 1) if n % d == 0]


def kappa(n: int) -> int:
    return sum(mobius(d) * mobius(n // d) for d in divisors(n))


# Exact logarithmic lift, numerically evaluating only the logarithms.
for y in range(2, 121):
    lhs = sum(kappa(m) * log(y // m) for m in divisors(y))
    rhs = -mobius(y) * log(y)
    assert abs(lhs - rhs) < 1e-10, (y, lhs, rhs)

# Exact coprimality Möbius inversion.
for a in range(1, 51):
    for m in range(1, 51):
        rhs = sum(mobius(d) for d in divisors(gcd(a, m)))
        assert rhs == (1 if gcd(a, m) == 1 else 0), (a, m, rhs)

# Exact gcd reduction and rational u=mf/N substitution on positive solutions.
count = 0
for N in range(20, 81, 2):
    for a in range(1, N):
        for b in range(1, N):
            rem = N - a * b
            if rem <= 0:
                break
            for m in divisors(rem):
                f = rem // m
                g = gcd(a, m)
                a0, m0, K = a // g, m // g, N // g
                assert N % g == 0
                assert gcd(a0, m0) == 1
                assert a0 * b + m0 * f == K
                u = Fraction(m * f, N)
                assert Fraction(K, 1) * u / m0 == f
                assert Fraction(K, 1) * (1 - u) / a0 == b
                assert u == Fraction(m0 * f, K)
                count += 1

# Exact Route125 exponent/frontier checks.
def exponents(alpha: Fraction, beta: Fraction):
    u = max(alpha, beta)
    return (
        Fraction(7, 10) * (alpha + beta) + Fraction(1, 4) * u + Fraction(3, 20),
        Fraction(7, 8) * (alpha + beta) + Fraction(1, 8) * u,
    )

assert exponents(Fraction(1, 2), Fraction(1, 2)) == (Fraction(39, 40), Fraction(15, 16))
assert exponents(Fraction(1, 2), Fraction(10, 19)) == (Fraction(1, 1), Fraction(293, 304))
assert Fraction(1) - 3 * Fraction(17, 20) - Fraction(1, 4) == Fraction(-9, 5)
assert Fraction(1) - 3 * Fraction(7, 8) - Fraction(2, 8) == Fraction(-15, 8)

print(f"PASS: log-lift, coprime expansion, gcd/u substitution on {count} tuples, E1/E2 frontier, gcd powers")
