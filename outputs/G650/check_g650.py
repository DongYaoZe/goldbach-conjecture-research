from fractions import Fraction
from collections import defaultdict

# Exact toy rational-slope Gram identity.
tuples = [
    (1, 2, 5, 3),
    (2, 4, 5, -1),
    (1, 3, 7, 2),
    (-1, 2, 5, 4),
    (-2, 4, 5, 1),
]
A = defaultdict(int)
for h, r, p, coeff in tuples:
    A[Fraction(h, r * p)] += coeff
fiber_gram = sum(v * v for v in A.values())
direct = 0
for h1, r1, p1, c1 in tuples:
    for h2, r2, p2, c2 in tuples:
        if h1 * r2 * p2 == h2 * r1 * p1:
            direct += c1 * c2
assert fiber_gram == direct

# Finite PSD zero-diagonal model: K=B^*B. Zero diagonal forces every column of B zero.
B = [[0, 0, 0], [0, 0, 0]]
assert all(sum(B[row][col] ** 2 for row in range(len(B))) == 0 for col in range(3))
K = [[sum(B[t][i] * B[t][j] for t in range(len(B))) for j in range(3)] for i in range(3)]
assert all(x == 0 for row in K for x in row)

# B_eq=6 threshold arithmetic.
def no_comp_linear_exp(J):
    return Fraction(5 - J, 2)

def full_center_linear_exp(J):
    return Fraction(4 - 2 * J, 2)

def literal_only_linear_exp(J):
    return Fraction(4 - J, 2)

assert full_center_linear_exp(3) == -1
assert full_center_linear_exp(4) < -1
assert literal_only_linear_exp(6) == -1
assert literal_only_linear_exp(7) < -1
assert no_comp_linear_exp(7) == -1
assert no_comp_linear_exp(8) < -1

print('G650 exact toy slope-fibre Gram: PASS')
print('G650 PSD zero-diagonal finite model: PASS')
print('B_eq=6 thresholds: full=4, literal=7, no-comp=8; boundaries=3,6,7')
