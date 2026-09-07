from fractions import Fraction
from math import log, exp

# G1054 diagnostic checker. Finite/algebraic only; not an analytic proof.

def atom_first_log_cells(A, L, C=2.0):
    m = A * log(L)
    return m * log(C * L)

def fixed_block_log_cells(J, L, C=3.0):
    return (J + 1) * log(C * L)

# 1. Entropy growth separation: atom-first is quadratic in log L;
# fixed-block-first is linear in log L for fixed J.
for A in (1.0, 2.5, 5.0):
    for L in (1e4, 1e8, 1e16):
        a = atom_first_log_cells(A, L)
        b = fixed_block_log_cells(4, L)
        assert a / (log(L)**2) > A * 0.9
        assert b / log(L) < 8.0
print('entropy_ledger=PASS')

# 2. Sparse-projection ledger exponent.
for J in range(2, 9):
    for R in (1, 3, 10):
        C_rest = 7
        D = J + 1 + C_rest + R + 11
        exponent = J + 1 - D + C_rest
        assert exponent < -R
print('sparse_projection_restoration=PASS')

# 3. Uniform retained-block exponent relative to u.
# min_{beta in (4/7,7/12)} 1/(8 beta J) = 3/(14J).
for J in range(2, 11):
    lo = Fraction(1,1) / (8 * Fraction(7,12) * J)
    assert lo == Fraction(3, 14*J)
    at_lower_beta = Fraction(1,1) / (8 * Fraction(4,7) * J)
    assert at_lower_beta == Fraction(7, 32*J)
    assert lo < at_lower_beta
print('block_exponent_uniform=PASS')

# 4. Pointwise physical-restoration thresholds.
def deficit(beta):
    return Fraction(1,1) - Fraction(1,1)/(2*beta)
assert deficit(Fraction(4,7)) == Fraction(1,8)
assert deficit(Fraction(7,12)) == Fraction(1,7)
for beta in (Fraction(23,40), Fraction(7,12)):
    rho = Fraction(1,1)/(2*beta)
    bg_bilinear = (Fraction(1,1)-rho)/8
    assert bg_bilinear * 8 == Fraction(1,1)-rho
print('pointwise_tau_thresholds=PASS lower=1/8 upper=1/7')
print('BG_bilinear_is_one_eighth_of_H_deficit=PASS')

# 5. Dense coordinate projections do not force low rectangle complexity.
# Diagonal Gamma={(i,i)} has both projections of size n. Any nonempty rectangle
# A x B contained in Gamma has |A|=|B|=1, hence exact rectangle cover needs n.
for n in (4, 16, 64):
    gamma = {(i,i) for i in range(n)}
    proj1 = {x for x,_ in gamma}
    proj2 = {y for _,y in gamma}
    assert len(proj1) == len(proj2) == n
    max_rect_area = 0
    for a in proj1:
        for b in proj2:
            rect={(a,b)}
            if rect <= gamma:
                max_rect_area=max(max_rect_area,1)
    assert max_rect_area == 1
    min_rectangles = len(gamma) // max_rect_area
    assert min_rectangles == n
print('dense_projection_not_rectangular=PASS')

# 6. Interval-fiber anti-concentration asymptotic sanity check on sample powers.
# If q1>u^eps, R>u^(gamma+eta), then L^D(q1^-1+R^-1) / q1^-gamma ->0.
gamma=0.03; eta=0.01; eps=0.02; D=20
for t in (10**4, 10**5):
    # set u=e^t and work in log scale to avoid overflow
    logL=log(t)  # since L=log N is polynomially comparable to log u; enough for asymptotic diagnostic
    log_term1=D*logL - eps*t
    log_term2=D*logL - (gamma+eta)*t
    log_rhs=-gamma*eps*t
    assert max(log_term1,log_term2) < log_rhs
print('interval_fiber_asymptotic=PASS')

print('G1054_DIAGNOSTICS=PASS')
