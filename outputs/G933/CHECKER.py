from fractions import Fraction
from math import sqrt

alpha = (29 - 5 * sqrt(33)) / 8
beta0 = (4077 + 95 * sqrt(33)) / 7116

endpoints = (Fraction(4, 7), Fraction(7, 12))
for beta in endpoints:
    eta = 2 * beta - 1
    assert eta in (Fraction(1, 7), Fraction(1, 6))
    assert beta < Fraction(2, 3)
    # Occupied (h,p1) frequency density exponent in the top collar.
    support_density_exp = 3 * beta - 2
    # Density-main / desired full-second-log threshold has power d^(beta-1).
    density_main_ratio_exp = beta - 1
    # A pointwise reciprocal-prime saving d^{-sigma}, followed by l1 over
    # all pair correlations, needs sigma >= 2 eta at power scale.
    required_sigma = 2 * eta
    kc_sigma_delta0 = alpha * (float(beta) - 0.5)
    assert support_density_exp < 0
    assert density_main_ratio_exp < 0
    assert kc_sigma_delta0 < float(required_sigma)
    print(
        f"beta={beta} eta={eta} support_density_exp={support_density_exp} "
        f"density_main_ratio_exp={density_main_ratio_exp} "
        f"required_sigma={required_sigma} KC_sigma(delta->0)={kc_sigma_delta0:.12f}"
    )

assert float(Fraction(7, 12)) < beta0
print(f"Korolev-Changa alpha={alpha:.12f}, branch_beta0={beta0:.12f}")
print(f"required/KC exponent-coefficient ratio = 4/alpha = {4/alpha:.12f}")
print("G933_EXPONENT_LEDGER_PASS")
