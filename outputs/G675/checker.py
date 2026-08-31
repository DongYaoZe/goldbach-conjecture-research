from fractions import Fraction

# Diagnostic only: exact kernel bookkeeping for literal-diagonal subtraction.
# M = n-1 for a sample prime n.
n = 11
M = n - 1
c = Fraction(M - 1, M)  # literal diagonal coefficient in principal-free energy

# Two distinct physical tuples in the same exact rational-slope fibre.
# For coefficient vector (1,-1), the character packet vanishes identically,
# hence the principal-free character energy is exactly zero.
E_same_slope_difference = Fraction(0)
D_lit = Fraction(2)
F_lit = E_same_slope_difference - c * D_lit
assert F_lit == -2 * c

# If Q_lambda = F_lit + lambda * c * D_lit is to be nonnegative on this vector,
# then lambda >= 1.  Thus positive regularization restores the full literal diagonal.
for lam in [Fraction(0), Fraction(1, 2), Fraction(9, 10)]:
    assert F_lit + lam * c * D_lit < 0
assert F_lit + Fraction(1) * c * D_lit == 0

# A one-tuple packet has F_lit=0 but the principal-free Gauss/root coefficient
# b=e_n(z)+1/(n-1) has |b| >= 1-1/(n-1)>0, so F_lit alone cannot dominate
# the original linear functional with any finite coefficient-uniform constant.
one_tuple_F = c - c
assert one_tuple_F == 0
assert Fraction(M - 1, M) > 0

# Route301 literal-compensation ledger: require J > 6 + E_diag.
def sufficient(J, E_diag):
    return J > 6 + E_diag

assert sufficient(7, 0)          # formal zero-cost conditional branch
assert not sufficient(7, 1)     # actionable positive cost found here
assert sufficient(8, 1)

# Equivalent physical logarithmic exponent after B_eq=6 and effective E_diag cost:
# exponent = (6 + E_diag - J - 2)/2 = (4 + E_diag - J)/2
# for the post-literal largest nonliteral face P L^{-J-2}.
def linear_exp(J, E_diag):
    return Fraction(4 + E_diag - J, 2)

assert linear_exp(7, 0) == Fraction(-3, 2)
assert linear_exp(7, 1) == Fraction(-1, 1)
assert linear_exp(8, 1) == Fraction(-3, 2)

print('literal subtraction algebraic cost E_diag_alg = 0')
print('positive/Cauchy regularization minimum E_diag_plus = 1 on a populated nonliteral slope fibre')
print('J=7: formal E=0 exponent', float(linear_exp(7,0)), '; actionable E=1 exponent', float(linear_exp(7,1)))
print('J=8 with E=1 exponent', float(linear_exp(8,1)))
print('CHECK=PASS')
