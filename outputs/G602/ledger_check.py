from fractions import Fraction

unrestricted = Fraction(1,2) + 1 + 1 + 2 + 1 - 1
prescribed_base = Fraction(1,2) + 1 + 2 + 1 - 1
print('unrestricted_C0=', unrestricted)
print('prescribed_before_density=', prescribed_base)
for J in range(1,8):
    e = prescribed_base - J
    print('J',J,'exponent',e,'little_o_N_over_L', e < -1)
assert unrestricted == Fraction(9,2)
assert prescribed_base == Fraction(7,2)
assert prescribed_base - 5 == Fraction(-3,2)
assert not (prescribed_base - 4 < -1)
print('PASS')
