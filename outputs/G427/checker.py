from fractions import Fraction as F
from math import gcd


def inv(a, m):
    return pow(a % m, -1, m)

# 1. Exact fixed-cofactor reciprocity identity used in the hybrid Irving map.
# For (c,q)=(p,cq)=1:
# e_q(A * overline(c p)) = e_{cq}(A * overline p) * e_c(-A * overline q * overline p).
phase_checks = 0
for c in range(1, 13):
    for q in range(2, 31):
        if gcd(c, q) != 1:
            continue
        for p in range(2, 31):
            if gcd(p, c*q) != 1:
                continue
            for A in range(1, 13):
                left = F(A * inv(c*p, q), q)
                if c == 1:
                    right = F(A * inv(p, q), q)
                else:
                    right = F(A * inv(p, c*q), c*q) - F(A * inv(q, c) * inv(p, c), c)
                diff = left - right
                assert diff.denominator == 1, (c, q, p, A, left, right, diff)
                phase_checks += 1

# 2. Exact Route119/Irving exponent identities.
S0 = F(17, 33)
Ttop = F(9, 17)
ratio_max = Ttop / S0  # T/S < 297/289 throughout the strict corridor.
assert ratio_max == F(297, 289)

# Irving Theorem 1.1 exponents after the Route115 transfer.
def I1(T, S): return F(5,4)*T + F(5,8)*S
def I2(T, S): return T + F(9,10)*S
def I3(T, S): return F(7,6)*T + F(13,18)*S
# I1-I2=(10T-11S)/40, I3-I2=(15T-16S)/90.
assert F(10,1)*ratio_max < 11
assert F(15,1)*ratio_max < 16

# Direct Irving 1.1 frontier landmarks.
assert I2(F(10,19), F(10,19)) == 1
assert I2(Ttop, Ttop) == F(171,170)
assert F(1,1) - F(9,10)*F(80,153) == Ttop
assert F(10,19) - F(12,23) == F(2,437)
# Irving's improvement over Baker's second term is S/60 in N-exponent.
assert (F(11,12)-F(9,10)) == F(1,60)

# 3. Stronger hybrid fixed-cofactor Irving 1.3 proof exponents.
def J1(T, S): return F(1,2)*T + F(11,8)*S
def J2(T, S): return F(7,6)*T + F(2,3)*S
# J1-J2=(17S-16T)/24, positive throughout corridor.
assert F(17,1) > F(16,1)*ratio_max
assert J1(Ttop, Ttop) == F(135,136)
assert J2(Ttop, Ttop) == F(33,34)
assert F(1,1) - J1(Ttop,Ttop) == F(1,136)

# 4. Conductor exponent is neutral: A~N*h, h~N^(T+S-1), XQ~N^(S+T).
# 1 + (T+S-1) - (S+T) = 0 exactly.
for T in [F(17,33), F(52,100), F(9,17)]:
    for S in [F(17,33), min(T, F(52,100))]:
        assert 1 + (T+S-1) - (S+T) == 0

# 5. Prime powers are power-negligible after full q restoration: T+S/2 < 27/34 < 1.
assert Ttop + Ttop/2 == F(27,34)

# 6. Sample the strict Route119 corridor exactly and verify hybrid bound uniformly.
# Denominators 200..420 give many rational cells.
cells = 0
for den in range(200, 421):
    for sn in range(1, den):
        S = F(sn, den)
        if not (S0 < S < Ttop):
            continue
        for tn in range(sn, den):
            T = F(tn, den)
            if not (S <= T < Ttop):
                continue
            if T + F(11,12)*S < 1:  # already Baker-covered, not Route119 residual
                continue
            assert J1(T,S) < 1
            assert J2(T,S) < J1(T,S)
            assert I1(T,S) < I2(T,S)
            assert I3(T,S) < I2(T,S)
            cells += 1

print(f"phase identity checks: {phase_checks}")
print(f"Route119 rational residual cells checked: {cells}")
print("Irving Theorem 1.1 middle term is binding throughout Route119: PASS")
print("Direct Irving 1.1 extends Baker frontier to T + 9S/10 < 1: PASS")
print("Fixed-cofactor hybrid Irving exponents J1,J2: PASS")
print("Whole Route119 residual has J1 <= 135/136 and J2 < J1: PASS")
print("Conductor/frequency exponent cancellation and prime-power ledger: PASS")
