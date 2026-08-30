from fractions import Fraction as F

# Exact rational checks for G485's Route213 near-boundary deficit audit.
# lambda = 2 beta - 1 lies in (1/8,1/6), 0 <= rho <= lambda.


def beta(lam):
    return (1 + lam) / 2


def route213_excess(lam, rho):
    return (lam - rho) / 4


def irving31_second_excess(lam, rho, k):
    # Q * L^{(2k-1)/(2k)} * M with
    # Q=N^beta, L=N^rho, M=N^(1/2-rho).
    return (k * lam - rho) / (2 * k)


def irving_thm11_abs_r_first_excess(lam, rho):
    # After fixing r, applying Irving Theorem 1.1 to prime p and
    # summing r absolutely, its first term has exponent
    # 15/16 + 5 lambda/8 + 3 rho/8.
    return -F(1, 16) + F(5, 8) * lam + F(3, 8) * rho


def eta_required(lam, rho):
    # R^{-eta} improvement needed over Route213's second branch.
    if rho == 0:
        return None
    return (lam - rho) / (4 * rho)

# Sample an exact rational grid covering the strict lambda range.
for den in (240, 480):
    for il in range(den // 8 + 1, den // 6):
        lam = F(il, den)
        for ir in range(il + 1):
            rho = F(ir, den)
            assert route213_excess(lam, rho) >= 0
            # Generic Irving max-a moment never improves Route213's second branch.
            for k in (1, 2, 3, 5, 10):
                e = irving31_second_excess(lam, rho, k)
                assert e >= 0
                if k == 1:
                    assert e == (lam - rho) / 2
                    assert e >= route213_excess(lam, rho)
            # Prime-specific Theorem 1.1 + absolute residual sum fails even
            # before checking its x>=Q^(2/3) range: the first term is >1.
            assert irving_thm11_abs_r_first_excess(lam, rho) > 0

# Strongest currently cited fixed-prime Mobius-Kloosterman/trace threshold
# x > p^(1/2+eps) would require rho > 1/6:
# rho > (1/2-rho)/2  <=>  rho > 1/6.
assert F(1, 6) == F(1, 4) / F(3, 2)

# Exact collar conversion: a theorem saving R^{-eta} deletes
# rho > lambda/(1+4 eta).
for eta in (F(1, 100), F(1, 48), F(1, 24), F(1, 2)):
    lam = F(3, 20)  # representative lambda in (1/8,1/6)
    threshold = lam / (1 + 4 * eta)
    req = eta_required(lam, threshold)
    assert req == eta

print("lambda_range=(1/8,1/6)")
print("trace_shortest_threshold_rho=1/6 (strictly outside complement)")
print("irving31_k1_excess=(lambda-rho)/2; Route213=(lambda-rho)/4")
print("irving_thm11_abs_r_first_excess_min>0")
print("R^-eta collar threshold rho>lambda/(1+4eta)")
print("checks=PASS")
