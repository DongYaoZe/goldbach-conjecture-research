from fractions import Fraction as F
import math

beta = F(5, 1)
rho = F(5, 2)
gamma = F(15, 4)
a = F(1, 2000)
kappa = gamma - 200 * a

assert kappa == F(73, 20)
assert F(0) < rho < F(5)
assert F(201, 100) < gamma < beta
assert rho < gamma
assert rho < kappa
assert gamma - 200 * a - rho == F(23, 20)
assert rho / beta == F(1, 2)
assert gamma / beta == F(3, 4)
assert kappa / beta == F(73, 100)
assert (kappa - rho) / beta == F(23, 100)
assert gamma / rho == F(3, 2)

# Guo chooses epsilon_b sufficiently small after fixing a.  The concrete
# sample below is only a consistency diagnostic, not a replacement for the
# source's existential fixed choice.
eps_b = F(1, 200)
assert eps_b < F(1, 100)
assert a < (1 - eps_b) / 200
assert 1 - eps_b - 2 * a > 0

print(f"beta={beta}")
print(f"rho={rho}")
print(f"gamma={gamma}")
print(f"a={a}")
print(f"kappa={kappa}")
print(f"gamma-200a-rho={gamma - 200*a - rho}")
print(f"rho/beta={rho/beta}")
print(f"gamma/beta={gamma/beta}")
print(f"kappa/beta={kappa/beta}")
print(f"(kappa-rho)/beta={(kappa-rho)/beta}")
print(f"gamma/rho={gamma/rho}")
print("sample epsilon_b compatibility=PASS")

# Diagnostics only.  Let L=log N.  The synchronization ratio is bounded by
# L^{-73/100}(L^{1/2}+O(log L)+O((log L)^4)); the direct-shift conflict has
# log X'/log N bounded below at the power L^{gamma/rho-1}=L^{1/2}.
for logL in [20, 40, 80, 160]:
    sync_ratio = math.exp((-float(F(73, 100)) + 0.5) * logL) \
        + (0.4 * logL + logL**4) * math.exp(-float(F(73, 100)) * logL)
    direct_ratio = math.exp((float(F(3, 2)) - 1.0) * logL)
    print(f"logL={logL:3d} sync_ratio~{sync_ratio:.6e} direct_base_ratio~{direct_ratio:.6e}")

print("ALL G699 EXACT/ASYMPTOTIC DIAGNOSTICS PASSED")
