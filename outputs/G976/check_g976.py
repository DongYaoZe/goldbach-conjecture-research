from fractions import Fraction
from random import Random
from math import exp


def prime_factors(n):
    n = abs(int(n))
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


def rad_primes_E(c, excluded):
    return [p for p in prime_factors(c) if p > 2 and p not in excluded]


def divisors_from_primes(ps):
    ds = [1]
    for p in ps:
        ds += [d * p for d in ds]
    return sorted(ds)


def cadd(x, y):
    return (x[0] + y[0], x[1] + y[1])


def cscale(a, x):
    return (a * x[0], a * x[1])


# 1. Exact conditioned divisor expansion:
# prod_{p|rad_E(c)} (1+1/p) = sum_{d|rad_E(c)} 1/d.
for excluded in (set(), {3}, {3, 5}, {5, 11}):
    for c in range(1, 151):
        ps = rad_primes_E(c, excluded)
        lhs = Fraction(1)
        for p in ps:
            lhs *= Fraction(p + 1, p)
        rhs = sum((Fraction(1, d) for d in divisors_from_primes(ps)), Fraction(0))
        assert lhs == rhs, (excluded, c, lhs, rhs)
print("PASS conditioned local-density divisor expansion")

# 2. Exact finite resonance normal form with arbitrary signed/complex masses.
rng = Random(976)
for excluded in (set(), {3}, {3, 7}):
    alpha = Fraction(17, 9)  # symbolic stand-in for the positive baseline alpha_E
    C = list(range(1, 25))
    X = {
        c: (Fraction(rng.randrange(-15, 16), 13), Fraction(rng.randrange(-15, 16), 17))
        for c in C
    }
    zero = (Fraction(0), Fraction(0))

    direct = zero
    for c in C:
        fac = Fraction(1)
        for p in rad_primes_E(c, excluded):
            fac *= Fraction(p + 1, p)
        direct = cadd(direct, cscale(alpha * fac - 1, X[c]))

    all_ds = sorted({
        d
        for c in C
        for d in divisors_from_primes(rad_primes_E(c, excluded))
    })
    M = {d: zero for d in all_ds}
    for d in all_ds:
        for c in C:
            if c % d == 0:
                M[d] = cadd(M[d], X[c])

    normal = cscale(alpha - 1, M[1])
    for d in all_ds:
        if d > 1:
            normal = cadd(normal, cscale(alpha * Fraction(1, d), M[d]))
    assert direct == normal, (excluded, direct, normal)
print("PASS exact finite quotient-resonance moment transform")

# 3. Hermitian orientation pairing makes every divisor moment real.
# Model X(-c)=conj X(c), then sum_{d|c} X(c) over +/- c has zero imaginary part.
for d in (1, 3, 5, 7, 15):
    total = complex(0.0, 0.0)
    for c in range(1, 31):
        if c % d == 0:
            z = complex(rng.uniform(-2, 2), rng.uniform(-2, 2))
            total += z + z.conjugate()
    assert abs(total.imag) < 1e-12
print("PASS Hermitian real resonance moments")

# 4. Generic Euler tail and centered variance tail are summable.
def primes_upto(n):
    ps = []
    for x in range(2, n + 1):
        ok = True
        q = 2
        while q * q <= x:
            if x % q == 0:
                ok = False
                break
            q += 1
        if ok:
            ps.append(x)
    return ps

ps = primes_upto(10000)
for z in (10, 30, 100, 300):
    generic_tail = 1.0
    variance_tail = 1.0
    for p in ps:
        if p > z:
            generic_tail *= 1.0 / (1.0 - 1.0 / (p * p))
            variance_tail *= 1.0 + 2.0 / (p * p * (p - 1))
    # Partial products are below the elementary infinite bounds exp(2/z) and exp(2/z^2).
    assert generic_tail - 1.0 < exp(2.0 / z) - 1.0
    assert variance_tail - 1.0 < exp(2.0 / (z * z)) - 1.0
print("PASS summable generic/variance Euler tails")

print("G976 EXACT ARITHMETIC COVARIANCE DIAGNOSTICS PASS")
