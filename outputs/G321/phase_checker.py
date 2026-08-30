from fractions import Fraction as F

# G321 exact rational phase checker.  This is not a proof engine; it checks
# the rational boundary arithmetic used in RESULT.md.

S0 = F(17, 33)
TOP = F(9, 17)
DIAG = F(12, 23)
T_AT_S0 = F(1) - F(11, 12) * S0
assert T_AT_S0 == F(19, 36)
assert DIAG + F(11, 12) * DIAG == 1

# Hardest ordinary Baker deficit at the top diagonal.
E2_TOP = TOP + F(11, 12) * TOP
assert E2_TOP == F(69, 68)
assert E2_TOP - 1 == F(1, 68)
# Q^{-1/36}, Q=N^T, gives exactly N^{-1/68} at T=9/17.
assert TOP * F(1, 36) == F(1, 68)

# Route124 raw endpoint polygon is already inside the certified endpoint deletion.
# For alpha >= 1/2, 11 alpha + 2 gamma < 6 implies gamma < 1/4.
assert (F(6) - F(11) * F(1, 2)) / 2 == F(1, 4)

# Route125 central off-zero E1 boundary.
# E1<1 is 14*min(alpha,beta)+19*max(alpha,beta)<17.
# Key exact vertices after alpha>=1/2.
assert (F(17) - F(14) * F(1, 2)) / F(19) == F(10, 19)  # alpha=1/2, beta>=alpha
assert F(17, 33) == F(17, 33)                           # diagonal alpha=beta
assert (F(17) - F(19) * F(3, 5)) / F(14) == F(2, 5)   # alpha=3/5, beta<=alpha

# On alpha+beta=1, E1<1 iff max(alpha,beta)<3/5.
# For alpha>=1/2 this gives 1/2 <= alpha < 3/5.
def e1(alpha, beta):
    m, M = min(alpha, beta), max(alpha, beta)
    return F(7, 10) * (alpha + beta) + F(1, 4) * M + F(3, 20)

def e2(alpha, beta):
    M = max(alpha, beta)
    return F(7, 8) * (alpha + beta) + F(1, 8) * M

assert e1(F(1, 2), F(1, 2)) == F(39, 40)
assert e1(F(1, 2), F(10, 19)) == 1
assert e1(F(17, 33), F(17, 33)) == 1
assert e1(F(3, 5), F(2, 5)) == 1

# In the central region alpha+beta>=1, E1<1 implies E2<1.
# A compact rational-grid consistency check (the algebraic inequality is in RESULT.md).
den = 60
for ia in range(den//2, den + 1):
    alpha = F(ia, den)
    for ib in range(0, den + 1):
        beta = F(ib, den)
        if alpha + beta >= 1 and e1(alpha, beta) < 1:
            assert e2(alpha, beta) < 1

print('ordinary_uncovered_closure_vertices=',
      [(S0, T_AT_S0), (S0, TOP), (TOP, TOP), (DIAG, DIAG)])
print('ordinary_top_diagonal_deficit=', E2_TOP - 1)
print('route124_max_gamma_raw=', F(1, 4), '(strict)')
print('route125_E1_boundary_vertices=',
      [(F(1,2), F(10,19)), (F(17,33), F(17,33)), (F(3,5), F(2,5))])
print('route125_square_root_E1=', e1(F(1,2), F(1,2)))
print('checks=PASS')
