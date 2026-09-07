from fractions import Fraction as F

# G934 diagnostic only: exact rational exponent substitutions.
# eta in [1/7,1/6], beta=(1+eta)/2, P^2=QH.

etas = [F(1, 7), F(1, 6)]

# Fixed-d BC after freezing (h',p1',d):
# ||alpha||||nu||||beta|| ~ Q^(1/2+eta)/log P.
# Branch 1 total exponent: 11/8 + 2 eta.
# Branch 2 total exponent: 29/20 + 39 eta/20.
# Trivial fixed-d inner exponent: 1 + 2 eta.

for eta in etas:
    bc1 = F(11, 8) + 2 * eta
    bc2 = F(29, 20) + F(39, 20) * eta
    trivial = 1 + 2 * eta
    assert bc1 - trivial == F(3, 8)
    expected2 = F(9, 20) - eta / 20
    assert bc2 - trivial == expected2

assert F(9, 20) - F(1, 6) / 20 == F(53, 120)
assert F(9, 20) - F(1, 7) / 20 == F(31, 70)

# G869 support-density sanity: HP/Q = Q^(3 beta - 2).
assert 3 * F(4, 7) - 2 == -F(2, 7)
assert 3 * F(7, 12) - 2 == -F(1, 4)

# G824 top residual is positive on the maintained open strip.
def bc_top_residual(eta):
    return F(4, 5) * eta - F(1, 20)

assert bc_top_residual(F(1, 7)) == F(9, 140)
assert bc_top_residual(F(1, 6)) == F(1, 12)
assert all(bc_top_residual(e) > 0 for e in etas)

print("G934_DIAGNOSTICS_PASS")
print("fixed_d_BC_branch1_excess=3/8")
print("fixed_d_BC_branch2_excess_range=[53/120,31/70]")
print("top_BC_residual_range=[9/140,1/12]")
print("parseval_support_density_exponent_range=[-2/7,-1/4]")
