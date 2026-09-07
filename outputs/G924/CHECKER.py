from fractions import Fraction
from math import prod


def frontier(theta: Fraction) -> Fraction:
    return (Fraction(4) - theta) / (Fraction(7) - 2 * theta)

# Current Irving Type-I frontier: no material gain.
assert frontier(Fraction(0)) == Fraction(4, 7)
# Half a material square-root reaches the whole maintained U1 top.
assert frontier(Fraction(1, 2)) == Fraction(7, 12)

# Delta_I(beta) = 7 beta / 2 - 2.
# h(beta) = beta - 1/2 and a theta-gain pays theta*h(beta).
def delta(beta):
    return Fraction(7, 2) * beta - 2

def h_exp(beta):
    return beta - Fraction(1, 2)

# Exact bridge identity for theta=1/2.
for beta in [Fraction(23, 40), Fraction(29, 50), Fraction(7, 12)]:
    lhs = Fraction(1, 2) * h_exp(beta) - delta(beta)
    rhs = Fraction(7, 4) - 3 * beta
    assert lhs == rhs

# The improved Type-I exponent is 3 beta - 3/4; it is <1 below 7/12
# and exactly 1 at the endpoint.
for beta in [Fraction(23, 40), Fraction(29, 50)]:
    assert 3 * beta - Fraction(3, 4) < 1
assert 3 * Fraction(7, 12) - Fraction(3, 4) == 1

# Reverse-Poisson scale: F=N/P equals Q0/H.
for beta in [Fraction(9, 16), Fraction(4, 7), Fraction(7, 12)]:
    Fexp = 1 - beta
    Q0_over_H = Fraction(1, 2) - (beta - Fraction(1, 2))
    assert Fexp == Q0_over_H

# Exact convolution checks in a formal basis of log primes.
def primes_upto(n):
    out = []
    for x in range(2, n + 1):
        if all(x % p for p in out if p * p <= x):
            out.append(x)
    return out

PR = primes_upto(200)

def factor(n):
    d = {}
    x = n
    for p in PR:
        if p * p > x:
            break
        while x % p == 0:
            d[p] = d.get(p, 0) + 1
            x //= p
    if x > 1:
        d[x] = d.get(x, 0) + 1
    return d

def mobius(n):
    f = factor(n)
    if any(e > 1 for e in f.values()):
        return 0
    return -1 if len(f) % 2 else 1

def divisors(n):
    ds = [1]
    for p, e in factor(n).items():
        ds = [d * p**j for d in ds for j in range(e + 1)]
    return ds

def log_vector(n):
    return factor(n)  # log n = sum_p v_p(n) log p

def add_scaled(dst, vec, c):
    for p, e in vec.items():
        dst[p] = dst.get(p, 0) + c * e
        if dst[p] == 0:
            del dst[p]

def lambda_vector(n):
    f = factor(n)
    if len(f) == 1:
        p, e = next(iter(f.items()))
        return {p: 1}
    return {}

# Lambda = mu * log exactly.
for n in range(2, 151):
    v = {}
    for d in divisors(n):
        add_scaled(v, log_vector(n // d), mobius(d))
    assert v == lambda_vector(n), (n, v, lambda_vector(n))

# kappa = mu * mu and - sum_{mf=y} kappa(m) log f = mu(y) log y.
def kappa(n):
    return sum(mobius(d) * mobius(n // d) for d in divisors(n))

for y in range(2, 151):
    lhs = {}
    for m in divisors(y):
        f = y // m
        add_scaled(lhs, log_vector(f), -kappa(m))
    rhs = {p: mobius(y) * e for p, e in log_vector(y).items() if mobius(y) * e}
    assert lhs == rhs, (y, lhs, rhs)

print('G924_DIAGNOSTICS_PASS')
print('theta=0 frontier =', frontier(Fraction(0)))
print('theta=1/2 frontier =', frontier(Fraction(1, 2)))
print('top improved Type-I exponent =', 3 * Fraction(7, 12) - Fraction(3, 4))
