"""G744 finite diagnostics only; not a proof of any asymptotic claim.
Dependency-free standard-library version.
"""
import cmath
import math
import random

rng = random.Random(744)


def inner(x, y):
    return sum(a.conjugate() * b for a, b in zip(x, y))


def gram2(u0, u1):
    return [[inner(u0, u0), inner(u0, u1)],
            [inner(u1, u0), inner(u1, u1)]]


def hermitian2_norm(A):
    a = A[0][0].real
    d = A[1][1].real
    b2 = abs(A[0][1]) ** 2
    return (a + d + math.sqrt((a - d) ** 2 + 4 * b2)) / 2


def hadamard(A, B):
    return [[A[i][j] * B[i][j] for j in range(2)] for i in range(2)]


def randvec(n):
    return [complex(rng.uniform(-2, 2), rng.uniform(-2, 2)) for _ in range(n)]

for _ in range(500):
    A = gram2(randvec(4), randvec(4))
    B = gram2(randvec(3), randvec(3))
    H = hadamard(A, B)
    lhs = hermitian2_norm(H)
    rhs = min(
        hermitian2_norm(A) * max(B[0][0].real, B[1][1].real),
        hermitian2_norm(B) * max(A[0][0].real, A[1][1].real),
    )
    assert lhs <= rhs * (1 + 1e-11) + 1e-10

# Sharp one-column example: only k=0 is nonzero.
u0, u1 = [1+0j, 2+0j, -1+0j], [0j, 0j, 0j]
v0, v1 = [2+0j, -3+0j], [0j, 0j]
A = gram2(u0, u1)
B = gram2(v0, v1)
H = hadamard(A, B)
lhs = hermitian2_norm(H)
rhs = hermitian2_norm(A) * max(B[0][0].real, B[1][1].real)
assert abs(lhs - rhs) < 1e-12

# Exact algebraic rank guardrail on a toy DFI fiber:
# sum of R outer products has rank at most R.  For R=2, all 3x3 minors vanish.
def det3(M):
    return (M[0][0]*(M[1][1]*M[2][2]-M[1][2]*M[2][1])
            - M[0][1]*(M[1][0]*M[2][2]-M[1][2]*M[2][0])
            + M[0][2]*(M[1][0]*M[2][1]-M[1][1]*M[2][0]))

plus = [[complex(i + 2*r + 1, i-r) for r in range(2)] for i in range(3)]
minus = [[complex(2*j-r+1, j+r) for r in range(2)] for j in range(3)]
phase = [1+0j, cmath.exp(2j*math.pi/5)]
Omega = [[sum(phase[r]*plus[i][r]*minus[j][r].conjugate() for r in range(2))
          for j in range(3)] for i in range(3)]
assert abs(det3(Omega)) < 1e-9

print("G744 CHECKER PASS")
print("500 random 2-column Schur-multiplier inequalities checked")
print("one-column sharpness checked")
print("toy two-r-channel 3x3 determinant vanishes")
