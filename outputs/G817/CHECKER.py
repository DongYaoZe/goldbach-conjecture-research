from fractions import Fraction

beta = Fraction(4, 7)
lambda_ = 2 * beta - 1
nu = Fraction(3, 2) - 2 * beta

assert lambda_ == Fraction(1, 7)
assert nu == Fraction(5, 14)
assert lambda_ + nu == Fraction(1, 2)

# Endpoint Type-I power identity P^(3/2) R = N.
typeI_power = Fraction(3, 2) * beta + lambda_
assert typeI_power == 1

# Proper giant-prime powers inherited endpoint exponent.
proper_power = beta + lambda_ + nu / 2
assert proper_power == Fraction(25, 28) < 1

# Corrected fixed-log exponents for U=L^u.
def eI(u):
    # residual -7, hard-Lambda Type-I completion +1,
    # full linear restoration +3, short-factor mass +u.
    return -7 + 1 + 3 + u

def eII(u):
    # residual -7, restoration +3, source +7/2,
    # hard-Lambda weighted Cauchy +1/2, giant-prime projector -1,
    # lower-edge saving -u/4.
    return Fraction(-7) + 3 + Fraction(7, 2) + Fraction(1, 2) - 1 - u / 4

u_opt = Fraction(8, 5)
assert eI(u_opt) == Fraction(-7, 5)
assert eII(u_opt) == Fraction(-7, 5)
assert eI(u_opt) < -1
assert eII(u_opt) < -1

# Exact balance condition.
assert eI(u_opt) == eII(u_opt)

# The old candidate choice u=14/5 fails Type I once hard-Lambda is restored.
u_old = Fraction(14, 5)
assert eI(u_old) == Fraction(-1, 5)
assert eI(u_old) > -1

# Any 0<u<2 gives strict Type-I saving beyond N/L;
# at u=2 Type I is only the N/L boundary.
assert eI(Fraction(2)) == -1
assert eI(Fraction(1)) < -1

# Worst W4 Type-II edge is strict for every u>0.
assert eII(Fraction(1, 100)) < -1
assert eII(Fraction(0)) == -1

# Other promoted constant-long-variable Type-II pieces are safely smaller:
# residual -7 + restoration 3 + source 3/2 + hard-Lambda 1/2 = -2,
# before any projector or S^(-1/4) gain.
other_tii_base = Fraction(-7) + 3 + Fraction(3, 2) + Fraction(1, 2)
assert other_tii_base == -2

print("G817_DIAGNOSTICS_PASS")
print("beta=", beta)
print("lambda=", lambda_, "nu=", nu)
print("u_opt=", u_opt)
print("TypeI_log=", eI(u_opt))
print("TypeII_log=", eII(u_opt))
print("old_u_TypeI_log=", eI(u_old))
print("proper_power=", proper_power)
