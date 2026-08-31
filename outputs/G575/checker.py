from fractions import Fraction
from math import gcd


def mobius(n: int) -> int:
    x = n
    mu = 1
    p = 2
    while p * p <= x:
        if x % p == 0:
            x //= p
            mu = -mu
            if x % p == 0:
                return 0
            while x % p == 0:
                x //= p
        p += 1
    if x > 1:
        mu = -mu
    return mu


# Exact exponent ledger on the closed endpoint box used only for margin checks.
lo = Fraction(9, 16)
hi = Fraction(7, 12)
assert 1 - 2 * lo == Fraction(-1, 8)       # HG/P
assert 2 - 3 * hi == Fraction(1, 4)        # G/H
assert Fraction(5, 2) - 4 * hi == Fraction(1, 6)  # G/R
assert 3 - 5 * hi == Fraction(1, 12)       # G/(HR)
assert (lo - Fraction(1, 2)) + (2 * lo - 1) + (Fraction(3, 2) - 2 * lo) == lo  # HRG=P

# Toy h/p rigidity: modulus larger than every cross-product.
n = 1009
hs = [1, 2, 3, 4, 5]
ps = [43, 47, 53, 59]
seen = {}
for h in hs:
    for p in ps:
        x = h * pow(p, -1, n) % n
        assert x not in seen, (x, seen[x], (h, p))
        seen[x] = (h, p)

# Exhaustive toy zero-shift classification under p > h*r.
hs2 = list(range(1, 7))
rs = [5, 6, 7, 10, 11]  # not all squarefree restriction is needed for the algebraic classification
ps2 = [101, 103]
for h1 in hs2:
    for h2 in hs2:
        for r1 in rs:
            for r2 in rs:
                for p1 in ps2:
                    for p2 in ps2:
                        if not (p1 > h1 * r2 and p2 > h2 * r1):
                            continue
                        if h1 * r2 * p2 != h2 * r1 * p1:
                            continue
                        assert p1 == p2
                        d = gcd(h1, h2)
                        a, b = h1 // d, h2 // d
                        assert gcd(a, b) == 1
                        assert r1 % a == 0 and r2 % b == 0
                        s1, s2 = r1 // a, r2 // b
                        assert s1 == s2

# Common residual cofactor sign squares away on legal squarefree examples.
for a, b, s in [(2, 3, 5), (2, 5, 3), (3, 5, 2), (5, 7, 6)]:
    lhs = mobius(a * s) * mobius(b * s)
    rhs = mobius(a) * mobius(b) * (mobius(s) ** 2)
    assert lhs == rhs

print('PASS: equality exponents, h/p rigidity, zero-shift proportional classification, and common-s Mobius identity.')
