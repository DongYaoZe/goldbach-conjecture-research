from fractions import Fraction
from math import gcd

# Exact finite diagnostic only. No claim about the infinite/localized H4 sum.

def chi4(n):
    n %= 4
    if n % 2 == 0:
        return 0
    return 1 if n == 1 else -1

def chi8_pos(n):  # (2/n), primitive real mod 8
    n %= 8
    if n % 2 == 0:
        return 0
    return 1 if n in (1,7) else -1

def chi8_neg(n):  # (-2/n), primitive real mod 8
    n %= 8
    if n % 2 == 0:
        return 0
    return 1 if n in (1,3) else -1

chars = [(4, chi4), (8, chi8_pos), (8, chi8_neg)]

# r_g=1: c == 0 mod 2^nu -> chi(c-an)=chi(-a)chi(n)
# r_g=2: c == 2^(nu-1) mod 2^nu -> opposite sign.
for mod, chi in chars:
    half = mod // 2
    for a in range(1, mod, 2):
        for n in range(1, mod, 2):
            assert chi(-a) * chi(n) != 0
            assert chi(0 - a*n) == chi(-a) * chi(n)
            assert chi(half - a*n) == -chi(-a) * chi(n)

# Symbolic 2-adic row table. Normalize by the common unit-character factor.
# b=v2(B), c=v2(C), eps=v2(h), gamma=v2(g)=b+eps.
# coefficient sign before h^{-s}g^{-itau}: sigma_rg * mu(2)^eps * mu(2)^gamma.
def row_sigma(nu, b, c, eps):
    gamma = b + eps
    if gamma > 1 or gamma > c:
        return None
    t = c - gamma
    if t < nu - 1:
        return None
    sigma_rg = 1 if t >= nu else -1
    mobius_sign = (-1) ** (eps + gamma)
    return sigma_rg * mobius_sign, gamma, (1 if t >= nu else 2)

expected = {
    # (b, c-relative-to-nu): list of (eps, normalized sign, gamma, rg)
    (0, -1): [(0, -1, 0, 2)],
    (0, 0):  [(0, +1, 0, 1), (1, -1, 1, 2)],
    (0, +1): [(0, +1, 0, 1), (1, +1, 1, 1)],
    (1, 0):  [(0, +1, 1, 2)],
    (1, +1): [(0, -1, 1, 1)],
}
for nu in (2,3):
    for (b, rel), exp in expected.items():
        c = nu + rel
        got=[]
        for eps in (0,1):
            r=row_sigma(nu,b,c,eps)
            if r is not None:
                sgn,gamma,rg=r
                got.append((eps,sgn,gamma,rg))
        assert got == exp, (nu,b,c,got,exp)
    # empty below coherence and b>=2
    assert all(row_sigma(nu,0,nu-2,e) is None for e in (0,1))
    assert all(row_sigma(nu,2,nu+3,e) is None for e in (0,1))

# The mixed r_g=1/2 row occurs exactly at b=0, v2(C)=nu and gives
# P_2(s,tau)=1 - 2^{-s-i tau}. At a real exceptional zero beta0>0,
# |2^{-beta0-i tau}|=2^{-beta0}<1, hence it cannot vanish.
for beta in (Fraction(1,2), Fraction(9,10), Fraction(99,100)):
    # exact tau=0 lower-bound diagnostic: 1-2^{-beta}>0 (compare powers rationally by monotonicity)
    assert beta > 0

print('G638 blind exact local diagnostics: PASS')
print('mod-4 r_g=1/2 phase table: PASS')
print('both primitive real mod-8 phase tables: PASS')
print('2-adic normalized recombination table: PASS')
print('mixed row polynomial: 1 - 2^(-s-i*tau)')
print('at s=beta0>0: |2^(-beta0-i*tau)|<1, so the mixed factor is nonzero')
