from fractions import Fraction
import math

# Guo's explicit optimized family with eta=1/2.
eta = Fraction(1, 2)
beta = Fraction(5, 1)
rho = 5 * eta
gamma = Fraction(5, 2) * (1 + eta)
a = (1 - eta) / 1000
kappa = gamma - 200 * a

assert beta == 5
assert rho == Fraction(5, 2)
assert gamma == Fraction(15, 4)
assert a == Fraction(1, 2000)
assert kappa == Fraction(73, 20)
assert 0 < rho < gamma < beta
assert rho < kappa
assert kappa - rho == Fraction(23, 20)

# With R_N=(log N)^(1/beta), source scales become exact log-N powers.
assert rho / beta == Fraction(1, 2)
assert gamma / beta == Fraction(3, 4)
assert kappa / beta == Fraction(73, 100)
assert (kappa - rho) / beta == Fraction(23, 100)
assert gamma / rho == Fraction(3, 2)

# Diagnostics in s=log log N coordinates. L=log N=e^s.
# Synchronization ratio: (loglog N)^4 / R^kappa = s^4 exp(-73s/100) -> 0.
# LP enlarged-window main product: R^(rho-kappa)=exp(-23s/100) -> 0.
# If a macroscopic h~N were forced into H_R, the source base lower log-scale
# is at least (log N)^(gamma/rho), whose ratio to log N is exp(s/2) -> infinity.
prev_sync = None
prev_lp = None
for s in (20.0, 40.0, 80.0, 160.0):
    sync = s**4 * math.exp(-0.73*s)
    lp = math.exp(-0.23*s)
    direct_base_ratio = math.exp(0.5*s)
    assert direct_base_ratio > 1
    if prev_sync is not None:
        assert sync < prev_sync
        assert lp < prev_lp
    prev_sync, prev_lp = sync, lp

print('ALL G692 EXACT/ASYMPTOTIC DIAGNOSTICS PASSED')
print(f'beta={beta}, rho={rho}, gamma={gamma}, a={a}, kappa={kappa}')
print('rho/beta=1/2, gamma/beta=3/4, kappa/beta=73/100, (kappa-rho)/beta=23/100')
print('direct-shift conflict exponent gamma/rho=3/2 > 1')
