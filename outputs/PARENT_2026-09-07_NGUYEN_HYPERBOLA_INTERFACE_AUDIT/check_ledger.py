from fractions import Fraction as F

lo, hi = F(9, 16), F(7, 12)
assert 1 / (2 * lo) == F(8, 9)
assert 1 / (2 * hi) == F(6, 7)
assert F(8, 9) < 2 - F(1, 3 * (4 + 2))

def exponent(beta, k):
    # sqrt(QH)/H times sqrt(P^(4-1/[3(k+4)])).
    coefficient_norm = beta / 2
    outer = -(beta - F(1, 2))
    variance_half = (4 - F(1, 3 * (k + 4))) * beta / 2
    return coefficient_norm + outer + variance_half

assert exponent(lo, 4) == F(341, 256)
assert exponent(hi, 4) == F(785, 576)
assert exponent(lo, 4) > 1
assert exponent(lo, 5) > exponent(lo, 4)
print("U61 parameter algebra passed; no transfer theorem asserted")
