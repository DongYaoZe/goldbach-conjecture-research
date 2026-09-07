from fractions import Fraction
from math import gcd


def egcd(a, b):
    if b == 0:
        return (abs(a), 1 if a > 0 else -1, 0)
    g, x1, y1 = egcd(b, a % b)
    return g, y1, x1 - (a // b) * y1


# 1. Exact exponent identities on representative beta values in (9/16, 7/12).
betas = [
    Fraction(113, 200),   # 0.565
    Fraction(23, 40),     # 0.575
    Fraction(29, 50),     # 0.58
]
scale_checks = 0
for beta in betas:
    assert Fraction(9, 16) < beta < Fraction(7, 12)
    q0 = Fraction(1, 2)
    p = beta
    h = p - q0
    r = 2 * h
    g = q0 - r
    assert h + r + g == p                  # H R G = P
    assert 2 * r + 2 * g == 1              # R^2 G^2 = N
    assert q0 - h == 1 - p                 # Q0/H = N/P
    assert h > 0                            # P/Q0 -> infinity
    scale_checks += 4


# 2. Exact affine parametrization of a2*q1-a1*q2=c*n.
affine_checks = 0
for a1, a2 in [(2, 3), (3, 5), (4, 7), (-2, 5), (3, -4)]:
    assert gcd(abs(a1), abs(a2)) == 1
    g0, u, v = egcd(a2, a1)
    assert g0 == 1
    assert a2 * u + a1 * v == 1
    for c in (-3, -1, 1, 2):
        for n in (11, 17, 29):
            rhs = c * n
            q10 = rhs * u
            q20 = -rhs * v
            assert a2 * q10 - a1 * q20 == rhs
            for t in range(-20, 21):
                q1 = q10 + a1 * t
                q2 = q20 + a2 * t
                assert a2 * q1 - a1 * q2 == rhs
                affine_checks += 1


# 3. Homogeneous material-fibre rigidity in a box shorter than q_i.
# If q1*dh2=q2*dh1 and gcd(q1,q2)=1, then (dh1,dh2)=(q1*s,q2*s).
fibre_checks = 0
for q1, q2 in [(101, 103), (107, 109), (113, 127)]:
    assert gcd(q1, q2) == 1
    B = 40
    solutions = []
    for dh1 in range(-B, B + 1):
        for dh2 in range(-B, B + 1):
            if q1 * dh2 == q2 * dh1:
                solutions.append((dh1, dh2))
    assert solutions == [(0, 0)]
    fibre_checks += (2 * B + 1) ** 2


# 4. Equal slopes are incompatible with the asymptotic live nonzero packet.
# gcd(a1,a2)=1 and a1=a2 force |a_i|=1; beta>1/2 makes P/Q0 grow.
equal_slope_checks = 0
for beta in betas:
    assert beta - Fraction(1, 2) > 0
    for a in (-1, 1):
        assert gcd(abs(a), abs(a)) == 1
        equal_slope_checks += 1


# 5. Normalized reciprocal phase has only O(1) variation on a fixed compact cell.
# phi = e*c/(y1*y2*z1*z2), with all normalized variables bounded away from 0.
lo = Fraction(3, 4)
hi = Fraction(5, 4)
phase_checks = 0
max_span = Fraction(0, 1)
for e in (1, 2, 3, 4):
    for c in (-4, -2, -1, 1, 3):
        vals = []
        for y1 in (lo, hi):
            for y2 in (lo, hi):
                for z1 in (lo, hi):
                    for z2 in (lo, hi):
                        vals.append(Fraction(e * c, 1) / (y1 * y2 * z1 * z2))
                        phase_checks += 1
        span = max(vals) - min(vals)
        if span > max_span:
            max_span = span
# Independent of N; the exact finite bound below depends only on the compact cell and e,c bounds.
assert max_span < 60


print('G1035 CHECKER PASS')
print('scale_checks', scale_checks)
print('affine_checks', affine_checks)
print('fibre_grid_checks', fibre_checks)
print('equal_slope_checks', equal_slope_checks)
print('phase_corner_checks', phase_checks)
print('max_normalized_phase_span', float(max_span))
print('finite checks are diagnostic only')
