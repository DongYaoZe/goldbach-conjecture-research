from fractions import Fraction as F

beta = F(4, 7)
lambda_ = 2*beta - 1
nu = F(3, 2) - 2*beta

assert lambda_ == F(1, 7)
assert nu == F(5, 14)
assert lambda_ + nu == F(1, 2)

# Direct physical Irving Type-II geometry: L1=R=N^lambda, M1=G=N^nu.
E1 = beta + F(1, 4) + lambda_/2
E2 = beta/2 + F(3, 4) - lambda_/4
assert E1 == F(25, 28)
assert E2 == 1
assert 1-E1 == F(3, 28)
assert 1-E2 == 0

# Weighted hard-Lambda + explicit Fouvry-Shparlinski replay.
# Critical off-diagonal amplitude after fixed-r Cauchy:
# P^(1/2) R^(1/4) G^(3/2); then residual l1 mass contributes R.
critical_power = beta/2 + F(5,4)*lambda_ + F(3,2)*nu
assert critical_power == 1

# Diagonal / harmless branch after summing residual mass.
diag_power = beta + lambda_ + nu/2
assert diag_power == F(25, 28)
assert diag_power < 1

# Endpoint Type-I warning if a genuine Vaughan small factor U=N^eta is opened.
# Limiting eta=0 is exactly critical; any fixed eta>0 is supercritical.
typeI_limit = F(7,2)*beta - 1
assert typeI_limit == 1

# Fixed-log ledger on the critical direct-Type-II branch:
# -7 prescribed residual density
# +3 certified full linear restoration
# +1/2 hard Lambda weighted-Cauchy norm
# +1/2 explicit completion logarithm after the square root
# -1 giant-prime pair density after the square root
log_exp = F(-7) + F(3) + F(1,2) + F(1,2) - F(1)
assert log_exp == F(-4)
assert log_exp < -1

print('G910_DIAGNOSTICS_PASSED')
print('beta=', beta)
print('lambda=', lambda_, 'nu=', nu)
print('direct_TypeII_E1=', E1, 'direct_TypeII_E2=', E2)
print('critical_power=', critical_power)
print('diagonal_power=', diag_power)
print('restored_log_exponent=', log_exp)
