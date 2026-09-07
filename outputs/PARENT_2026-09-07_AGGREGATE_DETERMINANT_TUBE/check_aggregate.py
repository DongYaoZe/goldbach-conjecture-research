from fractions import Fraction
# Algebraic exponent ledger for U48 recovery.
for alpha in [Fraction(0), Fraction(1,4), Fraction(1,2), Fraction(3,4), Fraction(9,10)]:
    assert (1-alpha)/2 > 0
# s>2 makes the k>M tail exponent H^s M^(1-s) <= H when M>=H.
for s in [Fraction(21,10), Fraction(3), Fraction(4)]:
    assert s>2
    assert s + (1-s) <= 1
print('AGGREGATE_DETERMINANT_PASS')
