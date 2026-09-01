from fractions import Fraction

# G851 finite/exact diagnostics. These checks support the symbolic proof in RESULT.md;
# they do not prove an infinite theorem by computation.

THETA = Fraction(7, 32)
S_MIN = Fraction(1, 9)
S_MAX = Fraction(19, 96)
S_BAL = Fraction(25, 128)
V_MAX = Fraction(153, 256)
E = Fraction(1, 1000)          # representative small source epsilon
C = 20                         # explicit margin reserve in vartheta_* = vartheta-C*epsilon
ETA = 4 * E                    # Heath-Brown medium threshold


def vtheta(s):
    f1 = (1 + s) / 2
    f2 = (32 - 34*s) / 39
    f3 = Fraction(57, 64) - Fraction(3, 2)*s
    return min(f1, f2, f3)


def grid(a, b, n=2001):
    for i in range(n):
        yield a + (b-a)*Fraction(i, n-1)

# 1. Anatomy function and exact endpoints.
assert vtheta(S_BAL) == V_MAX
assert vtheta(S_MAX) == Fraction(19, 32)
assert vtheta(S_MAX) - S_MAX == Fraction(19, 48)
for s in grid(S_MIN, S_MAX):
    assert vtheta(s) <= V_MAX
    assert vtheta(s) - s >= Fraction(19, 48)

# 2. Repaired Type-II range: nu in [4e, 1/3-4e].
# D1 exponent = nu-2e; D3 exponent = vartheta_*-s-nu+2e.
d1_min = ETA - 2*E
assert d1_min > 0

d3_floor = Fraction(19, 48) - (Fraction(1, 3)-ETA) - (C-2)*E
assert d3_floor > 0

# The three source inequalities after retaining the previously suppressed epsilon terms.
# Condition (L2): 2*v_* - s + 4e < 1 - 8e.
l2_margin = (2*C - 12)*E
assert l2_margin > 0

# Condition (L3): allow one extra epsilon for N_target^theta <= x^(theta+epsilon).
# theta + 2*v_* + 3s + 3e < 2 - 15e.
l3_margin = (2*C - 18)*E
assert l3_margin > 0

# Condition (L4): exact extra epsilon term is (4theta+2)e.
l4_margin = (2*(1+THETA)*C - (4*THETA + 17))*E
assert l4_margin > 0

# Direct grid check of all three inequalities, using the worst target-scale +epsilon in L3.
type2_cells = 0
for s in grid(S_MIN, S_MAX, 601):
    vt = vtheta(s)
    vs = vt - C*E
    for nu in grid(ETA, Fraction(1, 3)-ETA, 251):
        d1 = nu - 2*E
        d3 = vs - s - nu + 2*E
        assert d1 > 0 and d3 > 0
        L2 = 2*nu + s + 2*d3
        L3 = THETA + E + nu + d1 + 5*s + 2*d3
        L4 = 2*THETA*(nu + d3 - s) + nu + d1 + 5*s + 2*d3
        assert L2 < 1 - 8*E
        assert L3 < 2 - 15*E
        assert L4 < 2 - 15*E
        type2_cells += 1

# 3. Complementary two-large branch.
# At most 10 residual factors, each < x^eta, so M <= x^(10eta)=x^(40e).
mexp = 10*ETA
assert mexp == 40*E
large_min = Fraction(1, 3) - ETA
assert large_min >= 3*E
rhs_double_divisor = (1-mexp)*(Fraction(2, 3)-3*E)
lhs_total_modulus = V_MAX - C*E
assert lhs_total_modulus < rhs_double_divisor
fallback_margin = rhs_double_divisor - lhs_total_modulus

# 4. Separation lemma applicability to the total modulus.
# Lower factor ell has s>1/9; upper total modulus <0.6 for the chosen reserve.
assert S_MIN > Fraction(1, 100)
assert lhs_total_modulus < Fraction(3, 5)

# 5. Prime-power error has a fixed power saving over RQ~N in the entire paper range.
# Ratios are R^{-1/2} + Q^{-1/2}; rho>21/50 and 1-rho>1/2.
rho_min = Fraction(21, 50)
rho_max = Fraction(1, 2)
pp_saving = min(rho_min/2, (1-rho_max)/2)
assert pp_saving == Fraction(21, 100)

# 6. Cutoff-freezing +1 term is power-small: Y^2 <= N^(19/48).
assert 2*S_MAX == Fraction(19, 48) < 1

print('G851 EXACT/EXPONENT DIAGNOSTICS PASS')
print('theta', THETA)
print('vtheta_balance_s', S_BAL, 'vtheta_max', V_MAX)
print('min_vtheta_minus_s', Fraction(19, 48))
print('representative_epsilon', E, 'C', C, 'eta', ETA)
print('D1_min_exponent', d1_min)
print('D3_floor_exponent', d3_floor)
print('L2_margin', l2_margin)
print('L3_margin', l3_margin)
print('L4_margin', l4_margin)
print('two_large_fallback_margin', fallback_margin)
print('prime_power_fixed_saving_exponent_at_least', pp_saving)
print('typeII_grid_cells', type2_cells)
print('finite checks are diagnostic only; symbolic inequalities are proved in RESULT.md')
