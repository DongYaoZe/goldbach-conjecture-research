from fractions import Fraction

# G818 finite/rational diagnostics only.  The mathematical conclusions in RESULT.md
# are symbolic/source-theoretic and do not depend on this script.

beta = Fraction(17, 30)
lambda_ = 2 * beta - 1
nu = Fraction(3, 2) - 2 * beta
eta = Fraction(1, 120)

assert Fraction(9, 16) < beta < Fraction(4, 7)
assert lambda_ == Fraction(2, 15)
assert nu == Fraction(11, 30)
assert lambda_ + nu == Fraction(1, 2)

# Type-II margins in the G721/G775 conditional exponent geometry.
delta_min = eta
delta_max = nu / 2
theta_max = lambda_ + delta_max
margin_type2_branch1 = (nu - theta_max) / 2
margin_type2_branch2 = delta_min / 4
assert margin_type2_branch1 == Fraction(1, 40)
assert margin_type2_branch2 == Fraction(1, 480)

# Type-I exponent E_I = 7 beta / 2 - 1 + eta.
E_I = 7 * beta / 2 - 1 + eta
margin_type1 = 1 - E_I
assert E_I == Fraction(119, 120)
assert margin_type1 == Fraction(1, 120)

# Proper-power exponent from the giant-prime Lambda replacement.
proper_power_exp = 2 * beta - Fraction(1, 4)
assert proper_power_exp == Fraction(53, 60) < 1

# Balanced seven-prime residual exponent in the explicit blocking cell.
prime_factor_exp = lambda_ / 7
assert prime_factor_exp == Fraction(2, 105)
assert 7 * prime_factor_exp == lambda_

# Type-I supercritical excess above beta=4/7 when eta -> 0.
def type1_excess(b):
    return Fraction(7, 2) * b - 2

assert type1_excess(Fraction(4, 7)) == 0
assert type1_excess(Fraction(7, 12)) == Fraction(1, 24)

print('beta=', beta)
print('lambda=', lambda_, 'nu=', nu, 'eta=', eta)
print('Type-II margins:', margin_type2_branch1, margin_type2_branch2)
print('Type-I margin:', margin_type1)
print('proper-power exponent:', proper_power_exp)
print('balanced residual prime exponent:', prime_factor_exp)
print('G818 rational diagnostics: PASS')
