from fractions import Fraction

# G815 diagnostic only: exact exponent identities and integrability ledger.
# It is not used as proof of the analytic separation lemma.

beta_lo = Fraction(9,16)
beta_frontier = Fraction(4,7)
beta_top = Fraction(7,12)

def lam(b): return 2*b - 1
def nu(b): return Fraction(3,2) - 2*b

def e1(b,theta): return b + Fraction(1,4) + theta/Fraction(2,1)
def e2(b,theta): return b/Fraction(2,1) + Fraction(3,4) - theta/Fraction(4,1)
def ei(b,eta): return Fraction(7,2)*b - 1 + eta

# Type-II identities used by G747/G815.
for b in [Fraction(113,200), Fraction(567,1000), Fraction(71,125)]:
    assert beta_lo < b < beta_frontier
    la, nv = lam(b), nu(b)
    delta = min(Fraction(1,1000), (nv/Fraction(2,1)-la)/4)
    theta = la + delta
    assert 1 - e1(b,theta) == (nv-theta)/2
    assert 1 - e2(b,theta) == delta/4
    assert e1(b,theta) < 1 and e2(b,theta) < 1

# Type-I frontier: limiting eta=0 is exactly critical at beta=4/7.
assert ei(beta_frontier, Fraction(0,1)) == 1
assert ei(Fraction(567,1000), Fraction(0,1)) < 1
assert ei(Fraction(29,50), Fraction(0,1)) > 1

# The upper Type-II geometry is exactly critical only at 7/12.
assert nu(beta_top)/2 - lam(beta_top) == 0
assert nu(beta_frontier)/2 - lam(beta_frontier) > 0

# Material summability: C^12 Poisson decay safely absorbs four mixed
# Abel derivatives plus Irving's square-root conductor factor.
material_exponent = Fraction(-12,1) + 4 + Fraction(1,2)
assert material_exponent < -1

print('G815_DIAGNOSTICS_PASS')
print('typeI_frontier_beta=', beta_frontier)
print('material_weight_exponent=', material_exponent)
