from fractions import Fraction
from math import gcd

# 1. Exact periodic inverse identity r -> r + b q.
count = 0
for q in range(2, 80):
    for b in range(0, 5):
        for m in range(1, q + 1):
            r = b*q + m
            if gcd(m, q) != 1:
                continue
            assert gcd(r, q) == 1
            assert pow(r, -1, q) == pow(m, -1, q)
            count += 1

# 2. Benchmark exact rational ledger.
beta = Fraction(10, 19)
tau = Fraction(1, 4)
rho = beta - tau
lam_R = Fraction(1, 2) - rho
lam_P = Fraction(1, 2) - tau
assert rho == Fraction(21, 76)
assert lam_R == Fraction(17, 76)
assert lam_P == Fraction(1, 4)
assert lam_P - lam_R == Fraction(1, 38)
E_A_entry = rho + Fraction(15, 16) * (tau + rho)
assert E_A_entry == Fraction(117, 152)
assert 1 - E_A_entry == Fraction(35, 152)

# 3. Rational grid guardrail for Route149 candidate long-r components.
# Candidate union:
# (3b-3/2, 2-3b) U (4b-2, 3/2-2b), 1/2<b<7/12.
# Long-r gap requires tau < gamma < rho=beta-tau.
checks = 0
for bnum in range(301, 350):
    beta = Fraction(bnum, 600)  # (1/2, 7/12)
    if not (Fraction(1,2) < beta < Fraction(7,12)):
        continue
    for tnum in range(1, 350):
        tau = Fraction(tnum, 600)
        in1 = 3*beta - Fraction(3,2) < tau < 2 - 3*beta
        in2 = 4*beta - 2 < tau < Fraction(3,2) - 2*beta
        if not (in1 or in2):
            continue
        rho = beta - tau
        if not tau < rho:
            continue
        # Direct trivial bad-descent exponent in long-r side (R is max).
        assert 2*beta - tau < 1
        # Scan gamma points in the nominal gap.
        for k in range(1, 10):
            gamma = tau + Fraction(k, 10)*(rho - tau)
            assert tau < gamma < rho
            if 3*tau >= gamma:
                E = rho + Fraction(15,16)*tau + Fraction(15,16)*gamma
            else:
                E = rho + Fraction(1,2)*tau + gamma
            assert E < 1, (beta, tau, gamma, E)
            checks += 1

print('periodic inverse identities checked:', count)
print('benchmark gap:', lam_R, lam_P, 'width', lam_P-lam_R)
print('benchmark worst periodic-FS exponent:', E_A_entry, 'saving', 1-E_A_entry)
print('Route149 candidate long-r grid checks:', checks)
print('all checks: OK')
