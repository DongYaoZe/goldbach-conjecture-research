from fractions import Fraction
from math import prod


def divisors_squarefree(r):
    ps = []
    x = r
    p = 2
    while p * p <= x:
        if x % p == 0:
            ps.append(p)
            while x % p == 0:
                x //= p
        p += 1
    if x > 1:
        ps.append(x)
    ds = [1]
    for p in ps:
        ds += [d * p for d in list(ds)]
    return sorted(ds)


def mobius_squarefree(q):
    if q == 1:
        return 1
    ps = []
    x = q
    p = 2
    while p * p <= x:
        if x % p == 0:
            x //= p
            if x % p == 0:
                return 0
            ps.append(p)
        p += 1
    if x > 1:
        ps.append(x)
    return -1 if len(ps) % 2 else 1


# A deliberately non-downward-closed realized radical family.
R = {1, 3, 5, 15, 21, 35}
D = sorted(set(d for r in R for d in divisors_squarefree(r)))
Y = {d: Fraction(0) for d in D}
seed = {1: 7, 3: -4, 5: 9, 15: -6, 21: 5, 35: 2}
for r, v in seed.items():
    Y[r] = Fraction(v)

# Upper zeta transform M_d = sum_{d|r} Y_r.
M = {d: sum((Y[r] for r in D if r % d == 0), Fraction(0)) for d in D}

# Upper Mobius inversion.
Y2 = {
    r: sum((Fraction(mobius_squarefree(m // r)) * M[m]
            for m in D if m % r == 0), Fraction(0))
    for r in D
}
assert Y2 == Y
print("PASS finite divisor zeta/Mobius inversion")

# Check the G976 moment formula against the radical coefficient formula.
alpha = Fraction(13, 10)

def sigma_inv(r):
    return sum((Fraction(1, d) for d in divisors_squarefree(r)), Fraction(0))

A_rad = sum(((alpha * sigma_inv(r) - 1) * Y[r] for r in D), Fraction(0))
A_mom = (alpha - 1) * M[1] + alpha * sum((M[d] / d for d in D if d > 1), Fraction(0))
assert A_rad == A_mom
print("PASS radical-basis A0 equals G976 moment-basis A0")

# Formal one-orbit Hermitian witness: M_d=T exactly on divisors of r0.
r0 = 15
T = Fraction(11, 3)
Mw = {d: (T if r0 % d == 0 else Fraction(0)) for d in D}
Aw = (alpha - 1) * Mw[1] + alpha * sum((Mw[d] / d for d in D if d > 1), Fraction(0))
expected = (alpha * sigma_inv(r0) - 1) * T
assert Aw == expected and Aw != 0
print("PASS one-orbit Hermitian/divisor witness leaves nonzero A0 direction")

print("G1038 FINITE RESONANCE ALGEBRA DIAGNOSTICS PASS")
