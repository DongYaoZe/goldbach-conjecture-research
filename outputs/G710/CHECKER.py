from fractions import Fraction
import cmath
import math


def e(x):
    return cmath.exp(2j * math.pi * x)

# 1. Exact high-R affine identities.
N = 17
a = 5
c = 2
q0 = 4
B0 = 5
assert a * B0 - q0 * c == N
checks_affine = 0
for j1 in range(1, 7):
    for j2 in range(1, 7):
        q1 = q0 + a * j1
        q2 = q0 + a * j2
        B1 = B0 + c * j1
        B2 = B0 + c * j2
        Delta = j2 - j1
        assert q2 * B1 - q1 * B2 == N * Delta
        for k1 in range(0, 5):
            for k2 in range(0, 5):
                b11 = B1 + q1 * k1
                b12 = B1 + q1 * k2
                b21 = B2 + q2 * k1
                b22 = B2 + q2 * k2
                assert q2 * b11 - q1 * b21 == N * Delta
                assert b11 * b22 - b12 * b21 == N * Delta * (k2 - k1)
                checks_affine += 1

# 2. Two-circle phase and collapse identity.
phase_checks = 0
samples = [
    (3, 4, 5, 7, 11, 13, 0.17, 0.41),
    (5, 6, 8, 9, 17, 19, 0.23, 0.61),
]
for aa, rr, b1, b2, q1, q2, alpha, beta in samples:
    E1 = aa * b1 - q1 * rr - N
    E2 = aa * b2 - q2 * rr - N
    xi = alpha - beta
    eta = beta
    lhs = alpha * E1 - beta * E2
    rhs = xi * E1 + eta * (E1 - E2)
    assert abs(lhs - rhs) < 1e-12
    assert E1 - E2 == aa * (b1 - b2) - rr * (q1 - q2)
    phase_checks += 1

# 3. Finite root-of-unity delta diagnostics: a bounded integer equality is
# exactly selected modulo M when M exceeds the absolute range.
M = 1009
root_checks = 0
for x in [-311, -97, -1, 0, 1, 88, 403]:
    s = sum(e(h * x / M) for h in range(M)) / M
    target = 1.0 if x == 0 else 0.0
    assert abs(s - target) < 1e-10
    root_checks += 1

# 4. Pre-determinant detector flatness on an actual physical equation.
# a*b-q*r=N, hence a*b*N^{-1}=1 mod q.
a0, r0, q, b = 5, 4, 7, 9
assert a0 * b - q * r0 == N
Ninv = pow(N % q, -1, q)
x = (a0 * b * Ninv) % q
assert x == 1
for h in range(q):
    assert abs(e(h * (a0 * b - N) / q) - 1.0) < 1e-12
flat_checks = q

# 5. Exact exponent ledger for the tempting product-character Burgess route.
# K=N^kappa, kappa<=1/12, A=N^(1/2-kappa), product conductor C=N^(1+o(1)).
kappa = Fraction(1, 12)
Aexp = Fraction(1, 2) - kappa
# Relative Burgess exponent for r=2 and r=3: -Aexp/r + (r+1)/(4r^2).
E2 = -Aexp / 2 + Fraction(3, 16)
E3 = -Aexp / 3 + Fraction(1, 9)
assert E2 == Fraction(-1, 48)
assert E3 == Fraction(-1, 36)
# The r=3 source-side length condition A >= C^(1/6+eps) has fixed room.
assert Aexp - Fraction(1, 6) == Fraction(1, 4)
# Yet a simultaneous residue detector modulo C~N has principal density A/C.
# The Burgess absolute exponent is Aexp+E3, vastly larger than Aexp-1.
burgess_abs = Aexp + E3
principal_density = Aexp - 1
assert burgess_abs == Fraction(17, 36) - kappa
assert burgess_abs - principal_density == Fraction(35, 36)

print("ALL G710 EXACT CHECKS PASSED")
print("affine_four_corner_checks", checks_affine)
print("two_circle_phase_checks", phase_checks)
print("finite_delta_checks", root_checks)
print("physical_detector_flat_modes", flat_checks)
print("Burgess relative exponents at kappa=1/12: r=2", E2, "r=3", E3)
print("Burgess-vs-sparse-detector exponent gap", burgess_abs - principal_density)
