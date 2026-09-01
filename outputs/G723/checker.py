from fractions import Fraction as F
from math import gcd

# G723 exact exponent diagnostics.
# P is the main Stage-B scale; DFI conductor Q=P^(1/2), hence Q^2=P exactly.
q_exp = F(1, 2)
assert 2*q_exp == 1

# Strict U1 geometry inherited from Route360/G707.
# G=P^theta, D=P/G=G^a with 4/7<theta<2/3 and 1/2<a<3/4.
for beta_num in range(901, 933):
    beta = F(beta_num, 1600)  # sample the strict beta strip near 9/16..7/12
    if not (F(9,16) < beta < F(7,12)):
        continue
    theta = F(3, 2)/beta - 2
    a = (1-theta)/theta
    assert F(4,7) < theta < F(2,3)
    assert F(1,2) < a < F(3,4)

# Bettin-Chandee optimistic nonzero-frequency benchmark.
# M=N=P^(1/2), frequency length A_f=P^kappa, 0<=kappa<=1.
# Relative to the trivial ||alpha||||beta||||nu||(A_f M N)^(1/2),
# BC term 1 saves P^(-1/40-3*kappa/20), term 2 saves P^(-1/16).
def bc_relative_exponents(kappa):
    term1 = -F(1,40) - F(3,20)*kappa
    term2 = -F(1,16)
    return term1, term2

for k in [F(0), F(1,10), F(1,4), F(1,2), F(3,4), F(1)]:
    e1,e2 = bc_relative_exponents(k)
    assert e1 <= -F(1,40)
    assert e2 == -F(1,16)
    assert max(e1,e2) <= -F(1,40)
# If a later Cauchy square root is paid, this still leaves at least P^(-1/80).
assert F(1,40)/2 == F(1,80)

# Exact reciprocity diagnostic:
# inv(n mod m)/m + inv(m mod n)/n == 1/(mn) mod 1.
def inv(a,m):
    return pow(a, -1, m)

checks = 0
for m in range(2,45):
    for n in range(2,45):
        if gcd(m,n) != 1:
            continue
        lhs_num = inv(n,m)*n + inv(m,n)*m - 1
        assert lhs_num % (m*n) == 0
        checks += 1

# Determinant parametrization diagnostic. If d=r1*n-r2*m and gcd(m,n)=1,
# then r1 == d*n^{-1} (mod m), r2 == -d*m^{-1} (mod n).
det_checks = 0
for m in range(3,25):
    for n in range(3,25):
        if gcd(m,n) != 1:
            continue
        for r1 in range(1,m):
            for r2 in range(1,n):
                d = r1*n-r2*m
                assert (r1 - d*inv(n,m)) % m == 0
                assert (r2 + d*inv(m,n)) % n == 0
                det_checks += 1

# The resulting reciprocal phase has BC frequency equal to the physical
# difference a=u'-u: u*nbar/m + u'*mbar/n = u/(mn)+(u'-u)*mbar/n (mod 1).
phase_checks = 0
for m in range(2,20):
    for n in range(2,20):
        if gcd(m,n) != 1:
            continue
        nb = inv(n,m); mb = inv(m,n)
        for u in range(-5,6):
            for up in range(-5,6):
                # compare numerators after common denominator mn modulo mn
                lhs = u*nb*n + up*mb*m
                rhs = u + (up-u)*mb*m
                assert (lhs-rhs) % (m*n) == 0
                phase_checks += 1

print('G723 exact diagnostics: PASS')
print('Q^2=P exponent identity:', 2*q_exp)
print('BC worst nonzero-frequency saving before root: P^-1/40; after one root: P^-1/80')
print('reciprocity checks:', checks, 'determinant checks:', det_checks, 'phase checks:', phase_checks)
