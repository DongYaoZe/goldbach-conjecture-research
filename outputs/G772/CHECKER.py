from fractions import Fraction

beta = Fraction(4,7)
lam = 2*beta - 1
nu = Fraction(3,2) - 2*beta
assert lam == Fraction(1,7)
assert nu == Fraction(5,14)
assert lam + nu == Fraction(1,2)

# Physical Type-I endpoint (eta=0): P^(3/2) R = N.
EI0 = Fraction(3,2)*beta + lam
assert EI0 == 1

# Type-II fixed-numerator Irving exponents after grouping theta=lambda+delta.
# E1 = beta + 1/4 + theta/2 ; E2 = beta/2 + 3/4 - theta/4.
def E1(delta):
    theta = lam + delta
    return beta + Fraction(1,4) + theta/Fraction(2,1)

def E2(delta):
    theta = lam + delta
    return beta/Fraction(2,1) + Fraction(3,4) - theta/Fraction(4,1)

assert E1(0) == Fraction(25,28)   # already power-safe at lower edge
assert E2(0) == 1                 # critical lower edge
assert 1-E1(nu/Fraction(2,1)) == Fraction(1,56)

# Polylog Vaughan parameter U=(log N)^A.
A = Fraction(14,5)
# Type-II dangerous branch gains U^{-1/4} = L^{-A/4}.
typeII_u_gain = -A/Fraction(4,1)
assert typeII_u_gain == Fraction(-7,10)

# Explicit endpoint log ledger used in RESULT.
# Prescribed J=7 one-count mass: -7.
# Conservative full linear restoration: +3.
# Type-I small-factor mass U: +A.
# The worst W3 log cancels the 1/log G projector recovery: net 0.
typeI_log = Fraction(-7,1) + Fraction(3,1) + A
assert typeI_log == Fraction(-6,5)

# Type-II replay: prescribed residual -7, restoration +3,
# explicit weighted Irving/Vaughan divisor-completion budget +7/2,
# and the lower-edge U^{-1/4} gain -7/10.
typeII_log = Fraction(-7,1) + Fraction(3,1) + Fraction(7,2) + typeII_u_gain
assert typeII_log == Fraction(-6,5)

# Proper giant-prime powers remain power-negligible.
prime_power_exp = beta + lam + nu/Fraction(2,1)
assert prime_power_exp == Fraction(25,28)
assert prime_power_exp < 1

print('beta=', beta)
print('lambda=', lam, 'nu=', nu)
print('Type-I power endpoint=', EI0)
print('Type-II E1(delta=0)=', E1(0), 'E2(delta=0)=', E2(0))
print('Type-II E1 worst deficit=', 1-E1(nu/Fraction(2,1)))
print('U log exponent A=', A, 'Type-II U gain=', typeII_u_gain)
print('restored Type-I log exponent=', typeI_log)
print('restored Type-II edge log exponent=', typeII_log)
print('prime-power N exponent=', prime_power_exp)
assert typeI_log < -1
assert typeII_log < -1
print('ALL_G772_LEDGER_CHECKS_PASSED')
