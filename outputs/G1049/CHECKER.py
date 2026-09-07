from __future__ import annotations

import cmath
from fractions import Fraction

D = 307
hs = [1, 2]
primes = [11, 13, 17]
a = {1: 1+0j, 2: -2+1j}
b = {11: 1+0j, 13: 2-1j, 17: -1+2j}

assert D > 8 * max(hs) * max(primes)
assert 2 * len(primes) < D

inv = {p: pow(p, -1, D) for p in primes}
B = sum(abs(z)**2 for z in b.values())
T = sum(b.values())
A2 = sum(abs(z)**2 for z in a.values())
R = len(hs)


def F(t: int) -> complex:
    return sum(b[p] * cmath.exp(2j * cmath.pi * ((t * inv[p]) % D) / D) for p in primes)

m4 = sum(abs(F(t))**4 for t in range(D)) / D
phi4 = sum(abs(F(t))**4 for t in range(1, D)) / D - abs(T)**4 / (D * (D - 1))
assert abs(phi4 - (m4 - abs(T)**4 / (D - 1))) < 1e-8
assert phi4 >= -1e-8

pair_vectors = {}
for h in hs:
    for hp in hs:
        C = [0j] * D
        for p in primes:
            for pp in primes:
                k = (h * inv[p] - hp * inv[pp]) % D
                C[k] += b[p] * b[pp].conjugate()
        if h == hp:
            assert abs(C[0] - B) < 1e-10
        else:
            assert abs(C[0]) < 1e-10
        q = (abs(T)**2 - C[0]) / (D - 1)
        Epair = sum(abs(C[k] - q)**2 for k in range(1, D))
        # Exact Parseval formula.
        cross_m4 = sum(abs(F((h*t) % D))**2 * abs(F((hp*t) % D))**2 for t in range(D)) / D
        exact = cross_m4 - abs(C[0])**2 - abs(abs(T)**2 - C[0])**2 / (D - 1)
        assert abs(Epair - exact) < 1e-8
        assert Epair <= phi4 + 1e-8
        pair_vectors[(h, hp)] = ([C[k] - q for k in range(1, D)], Epair)

# Rebuild the full rank-one centered difference spectrum from pair layers.
full = [0j] * (D - 1)
for h in hs:
    for hp in hs:
        w = a[h] * a[hp].conjugate()
        vec, _ = pair_vectors[(h, hp)]
        for j, z in enumerate(vec):
            full[j] += w * z
Efull = sum(abs(z)**2 for z in full)
bound = (R**2) * (A2**2) * phi4
assert Efull <= bound + 1e-8

# Exponent ledger for Phi_4^# <= B^2 D^theta L^C.
beta_lo = Fraction(4, 7)
beta_hi = Fraction(7, 12)
margin_lo = 3 - 5 * beta_lo
margin_hi = 3 - 5 * beta_hi
assert margin_lo == Fraction(1, 7)
assert margin_hi == Fraction(1, 12)

print('G1049_RANK_ONE_FOURTH_MOMENT_CHECK_PASS')
print('D', D, 'R', R, 'prime_count', len(primes))
print('phi4', f'{phi4:.12f}')
print('Efull', f'{Efull:.12f}', 'bound', f'{bound:.12f}')
print('theta_margin_beta_4_7', margin_lo)
print('theta_margin_beta_7_12', margin_hi)
