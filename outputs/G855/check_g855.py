from fractions import Fraction as F

# Exact theorem parameter.
a = F(221, 125)
tau = (a - 1) / a
assert tau == F(96, 221)
assert tau - F(21, 50) == F(159, 11050) > 0
assert 1 / a - F(27, 50) == F(283, 11050) > 0
assert F(25, 128) - F(37, 200) == F(33, 3200) > 0
assert F(7, 40) - F(1, 9) == F(23, 360) > 0
assert F(7, 40) - (2 * F(27, 50) - 1) == F(19, 200) > 0
assert F(21, 40) == 3 * F(7, 40)
assert F(27, 50) == 3 * F(9, 50)

# Lichtman two-large-variable exponent reserve.
assert F(2, 3) - F(153, 256) == F(53, 768) > 0

# Rational certificates used to avoid load-bearing floating logarithms.
def exp_upper_cubic_geometric(x: F) -> F:
    # For 0<x<5, tail from x^4/4! is bounded geometrically with ratio <= x/5.
    return 1 + x + x*x/F(2) + x**3/F(6) + (x**4/F(24)) / (1 - x/F(5))

x1 = F(6, 25)
x2 = F(9, 50)
z = F(33, 125)
assert F(23, 18) - exp_upper_cubic_geometric(x1) == F(218503, 33468750) > 0
assert F(89, 74) - exp_upper_cubic_geometric(x2) == F(48912681, 8917000000) > 0
exp_lower4 = 1 + z + z*z/F(2) + z**3/F(6) + z**4/F(24)
assert exp_lower4 - F(125, 96) == F(789559, 23437500000) > 0

# Certified correction rectangles and final coefficient envelope.
E1 = F(4, 615)
E2 = F(1152, 150775)
assert E1 + E2 == F(262316, 18545325)
U = F(248, 125) - E1 - E2
assert U == F(182658044, 92726625)
li = F(1233, 625)
gap = li - U
assert gap == F(1365209, 463633125) > 0

print('PASS a =', a, 'tau =', tau)
print('PASS bad-range margin tau-21/50 =', tau - F(21, 50))
print('PASS correction support margins and endpoint equalities')
print('PASS Lichtman fallback reserve =', F(53, 768))
print('PASS rational logarithm certificates')
print('PASS E1 =', E1, 'E2 =', E2)
print('PASS U =', U)
print('PASS Li-U gap =', gap)
print('G855 EXACT DIAGNOSTIC PASS')
