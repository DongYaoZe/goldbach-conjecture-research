from fractions import Fraction as F

# G803 exact rational audit.  All assertions below are exact.
a = F(221, 125)
tau = F(96, 221)
inv_a = F(125, 221)
target = F(1233, 625)

R1_s = (F(7, 40), F(9, 50))
R1_L = (F(1, 2), F(21, 40))
R2_s = (F(9, 50), F(37, 200))
R2_L = (F(1, 2), F(27, 50))

# Parameter identities and admissibility margins.
assert a == F(221, 125)
assert a - 1 == F(96, 125)
assert tau == (a - 1) / a
assert inv_a - F(27, 50) == F(283, 11050) > 0
assert R1_s[0] - F(1, 9) == F(23, 360) > 0
assert F(25, 128) - R2_s[1] == F(33, 3200) > 0
# Worst point for s > 2L-1 over both rectangles is s=7/40, L=27/50.
assert R1_s[0] - (2 * R2_L[1] - 1) == F(19, 200) > 0
# L <= 3s is sharp at the lower-left corner of each rectangle.
assert 3 * R1_s[0] - R1_L[1] == 0
assert 3 * R2_s[0] - R2_L[1] == 0

# Monotone endpoint bounds used in Appendix C.
assert (1 - 3 * R1_s[1]) / (2 * R1_s[1]) == F(23, 18)
assert (1 - 3 * R2_s[1]) / (2 * R2_s[1]) == F(89, 74)
assert 1 / (R1_s[1] * (1 - R1_s[1])) == F(2500, 369)
assert 1 / (R2_s[1] * (1 - R2_s[1])) == F(40000, 6031)
assert (R1_s[1] - R1_s[0]) * (R1_L[1] - R1_L[0]) == F(1, 8000)
assert (R2_s[1] - R2_s[0]) * (R2_L[1] - R2_L[0]) == F(1, 5000)

# Exact rectangle lower bounds for the correction integral.
E1 = 8 * F(6, 25) * F(2500, 369) * 4 * F(1, 8000)
E2 = 8 * F(9, 50) * F(40000, 6031) * 4 * F(1, 5000)
assert E1 == F(4, 615)
assert E2 == F(1152, 150775)
assert E1 + E2 == F(262316, 18545325)

# Appendix D exponential certificates.  For 0<x<5,
# exp(x) < 1+x+x^2/2+x^3/6 + (x^4/24)/(1-x/5).
def exp_upper_after_cubic(x):
    return 1 + x + x*x/F(2) + x**3/F(6) + (x**4/F(24))/(1-x/F(5))

x = F(6, 25)
y = F(9, 50)
z = F(33, 125)
D1 = F(23, 18) - exp_upper_after_cubic(x)
D2 = F(89, 74) - exp_upper_after_cubic(y)
D3 = (1 + z + z*z/F(2) + z**3/F(6) + z**4/F(24)) - F(125, 96)
assert D1 == F(218503, 33468750) > 0
assert D2 == F(48912681, 8917000000) > 0
assert D3 == F(789559, 23437500000) > 0

# Therefore log(23/18)>6/25, log(89/74)>9/50,
# and log(125/96)<33/125.  Insert those strict bounds.
baseline_upper = 4 * (F(29, 125) + F(33, 125))
assert baseline_upper == F(248, 125)
U = baseline_upper - E1 - E2
assert U == F(182658044, 92726625)
slack = target - U
assert slack == F(1365209, 463633125) > 0

print('PASS: all G803 load-bearing arithmetic is exact.')
print('a =', a)
print('tau =', tau)
print('E1 =', E1)
print('E2 =', E2)
print('U =', U)
print('target - U =', slack)
