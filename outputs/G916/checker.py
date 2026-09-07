from fractions import Fraction
from math import gcd, prod


def local_F_factor(p, x):
    return Fraction(p - 1, p - 2) if x % p == 0 else Fraction(1, 1)


def generic_sigma(p):
    return Fraction(p * (p - 2), (p - 1) ** 2)


def primitive_local_average(p):
    vals = []
    for a in range(p):
        for b in range(p):
            if a == 0 and b == 0:
                continue
            vals.append(generic_sigma(p) * local_F_factor(p, a) * local_F_factor(p, b))
    return sum(vals, Fraction(0, 1)) / len(vals)


def local_euler_ratio(p):
    # Local factor of
    # C_F = sum mu(m) g(d1)g(d2)/([m,d1][m,d2])
    # divided by C_0 = 1-1/p^2, where g(p)=1/(p-2).
    g = Fraction(1, p - 2)
    cf = Fraction(0, 1)
    for em in (0, 1):
        mu = -1 if em else 1
        for e1 in (0, 1):
            for e2 in (0, 1):
                coeff = Fraction(mu, 1) * (g if e1 else Fraction(1, 1)) * (g if e2 else Fraction(1, 1))
                q1 = p if (em or e1) else 1
                q2 = p if (em or e2) else 1
                cf += coeff / (q1 * q2)
    c0 = Fraction(p * p - 1, p * p)
    return cf / c0


def primes_upto(n):
    out = []
    for x in range(2, n + 1):
        if all(x % p for p in range(2, int(x ** 0.5) + 1)):
            out.append(x)
    return out

checks = 0
for p in [p for p in primes_upto(79) if p >= 3]:
    avg = primitive_local_average(p)
    target = Fraction(p * p, p * p - 1)
    assert avg == target, (p, avg, target)
    # The mean of F(a)F(b) on the primitive local domain.
    mean_F = target / generic_sigma(p)
    assert local_euler_ratio(p) == mean_F, (p, local_euler_ratio(p), mean_F)
    checks += 2

# Finite CRT sanity: product of local primitive means equals the product formula.
for primes in ([3, 5], [3, 7], [5, 7], [3, 5, 7]):
    modulus = prod(primes)
    total = Fraction(0, 1)
    count = 0
    for a in range(modulus):
        for b in range(modulus):
            if gcd(gcd(a, b), modulus) != 1:
                continue
            val = Fraction(1, 1)
            for p in primes:
                val *= generic_sigma(p) * local_F_factor(p, a) * local_F_factor(p, b)
            total += val
            count += 1
    avg = total / count
    target = prod(Fraction(p * p, p * p - 1) for p in primes)
    assert avg == target, (primes, avg, target)
    checks += 1

# Weighted progression discrepancy sanity for simple BV test functions.
def bv_weight(n, H):
    # compact tent, total variation O(1)
    x = Fraction(n, H)
    if x < Fraction(1, 2) or x > Fraction(3, 2):
        return Fraction(0, 1)
    if x <= 1:
        return 2 * x - 1
    return 3 - 2 * x

for H in (60, 90, 120):
    vals = {n: bv_weight(n, H) for n in range(1, 2 * H + 1)}
    total = sum(vals.values(), Fraction(0, 1))
    # For fixed q the error is bounded independently of H for this BV family.
    for q in (3, 5, 7, 11, 13):
        ap = sum(w for n, w in vals.items() if n % q == 0)
        err = abs(ap - total / q)
        assert err <= 3, (H, q, err)
        checks += 1

print('G916 BLIND CHECK PASS')
print('exact/local checks =', checks)
print('verified: primitive local centering, Euler-ratio match, finite CRT, BV progression sanity')
