from fractions import Fraction
from math import isqrt
import random


def factor(n):
    f = {}
    d = 2
    while d * d <= n:
        while n % d == 0:
            f[d] = f.get(d, 0) + 1
            n //= d
        d += 1 if d == 2 else 2
    if n > 1:
        f[n] = f.get(n, 0) + 1
    return f


def divisors_from_factor(f):
    ds = [1]
    for p, e in f.items():
        ds = [d * (p ** a) for d in ds for a in range(e + 1)]
    return sorted(ds)


def mobius_from_factor(f):
    if any(e >= 2 for e in f.values()):
        return 0
    return -1 if len(f) % 2 else 1


def mobius(n):
    return mobius_from_factor(factor(n))


def phi(n):
    out = n
    for p in factor(n):
        out = out // p * (p - 1)
    return out


def D(C, Y):
    return sum((Fraction(mobius(d), d) for d in divisors_from_factor(factor(C)) if d < Y), Fraction(0,1))


def tail(C, Y):
    return sum((Fraction(mobius(d), d) for d in divisors_from_factor(factor(C)) if d >= Y), Fraction(0,1))


def tau(C):
    t = 1
    for e in factor(C).values():
        t *= e + 1
    return t


random.seed(956)
checks = 0
for _ in range(500):
    C = random.randint(2, 200000)
    Y = random.randint(2, 500)
    lhs = D(C, Y)
    full = Fraction(phi(C), C)
    rhs = full - tail(C, Y)
    assert lhs == rhs
    assert abs(tail(C, Y)) <= Fraction(tau(C), Y)
    checks += 1

# Exact rough-modulus diagnostic: if every prime factor of C is >= Y, only d=1 occurs below Y.
rough_cases = [(101*103, 100), (211*223, 200), (1009*1013, 1000)]
for C, Y in rough_cases:
    assert min(factor(C)) >= Y
    assert D(C, Y) == 1

# Coprime factorization of the full Euler density.
for _ in range(200):
    a = random.randint(2, 2000)
    b = random.randint(2, 2000)
    # force coprime by resampling b
    while __import__('math').gcd(a,b) != 1:
        b = random.randint(2, 2000)
    assert Fraction(phi(a*b), a*b) == Fraction(phi(a),a) * Fraction(phi(b),b)

print('exact_identity_checks', checks)
print('rough_modulus_cases', len(rough_cases))
print('coprime_density_factorization_checks', 200)
print('G956_DIAGNOSTICS_PASS')
