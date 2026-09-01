from fractions import Fraction
import math

rho = Fraction(5, 2)
kappa = Fraction(73, 20)
beta_exp = Fraction(1, 5)

assert rho * beta_exp == Fraction(1, 2)
assert kappa * beta_exp == Fraction(73, 100)
assert (kappa-rho) * beta_exp == Fraction(23, 100)

# Route357 scales: R=(log N)^(1/5), log T ~ (log N)^(1/2),
# synchronized bad-zero depth ~ (log N)^(-73/100).
print('rho/5 =', rho * beta_exp)
print('kappa/5 =', kappa * beta_exp)
print('(kappa-rho)/5 =', (kappa-rho) * beta_exp)

# Compare the maximum physical log V = O((log log N)^4) with the
# global Landau-Page-scale shifts 1/log T and R^{-kappa}.
for ell in [20.0, 40.0, 80.0, 160.0]:
    L = math.exp(ell)  # L = log N
    logV = ell**4
    global_zfr_product = logV / math.sqrt(L)
    sync_strip_product = logV / (L ** 0.73)
    print(f'ell={ell:5.1f}  ell^4/L^1/2={global_zfr_product:.3e}  ell^4/L^.73={sync_strip_product:.3e}')

# FMT Landau-Page conductor lower bound at Q=T gives q_* >> L/ell^2,
# so log q_* ~ ell.  Tao-Teravainen rescaled to V would require
# log q_* <= O((log V)^(1/10)) = O(ell^(2/5)), impossible asymptotically.
for ell in [20.0, 40.0, 80.0, 160.0]:
    logq_lower = ell - 2*math.log(ell)
    tt_cap = ell ** 0.4
    print(f'ell={ell:5.1f}  log q lower~{logq_lower:.4f}  TT cap~{tt_cap:.4f}  ratio={logq_lower/tt_cap:.4f}')

# MSTT fixed-alpha interval lemma permits q <= (log V)^A after rescaling.
# For every fixed A, q_lower ~ exp(ell)/ell^2 eventually dominates ell^(4A).
for A in [1, 2, 5, 10]:
    ell = 1000.0
    log_q_lower = ell - 2*math.log(ell)
    log_polylogV_A = 4*A*math.log(ell)
    assert log_q_lower > log_polylogV_A
    print(f'A={A:2d}  log(q_lower)={log_q_lower:.3f} > log((log V)^A)={log_polylogV_A:.3f}')

# Exact local target-coprime Euler factor at a real beta in (0,1):
# every local factor (1-chi(p)p^-beta)^-1 is positive for chi(p) in {-1,0,1}.
for p in [3, 5, 7, 11, 101]:
    beta = 0.999
    for chi in [-1, 0, 1]:
        fac = 1.0/(1.0-chi*(p**(-beta)))
        assert fac > 0
print('target-coprime Euler factors are positive/nonzero on the real exceptional point')

print('G732 CHECK PASS')
