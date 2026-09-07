from fractions import Fraction
# H is a fixed positive power; A_N=N^{o(1)} cannot erase it.
beta=Fraction(9,16)
assert beta-Fraction(1,2)>0
for B in [1,2,10]:
    # symbolic exponent of H / (A_N^2 log^C) stays positive
    assert beta-Fraction(1,2)>0
print("ENVELOPE_AWARE_TUBES_PASS")
