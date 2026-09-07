from fractions import Fraction

r = 5
p1, p2, s = 11, 31, 1
assert p1 % r == s and p2 % r == s
a = next(x for x in range(1, p1) if (x * p2) % p1 == 1)
b = (a * p2 - 1) // p1
assert 1 <= b < p2
assert Fraction(a, p1) - Fraction(b, p2) == Fraction(1, p1 * p2)
print("U60 Farey collision check passed", a, b)
