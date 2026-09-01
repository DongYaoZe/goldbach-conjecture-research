from fractions import Fraction
import math

alpha=(29-5*math.sqrt(33))/8
kappa=alpha/20
assert 0.0017 < kappa < 0.0018

edges=[Fraction(4,7), Fraction(7,12)]
for b in edges:
    eta=2*b-1
    # L2 is worse than trivial by 1-3b/2 > 0.
    assert 1-Fraction(3,2)*b > 0
    # HB fourth moment is worse than trivial by (3-5b)/8 > 0.
    assert (3-5*b)/8 > 0
    # Full-H target loss for HB fourth moment.
    assert (11*b-5)/8 > 0

assert (3-5*Fraction(4,7))/8 == Fraction(1,56)
assert (3-5*Fraction(7,12))/8 == Fraction(1,96)
assert (11*Fraction(4,7)-5)/8 == Fraction(9,56)
assert (11*Fraction(7,12)-5)/8 == Fraction(17,96)

# Fourth-moment thresholds.
assert Fraction(3,5) > Fraction(7,12)   # only then beats trivial
assert Fraction(5,11) < Fraction(4,7)  # required to pay full H

# Generic Bourgain-Garaev k=3 ratio to HP is Q^(1/6) exactly.
for b in edges:
    eta=2*b-1
    exp=(b*(3-1)-eta)/(2*3)
    assert exp == Fraction(1,6)

print(f'PASS alpha_K={alpha:.12f} kappa={kappa:.12f}')
print('PASS L2 loss positive on both M2 edges: [1/8,1/7]')
print('PASS HB L4 worse than trivial: [1/96,1/56]')
print('PASS HB L4 full-H target loss: [9/56,17/96]')
print('PASS generic k=3 moment is Q^(1/6) worse than trivial')
print('ALL_G827_DIAGNOSTICS_PASSED')
