from fractions import Fraction
from decimal import Decimal, getcontext

getcontext().prec = 70


def neglog_interval(x: Fraction, terms: int = 24):
    """Rigorous interval for -log(x), 0<x<=1, via atanh series."""
    assert 0 < x <= 1
    if x == 1:
        return Fraction(0), Fraction(0)
    y = (1 - x) / (1 + x)
    assert 0 < y < 1
    s = Fraction(0)
    p = y
    for n in range(terms):
        s += p / (2*n + 1)
        p *= y*y
    lo = 2*s
    # tail: 2 sum_{n>=terms} y^(2n+1)/(2n+1)
    # <= 2*y^(2m+1)/((2m+1)*(1-y^2))
    m = terms
    first = y ** (2*m + 1)
    tail = 2 * first / ((2*m + 1) * (1 - y*y))
    return lo, lo + tail


def K_interval(a: Fraction, terms: int = 24):
    x = a - 1
    l, u = neglog_interval(x, terms)
    base = 2 - a
    return 8*(base + l), 8*(base + u)


def dec(q: Fraction):
    return Decimal(q.numerator) / Decimal(q.denominator)

# Exact algebraic identities behind the branch split.
a = Fraction(19, 10)
b = a - 1
beta = b / (1+b)
assert beta == Fraction(9, 19)
assert beta * (1 + 1/b) == 1

# Rigorous coefficient interval at a=1.9.
klo, khi = K_interval(a, 28)
print('K(1.9) interval:')
print(dec(klo))
print(dec(khi))
assert khi < Fraction(1642885, 1000000)  # < 1.642885
assert khi < Fraction(1233, 625)         # < 1.9728

# Rigorous crossing bracket quoted by the parent optimization, independently rechecked.
a_lo = Fraction(188057742355, 100000000000)
a_hi = Fraction(188057742356, 100000000000)
target = Fraction(1233, 625)
loL, loU = K_interval(a_lo, 28)
hiL, hiU = K_interval(a_hi, 28)
print('K(a_lo)-1.9728 interval:')
print(dec(loL-target))
print(dec(loU-target))
print('K(a_hi)-1.9728 interval:')
print(dec(hiL-target))
print(dec(hiU-target))
assert loL > target
assert hiU < target

# Monotonicity is analytic: K'(a)=-8(1+1/(a-1))<0.
# Diagnostic finite check of omitted-prime monotonicity for the Omega_1 product ratio.
# Removing factors (each >1 in the reciprocal ratio) can only decrease the ratio.
primes = [3,5,7,11,13,17,19,23,29,31,37,41,43]
from math import prod
full = prod((p-1)/(p-2) for p in primes)
for mask in range(1 << len(primes)):
    kept = [primes[i] for i in range(len(primes)) if mask & (1 << i)]
    val = prod((p-1)/(p-2) for p in kept)
    assert val <= full + 1e-15

print('Omega_1 omission monotonicity cases=', 1 << len(primes))
print('G846 CHECKER PASS')
