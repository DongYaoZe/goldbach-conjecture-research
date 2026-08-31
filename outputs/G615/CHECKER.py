from fractions import Fraction as F
from math import gcd

# G615 exact algebra/exponent diagnostics. These checks are diagnostic only.

# 1. Affine determinant identity on a reduced gcd-e row.
a0, q0, c0, B0 = 6, 5, 7, 7
N0 = a0 * B0 - q0 * c0
assert N0 == 7
for j1 in range(0, 6):
    for j2 in range(0, 6):
        q1, q2 = q0 + a0 * j1, q0 + a0 * j2
        B1, B2 = B0 + c0 * j1, B0 + c0 * j2
        assert q2 * B1 - q1 * B2 == N0 * (j2 - j1)
        for k in range(0, 10):
            b1, b2 = B1 + q1 * k, B2 + q2 * k
            assert q2 * b1 - q1 * b2 == N0 * (j2 - j1)

# 2. Cross-conductor incidence: if ell>K_R and (q1,ell)=1,
#    b1=B1+q1*k=0 mod ell has at most one physical k.
q1, B1, ell, KR = 11, 14, 23, 10
hits = [k for k in range(KR) if (B1 + q1 * k) % ell == 0]
assert hits == [5]
assert gcd(q1, ell) == 1 and ell > KR

# 3. In the cross-unit/disjoint-prime core,
# gcd(q2*p1,q1*p2)=gcd(q1,q2).
q1, q2, p1, p2 = 35, 77, 13, 17
assert gcd(p1, q1*q2*p2) == 1
assert gcd(p2, q1*q2*p1) == 1
assert gcd(q2*p1, q1*p2) == gcd(q1, q2) == 7

# 4. Blomer-Milicevic Corollary-2 progression-scale mismatch.
theta = F(7, 64)
bm_prog = (1 - 4 * theta) / 3
actual_prog_lower = F(5, 6)
assert bm_prog == F(3, 16)
assert actual_prog_lower - bm_prog == F(31, 48)
# Even Ramanujan theta=0 only reaches exponent 1/3.
assert actual_prog_lower - F(1, 3) == F(1, 2)

# 5. Naive low-gcd CRT completion gap in K-units.
# lcm(d1,d2)^(1/2)/K_R >= Q*K^(-gamma/2)/K,
# and K<=Q^(1/6) means Q>=K^6, hence >=K^(5-gamma/2).
for gamma in (F(1, 10), F(1, 2), F(9, 10)):
    gap = 5 - gamma / 2
    assert gap > F(9, 2)

# 6. Cross-incidence restoration at the exact hostile top R=Q.
# A0=Q/K. Trivial mean square A0*R*K^2; cross incidence A0^2*K^2.
Q, K, R = 10**6, 100, 10**6
A0 = Q // K
trivial = A0 * R * K**2
cross = A0**2 * K**2
assert trivial // cross == K

print("affine_determinant=PASS")
print("cross_conductor_one_k=PASS")
print("cross_unit_coefficient_gcd=PASS")
print("BM_progression_exponent=3/16 actual_step>=5/6 gap=31/48")
print("CRT_gap_K_exponent=5-gamma/2 (>9/2 for gamma<1)")
print("cross_incidence_gain=K^-1 at R=Q; K^(-1+o(1)) on top collar")
print("checks=PASS")
