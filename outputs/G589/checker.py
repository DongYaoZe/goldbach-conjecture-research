from fractions import Fraction

# Binding logarithmic ledger.
fs = Fraction(1,2)
tau_r = Fraction(1,1)
eta = Fraction(5,2)
dyad = Fraction(4,1)
lift = Fraction(1,1)
prime_density = Fraction(-1,1)
C0 = fs + tau_r + eta + dyad + lift + prime_density
assert C0 == 8

# Direct prescribed-J ledger removes unrestricted tau(r) first moment and adds -J.
def prescribed_exp(J):
    return C0 - 1 - J
assert prescribed_exp(8) == -1
assert prescribed_exp(9) == -2
assert not (prescribed_exp(8) < -1)
assert prescribed_exp(9) < -1

# Material-frequency tail: decay 12, three derivative powers, one summation dimension.
tail_decay = 12 - 3 - 1
assert tail_decay == 8
cutoff_log_power = 4
tail_log_exp = -tail_decay * cutoff_log_power
assert tail_log_exp == -32
# Even charging the full C0 restoration leaves far more than L^-1.
assert tail_log_exp + C0 == -24 < -1

# Route117 coverage repair.
A_ep = 3
share_cut = A_ep + 4
assert share_cut == 7
# For the factor-two partition, exact share x <= 4*(scale product).
# x>N/L^7 therefore scale>N/(4L^7), which exceeds N/L^8 once L>4.
for L in (5, 8, 16, 128, 1000):
    assert Fraction(1,4) * Fraction(1, L**7) > Fraction(1, L**8)
# Endpoint error N/L^3 is little-oh of N/L because ratio is L^-2.
assert A_ep > 1

# Unrestricted Z=L^z transition requires L^(8-z/4)=o(L^-1), i.e. z>36.
assert 4*(C0+1) == 36

# Elementary divisor moment inequality for a reasonable exact range; proof is coefficientwise.
for e in range(0,200):
    lhs=(e+1)**2
    rhs=(e+3)*(e+2)*(e+1)//6
    assert lhs <= rhs

print('G589 checker: PASS')
print('C0 =', C0)
print('prescribed J=8 exponent =', prescribed_exp(8))
print('prescribed J=9 exponent =', prescribed_exp(9))
print('material tail exponent =', tail_log_exp, '; after L^8 restoration =', tail_log_exp+C0)
print('Route117 endpoint exponent =', A_ep, '; maintained share cutoff power =', share_cut)
print('unrestricted outer-collar condition: Z=L^z with z>36')
