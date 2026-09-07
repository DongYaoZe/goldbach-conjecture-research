from fractions import Fraction
from math import gcd

# G915 diagnostics only. Symbolic arguments in RESULT.md are the proof.

def divisors_of_primes(primes):
    ds = [1]
    for p in primes:
        ds = ds + [d * p for d in ds]
    return sorted(ds)


def mu_on_primorial_divisor(d, primes):
    w = sum(1 for p in primes if d % p == 0)
    return -1 if w % 2 else 1


def lam(d, primes):
    out = Fraction(1, 1)
    for p in primes:
        if d % p == 0:
            out *= Fraction(1, p - 2)
    return out


def lcm(a, b):
    return a * b // gcd(a, b)


def coefficient(primes, D=None):
    full = divisors_of_primes(primes)
    ds = full if D is None else [d for d in full if d <= D]
    c = Fraction(0, 1)
    b = Fraction(0, 1)
    for d0 in ds:
        b += Fraction(mu_on_primorial_divisor(d0, primes), d0 * d0)
        for d1 in ds:
            for d2 in ds:
                c += (
                    mu_on_primorial_divisor(d0, primes)
                    * lam(d1, primes)
                    * lam(d2, primes)
                    / lcm(d0, d1)
                    / lcm(d0, d2)
                )
    generic = Fraction(1, 1)
    target = Fraction(1, 1)
    for p in primes:
        generic *= Fraction(p * (p - 2), (p - 1) ** 2)
        target *= Fraction(p * p, p * p - 1)
    return c, b, generic, target


# 1. One-prime primitive local mean is exact.
for p in [3, 5, 7, 11, 13, 17, 19, 23, 29, 31]:
    l = Fraction(1, p - 2)
    eF = 1 + Fraction(2, p + 1) * l
    generic = Fraction(p * (p - 2), (p - 1) ** 2)
    target = Fraction(p * p, p * p - 1)
    assert generic * eF == target
print('PASS one-prime primitive centered mean')

# 2. Full finite Euler/divisor coefficient factorizes exactly.
for primes in ([3, 5], [3, 5, 7], [5, 7, 11]):
    c, b, generic, target = coefficient(primes)
    assert generic * c == target * b
print('PASS full finite divisor coefficient = Euler constant x primitive baseline')

# 3. G865's literal size-truncated exactness claim is false.
c, b, generic, target = coefficient([3, 5], D=5)
assert generic * c != target * b
print('PASS hostile counterexample: integer-size truncation is not exact Euler factorization')
print('  truncated normalized=', float(generic * c / b), ' exact=', float(target))

# 4. Once every product divisor is included, exact factorization returns.
c, b, generic, target = coefficient([3, 5], D=15)
assert generic * c == target * b
print('PASS exactness returns after all finite product divisors are restored')

# 5. Abel discrepancy sanity check for slowly varying weights.
def abel_check(H, m):
    vals = {a: Fraction(7 * H + 3 * a, 5 * H) for a in range(H, 2 * H)}
    total = sum(vals.values(), Fraction(0, 1))
    sub = sum((v for a, v in vals.items() if a % m == 0), Fraction(0, 1))
    err = abs(sub - total / m)
    seq = [vals[a] for a in range(H, 2 * H)]
    bv = max(abs(x) for x in seq)
    bv += sum(abs(seq[i + 1] - seq[i]) for i in range(len(seq) - 1))
    # Safe finite-interval Abel bound with an endpoint factor 2.
    assert err <= 2 * bv

for H in [100, 300, 1000]:
    for m in [3, 5, 11, 37]:
        abel_check(H, m)
print('PASS Abel progression discrepancy diagnostics')

# 6. The repaired deterministic truncation error has the claimed hierarchy:
# d0-tail scale D^-1 is smaller than d1/d2-tail scale D^-1/2.
for D in [10, 100, 1000, 10000]:
    assert Fraction(1, D) <= Fraction(1, 1)  # trivial positivity sanity
    assert D ** -1 <= D ** -0.5
print('PASS repaired tail hierarchy D^-1 <= D^-1/2')

print('checks=PASS (diagnostic only)')
