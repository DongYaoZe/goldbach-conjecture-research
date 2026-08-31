from fractions import Fraction
import itertools


def mul(xs):
    out = Fraction(1)
    for x in xs:
        out *= x
    return out


def local_space(p, c):
    if p == 2:
        return [(1, 1)] if c % 2 == 0 else [(0, 1), (1, 0)]
    if c % p == 0:
        return [(a, b) for a in range(p) for b in range(p) if a and b]
    return [(a, b) for a in range(p) for b in range(p) if not (a == 0 and b == 0)]


def sigma(p, a, b, c):
    if p == 2:
        return Fraction(2)
    if (a * b * c) % p == 0:
        return Fraction(p, p - 1)
    return Fraction(p * (p - 2), (p - 1) ** 2)


def local_stats(p, c):
    space = local_space(p, c)
    values = [sigma(p, a, b, c) for a, b in space]
    mean = sum(values, Fraction(0)) / len(values)
    var = sum((x - mean) ** 2 for x in values) / len(values)
    if p == 2:
        expected_mean = Fraction(2)
        expected_var = Fraction(0)
    elif c % p == 0:
        expected_mean = Fraction(p, p - 1)
        expected_var = Fraction(0)
    else:
        expected_mean = Fraction(p * p, p * p - 1)
        expected_var = Fraction(2 * p * p, (p - 1) ** 3 * (p + 1) ** 2)
    assert mean == expected_mean
    assert var == expected_var
    if p > 2 and c % p:
        assert var / mean**2 == Fraction(2, p * p * (p - 1))
    return mean, var


for c in [1, 2, 3, 5, 6, 10, 15]:
    for p in [2, 3, 5, 7, 11, 13]:
        local_stats(p, c)
print('LOCAL_MEAN_VARIANCE=PASS')

# Exact finite CRT/product-space check for {2,3,5}.
for c in [1, 2, 3, 6, 15]:
    primes = [2, 3, 5]
    values = []
    for residues in itertools.product(*(local_space(p, c) for p in primes)):
        val = Fraction(1)
        for p, (a, b) in zip(primes, residues):
            val *= sigma(p, a, b, c)
        values.append(val)
    mean = sum(values, Fraction(0)) / len(values)
    second = sum(v * v for v in values) / len(values)

    mus = []
    rel_second = []
    for p in primes:
        mu, var = local_stats(p, c)
        mus.append(mu)
        if var:
            rel_second.append(1 + var / mu**2)
    K = mul(mus)
    assert mean == K
    assert second == K * K * mul(rel_second)
    assert second - K * K == K * K * (mul(rel_second) - 1)
print('FINITE_PRODUCT_PROJECTION_VARIANCE=PASS')

# Closed local-centered formula check for odd p not dividing c.
for p in [3, 5, 7, 11, 13]:
    c = 1
    mu = Fraction(p * p, p * p - 1)
    coeff = Fraction(p, (p - 1) ** 2)
    for a, b in local_space(p, c):
        I = int(a == 0) + int(b == 0)
        rhs = mu + coeff * (Fraction(I) - Fraction(2, p + 1))
        assert rhs == sigma(p, a, b, c)
print('CENTERED_INDICATOR_FORMULA=PASS')
print('ALL_G703_CHECKS_PASS')
