from fractions import Fraction as F

KAPPA = F(7, 32)
PEAK = F(25, 128)
S0 = F(1, 9)
SSTAR = F(147, 1280)
DELTA = F(1, 10_000_000)
LEVEL_SHRINK = F(1, 100_000_000)
SOURCE_EPS = LEVEL_SHRINK / 20
A_FINAL = F(4_377_637, 2_500_000)


def legal(nu, A, B, C):
    return (
        A < nu
        and 2 * nu + B + 2 * C < 1
        and KAPPA + nu + A + 5 * B + 2 * C < 2
        and 2 * KAPPA * (nu + C - B) + nu + A + 5 * B + 2 * C < 2
    )


# 1. Exact derivation of the three strong-transfer branches.
for ti in range(1, 196):
    t = F(ti, 1000)
    b2 = (1 + t) / 2
    b3 = 1 - KAPPA / 2 - 3 * t / 2
    b4 = (2 - (3 - 4 * KAPPA) * t) / (2 * (1 + KAPPA))
    assert b3 == F(57, 64) - 3 * t / 2
    assert b4 == (32 - 34 * t) / 39
    assert b2 == (1 + t) / 2


# 2. G901's claimed complete polytope is genuinely incomplete in its physical s-range.
# s=14/125 is in [1/9,25/128]. Theta=(1+s)/2 is the physical first anatomy branch.
s = F(14, 125)
theta = F(139, 250)
nu = F(1, 50)
R = theta - s
assert R == F(111, 250)
# Legal source assignment omitted by G901's residual-only-Q1/Q3 parametrization:
# exposed prime s goes to Q2; residual d=d2*d3 with exponents 1/20 and R-1/20.
A = F(0)
B = s + F(1, 20)
C = R - F(1, 20)
assert A + B + C == theta
assert legal(nu, A, B, C)
# Restricted G901 assignments are impossible:
# exposed in Q1 => A>=s>nu.
assert s > nu
# exposed in Q2 => A=r<nu from P1, but P2 forces r>nu exactly.
# P2 = 2nu+s+2(R-r)<1 => r>(2nu+s+2R-1)/2 = nu.
forced_q2 = (2 * nu + s + 2 * R - 1) / 2
assert forced_q2 == nu
# exposed in Q3 => P1 r<nu, P2 forces r>19/250 > nu.
forced_q3 = (2 * nu + 2 * (R + s) - 1) / 2
assert forced_q3 == F(19, 250) > nu


# 3. Strict compact repair core.
s_lo = S0 + DELTA
s_hi = SSTAR - 3 * DELTA
assert s_lo < s_hi
# At the top s endpoint, the shrunken v interval remains nonempty.
vlo_top = (1 - s_hi) / 11 + DELTA
vhi_top = PEAK - s_hi - DELTA
assert vlo_top < vhi_top
# Entire core is below the anatomy balance point by a fixed amount.
assert s_hi + vhi_top == PEAK - DELTA
# v<s throughout.
assert PEAK - s_lo - DELTA < s_lo
# Old-level coverage of every physical second prime v<s on these s-cells,
# even after the fixed literal source level shrink.
old_all_p_margin = (1 - 5 * s_hi) / 2 - LEVEL_SHRINK
assert old_all_p_margin > F(1, 5)
# Strong residual Q3 is positive at the worst medium exponent with the G851 epsilon hierarchy.
q3_margin = (1 - (PEAK - DELTA)) / 2 - F(1, 3) - 14 * SOURCE_EPS
assert q3_margin > F(1, 16)
# No-medium reserve remains positive.
assert F(2, 3) - F(153, 256) == F(53, 768) > 0


# 4. Final fixed-a support and outer-L simplification.
U = 1 / A_FINAL
b = 2 * U - 1
assert U < F(29, 50)
assert b > s_hi


# 5. Simple finite Buchstab/set-inclusion diagnostics.
# S(A,p) <= S(A,Y) whenever Y<p, since P(Y) divides P(p).
primes = [2, 3, 5, 7, 11, 13, 17, 19]
Aset = list(range(1, 400))

def sift(z):
    ps = [p for p in primes if p < z]
    return [n for n in Aset if all(n % p for p in ps)]

for Y, p in [(3, 5), (5, 11), (7, 17), (11, 19)]:
    assert set(sift(p)).issubset(set(sift(Y)))

print("G958 EXACT CHECKER PASS")
print("polytope_omission_witness", s, theta, nu, A, B, C)
print("compact_delta", DELTA)
print("level_shrink", LEVEL_SHRINK, "source_eps", SOURCE_EPS)
print("old_all_p_margin", old_all_p_margin, float(old_all_p_margin))
print("q3_margin", q3_margin, float(q3_margin))
print("support_margin", F(29, 50) - U, float(F(29, 50) - U))
print("finite checks are diagnostic; algebra in RESULT is controlling")
