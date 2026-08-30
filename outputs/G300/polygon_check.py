from fractions import Fraction as F


def exponents(a, g):
    return [
        F(1,4)+F(7,8)*a+F(3,4)*g,
        F(1,4)+F(9,8)*a+F(1,2)*g,
        F(1,4)+F(4,5)*a+F(17,20)*g,
        F(1,4)+a+F(11,20)*g,
        F(1,4)+F(11,8)*a+F(1,4)*g,
    ]

# Route124 theorem wall and a strict crossing witness.
a, g = F(1,2), F(1,4)
assert 11*a + 2*g == 6
assert exponents(a,g)[4] == 1

a, g = F(1,2), F(1,3)
es = exponents(a,g)
assert 11*a + 2*g == F(37,6) > 6
assert max(es) == F(49,48)
# Exact lattice bound has exponent max(gamma,1-alpha)=1/2 here.
assert max(g, 1-a) == F(1,2) < 1

# On the live power scale gamma=1, E3 dominates for all 1/2 <= alpha <= 1.
# Each difference is affine, so positivity at both endpoints is sufficient.
for j in (0,1,3,4):
    for a in (F(1,2), F(1,1)):
        assert exponents(a,F(1,1))[2] > exponents(a,F(1,1))[j]

for a in (F(1,2), F(3,5), F(4,5), F(1,1)):
    e3 = exponents(a,F(1,1))[2]
    assert e3 == F(11,10) + F(4,5)*a
    assert e3 - 1 == F(1,10) + F(4,5)*a

assert exponents(F(1,2),F(1,1))[2] == F(3,2)

# Wright fixed-R per-theorem gains and after restoring R~R0.
per_fixed_R = [F(-3,8), F(-1,2), F(-1,2), F(-13,20), F(-7,8)]
after_R_family = [x + 1 for x in per_fixed_R]
assert after_R_family == [F(5,8), F(1,2), F(1,2), F(7,20), F(1,8)]
assert all(x > 0 for x in after_R_family)

print('G300 exact checks: PASS')
print('crossing witness max BC exponent:', max(exponents(F(1,2),F(1,3))))
print('live alpha=1/2 max exponent:', max(exponents(F(1,2),F(1,1))))
print('Wright restored R exponents:', after_R_family)
