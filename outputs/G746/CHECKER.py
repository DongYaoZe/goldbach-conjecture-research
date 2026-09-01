from fractions import Fraction as F

samples = [F(9,16), F(4,7), F(7,12)]

print('G746 exact exponent diagnostics')
for b in samples:
    lam = 2*b - 1
    nu = F(3,2) - 2*b
    assert lam + nu == F(1,2)
    # Type-II grouped with the smaller Vaughan factor s=N^delta.
    # At maximal delta=nu/2, theta=lam+nu/2.
    theta_max = lam + nu/2
    gap_E1_worst = (nu - theta_max)/2
    # E2 gap is delta/4; for any fixed Vaughan eta>0 this is >=eta/4.
    typeI_base = F(7,2)*b - 1
    typeI_gap_at_eta0 = 1 - typeI_base
    prime_power_exp = 2*b - F(1,4)
    print(f'beta={b}: lambda={lam}, nu={nu}, thetaIImax={theta_max}, '
          f'TII_E1_gap_worst={gap_E1_worst}, TI_base={typeI_base}, '
          f'TI_gap_eta0={typeI_gap_at_eta0}, prime_power_exp={prime_power_exp}')

assert F(7,2)*F(4,7)-1 == 1
assert F(7,2)*F(9,16)-1 < 1
assert F(7,2)*F(7,12)-1 > 1

# Type-II upper safe boundary occurs at lambda=nu/2, i.e. beta=7/12.
b=F(7,12)
lam=2*b-1; nu=F(3,2)-2*b
assert lam == nu/2

# Proper prime powers are power-small throughout the original beta<7/12 strip.
assert 2*F(7,12)-F(1,4) == F(11,12) < 1

print('TYPE_I_FRONTIER=4/7')
print('TYPE_II_FRONTIER=7/12')
print('PRIME_POWER_MAX_EXP=11/12')
print('CHECK=PASS')
