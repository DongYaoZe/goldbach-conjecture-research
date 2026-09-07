from fractions import Fraction as F
lo, hi = F(9,16), F(7,12)
assert F(1,2)+lo/F(2) == F(25,32)
assert F(1,2)+hi/F(2) == F(19,24)
assert F(25,32) < 1 and F(19,24) < 1
print('U66 shared resonance mass checks passed')
