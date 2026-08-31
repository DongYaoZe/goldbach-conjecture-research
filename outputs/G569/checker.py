from __future__ import annotations

import cmath
import math
from fractions import Fraction

TAU = 2 * math.pi

def e(x: float) -> complex:
    return cmath.exp(1j * TAU * x)

def inv(a: int, m: int) -> int:
    return pow(a, -1, m)

def kloost(m: int, n: int, c: int) -> complex:
    z = 0j
    for x in range(c):
        if math.gcd(x, c) == 1:
            z += e((m * x + n * inv(x, c)) / c)
    return z

# 1. Exact lcm reciprocity for the squared reciprocal phase.
maxerr = 0.0
cases = 0
for n1 in range(2, 28):
    for n2 in range(2, 28):
        g = math.gcd(n1, n2)
        a, b = n1 // g, n2 // g
        L = math.lcm(n1, n2)
        for C in range(2, 35):
            if math.gcd(C, n1 * n2) != 1:
                continue
            for A in (-9, -2, 1, 5, 12):
                lhs = e(A * (inv(n1, C) - inv(n2, C)) / C)
                rhs = e(A * (b - a) / (C * L)) * e(A * (a - b) * inv(C, L) / L)
                err = abs(lhs - rhs)
                maxerr = max(maxerr, err)
                assert err < 2e-10, (n1, n2, C, A, lhs, rhs, err)
                cases += 1
print('lcm reciprocity cases', cases, 'maxerr', f'{maxerr:.3e}')

# 2. Coprime quotient difference is primitive relative to ab.
primitive_cases = 0
for a in range(1, 50):
    for b in range(1, 50):
        if math.gcd(a, b) == 1:
            assert math.gcd(a - b, a * b) == 1
            primitive_cases += 1
print('primitive quotient-difference cases', primitive_cases)

# 3. CRT factorization of the lcm Kloosterman sum in the primitive g=1 sector.
maxerr = 0.0
cases = 0
for a in range(2, 18):
    for b in range(2, 18):
        if math.gcd(a, b) != 1:
            continue
        c = a * b
        ib = inv(b, a)
        ia = inv(a, b)
        for A in (-5, 1, 4, 9):
            B = A * (a - b)
            for k in range(-4, 5):
                lhs = kloost(B, k, c)
                rhs = kloost(-A, k * ib, a) * kloost(A, k * ia, b)
                err = abs(lhs - rhs)
                maxerr = max(maxerr, err)
                assert err < 2e-9, (a, b, A, k, lhs, rhs, err)
                cases += 1
print('CRT Kloosterman cases', cases, 'maxerr', f'{maxerr:.3e}')

# 4. Exponent ledgers used in the component reductions / calibrations.
eta = Fraction(1, 100)
near = Fraction(2) + Fraction(3, 4) - eta
assert near == Fraction(11, 4) - eta

# Internal gcd dyadic blocks: count ~P/H on each side, times P moduli.
# If H1*H2=P^(1/4+eta), exponent is 3-(1/4+eta).
internal = Fraction(3) - (Fraction(1, 4) + eta)
assert internal == Fraction(11, 4) - eta

# Trivial cross-gcd count at G=P^(1/6): P^3/G.
cross = Fraction(3) - Fraction(1, 6)
target = Fraction(11, 4)
assert cross == Fraction(17, 6)
assert cross - target == Fraction(1, 12)

# Pascadi fixed-factorable lcm calibration in c=P^2,d=f=M=N=P:
# each term in the sixth-root parenthesis is P^-1.
pascadi_terms = [Fraction(-1), Fraction(-1), Fraction(-1)]
pascadi_kernel_gain = Fraction(-1, 6)
assert all(x == -1 for x in pascadi_terms)

# Blomer-Pascadi critical square-root saving c^-1/32 = P^-1/16 for c=P^2.
bp_gain_in_P = Fraction(-1, 16)

# Bettin-Chandee compressed calibration quoted in the route literature.
bc = Fraction(29, 10)
assert bc - target == Fraction(3, 20)

print('near-product exponent', near)
print('internal-gcd threshold exponent', internal)
print('cross-gcd trivial exponent', cross, 'gap over target', cross - target)
print('Pascadi fixed-lcm kernel gain in P', pascadi_kernel_gain)
print('Blomer-Pascadi critical fixed-lcm gain in P', bp_gain_in_P)
print('Bettin-Chandee compressed exponent', bc, 'gap over target', bc-target)

# 5. A finite count sanity check for close product values: for n1,n2 in a dyadic box,
# the number of ordered pairs with 0<|n1-n2|<=D is O(P D).
for P in (40, 80, 160):
    vals = list(range(P, 2 * P))
    for D in (1, 3, 7, 13):
        cnt = sum(1 for x in vals for y in vals if 0 < abs(x-y) <= D)
        assert cnt <= 2 * P * D
print('close-product finite counts passed')

print('ALL G569 CHECKS PASSED')
