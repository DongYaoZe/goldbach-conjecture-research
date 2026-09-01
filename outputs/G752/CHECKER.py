from fractions import Fraction
from math import gcd, log

# Diagnostic checks only; symbolic arguments are in RESULT.md.

# U1 exponent ledger.
theta_lo = Fraction(4, 7)
theta_hi = Fraction(2, 3)
assert 1 - 2 * theta_lo == Fraction(-1, 7)
assert Fraction(1, 3) < 1 - theta_lo < Fraction(3, 7) + Fraction(1, 1000)
assert Fraction(1, 3) < 1 - theta_hi + Fraction(1, 1000)
print("D^2/P endpoint exponent at theta=4/7: -1/7: PASS")

# Ap injectivity on sample physical-aspect boxes with p > 2A.
def primes(a, b):
    out = []
    for n in range(max(2, a), b + 1):
        for d in range(2, int(n ** 0.5) + 1):
            if n % d == 0:
                break
        else:
            out.append(n)
    return out

for D in range(8, 50):
    Avals = range(D, 2 * D + 1)
    ps = primes(4 * D + 1, 8 * D)
    seen = {}
    for A in Avals:
        for p in ps:
            z = A * p
            if z in seen and seen[z] != (A, p):
                raise AssertionError((D, z, seen[z], (A, p)))
            seen[z] = (A, p)
print("sample Ap injectivity: PASS")

# Möbius projector for the coprimality mask 1_(A,B)=1.
def mobius(n):
    m = n
    mu = 1
    p = 2
    while p * p <= m:
        if m % p == 0:
            m //= p
            mu = -mu
            if m % p == 0:
                return 0
            while m % p == 0:
                m //= p
        p += 1
    if m > 1:
        mu = -mu
    return mu

def divisors(n):
    return [d for d in range(1, n + 1) if n % d == 0]

for A in range(1, 80):
    for B in range(1, 80):
        s = sum(mobius(d) for d in divisors(gcd(A, B)))
        assert s == (1 if gcd(A, B) == 1 else 0)
print("Mobius coprimality projector identity: PASS")

# Harmonic projective budget: sum_{d<=D} 1/d <= 1 + log D.
for D in [10, 100, 1000, 10000]:
    H = sum(1 / d for d in range(1, D + 1))
    assert H <= 1 + log(D) + 1e-12
print("harmonic O(log D) projective budget: PASS")

# Rank-one-per-n does not imply a small global projective rank:
# diagonal rank-one matrices e_n e_n^* span dimension m.
for m in [4, 8, 16]:
    # They are linearly independent because each has a unique diagonal coordinate.
    assert m == len({tuple(1 if i == j else 0 for i in range(m)) for j in range(m)})
print("rank-one-per-n != low global family rank diagnostic: PASS")

print("checks=PASS")
