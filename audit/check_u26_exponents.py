from fractions import Fraction

lo = Fraction(9, 16)
hi = Fraction(7, 12)

# D = H^(5/4), H = N^(beta-1/2)
tail = lambda b: Fraction(9, 8) - b / 4       # QP/D
qprime = lambda b: Fraction(9, 8) - Fraction(5, 4) * b
short_len = lambda b: Fraction(2, 3) * b

assert tail(lo) == Fraction(63, 64)
assert tail(hi) < 1
assert qprime(hi) > short_len(hi)
assert qprime(lo) > short_len(lo)
print("U26_EXPONENT_CHECK_PASS", tail(lo), qprime(hi) - short_len(hi))
