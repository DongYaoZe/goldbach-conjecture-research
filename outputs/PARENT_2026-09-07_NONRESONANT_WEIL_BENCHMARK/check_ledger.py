from fractions import Fraction as F
lo, hi = F(9,16), F(7,12)
Elo = F(3,4)+lo/F(2)
Ehi = F(3,4)+hi/F(2)
assert Elo == F(33,32), Elo
assert Ehi == F(25,24), Ehi
assert Elo > 1 and Ehi > 1
# U62 scale margin: pi_i > H and G^2/P -> infinity on the strip.
assert F(5,2)-4*hi == F(1,6)
assert 3-5*hi == F(1,12)
print('U63 nonresonant Weil benchmark checks passed')
