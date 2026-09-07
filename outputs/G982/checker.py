from fractions import Fraction
from math import gcd

# G982 diagnostics only. The proof is the symbolic argument in RESULT.md.

def divisors_of_primes(primes):
    ds = [1]
    for p in primes:
        ds += [d * p for d in ds]
    return sorted(ds)


def mu_sf(d, primes):
    return -1 if sum(d % p == 0 for p in primes) % 2 else 1


def lam(d, primes):
    z = Fraction(1, 1)
    for p in primes:
        if d % p == 0:
            z *= Fraction(1, p - 2)
    return z


def lcm(a, b):
    return a * b // gcd(a, b)


def density_coeff(primes, D=None):
    full = divisors_of_primes(primes)
    ds = full if D is None else [d for d in full if d <= D]
    C = Fraction(0, 1)
    B = Fraction(0, 1)
    for d0 in ds:
        B += Fraction(mu_sf(d0, primes), d0 * d0)
        for d1 in ds:
            for d2 in ds:
                C += (
                    mu_sf(d0, primes)
                    * lam(d1, primes)
                    * lam(d2, primes)
                    / lcm(d0, d1)
                    / lcm(d0, d2)
                )
    G = Fraction(1, 1)
    A = Fraction(1, 1)
    for p in primes:
        G *= Fraction(p * (p - 2), (p - 1) ** 2)
        A *= Fraction(p * p, p * p - 1)
    return C, B, G, A


checks = 0

# 1. Exact one-prime divisor-coordinate ratio.
for p in [3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37]:
    lp = Fraction(1, p - 2)
    Cp = (1 + lp / p) ** 2 - (1 + lp) ** 2 / (p * p)
    Bp = 1 - Fraction(1, p * p)
    gp = Fraction(p * (p - 2), (p - 1) ** 2)
    target = Fraction(p * p, p * p - 1)
    assert Cp == Fraction((p - 1) ** 2, p * (p - 2))
    assert gp * Cp / Bp == target
    checks += 2
print('PASS one-prime full finite-Euler divisor ratio')

# 2. Full finite Euler divisor closure factorizes exactly.
for ps in ([3, 5], [3, 5, 7], [5, 7, 11], [3, 7, 13]):
    C, B, G, A = density_coeff(ps)
    assert G * C == A * B
    checks += 1
print('PASS full finite-Euler closure = constant projection x primitive baseline')

# 3. Exact hostile counterexample to integer-size truncation.
C, B, G, A = density_coeff([3, 5], D=5)
assert C == Fraction(2783, 2025)
assert B == Fraction(191, 225)
assert G == Fraction(45, 64)
assert A == Fraction(75, 64)
assert G * C - A * B == Fraction(-41, 1440)
assert G * C / B == Fraction(13915, 12224)
checks += 6
print('PASS D=5 hostile truncation mismatch = -41/1440')

# 4. Exact factorization returns after the missing cross-prime divisor 15 is restored.
C, B, G, A = density_coeff([3, 5], D=15)
assert G * C == A * B
checks += 1
print('PASS exact factorization restored at D=15')

# 5. Abel progression discrepancy sanity for slow rational weights.
def abel_sanity(H, m):
    vals = {a: Fraction(9 * H + 5 * a, 7 * H) for a in range(H, 2 * H)}
    total = sum(vals.values(), Fraction(0, 1))
    sub = sum((v for a, v in vals.items() if a % m == 0), Fraction(0, 1))
    err = abs(sub - total / m)
    seq = [vals[a] for a in range(H, 2 * H)]
    bv = max(abs(x) for x in seq)
    bv += sum(abs(seq[i + 1] - seq[i]) for i in range(len(seq) - 1))
    assert err <= 2 * bv

for H in [100, 333, 1000]:
    for m in [3, 5, 11, 37]:
        abel_sanity(H, m)
        checks += 1
print('PASS Abel progression discrepancy diagnostics')

# 6. Exponent hierarchy for D=H^(1/10).
# Store exponents a where an error is H^{-a}.
alpha = Fraction(1, 10)
assert alpha / 2 == Fraction(1, 20)          # D^-1/2
assert alpha == Fraction(1, 10)              # D^-1
assert 2 - alpha == Fraction(19, 10)         # D/H^2
assert Fraction(1, 20) < Fraction(1, 10)
assert Fraction(1, 20) < 1
assert Fraction(1, 20) < 2                   # R^-1=H^-2
checks += 6
print('PASS H-exponent ledger: binding power = H^-1/20')

print('ALL G982 DIAGNOSTICS PASSED')
print('checks', checks)
