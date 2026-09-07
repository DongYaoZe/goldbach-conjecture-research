from fractions import Fraction as F

lo, hi = F(9, 16), F(7, 12)
assert 3 - 5 * lo == F(3, 16)
assert 3 - 5 * hi == F(1, 12)
assert F(5, 2) - 4 * hi == F(1, 6)
# The product pi_1*pi_2 dominates the determinant numerator E uniformly.
assert (3 - 4 * hi) - hi == F(1, 12)
print("U62 distinct-giant resonance scale check passed")

