from fractions import Fraction
import cmath
import math


def assert_eq(a, b, msg):
    if a != b:
        raise AssertionError(f"{msg}: {a} != {b}")


def assert_close(a, b, tol, msg):
    if abs(a-b) > tol:
        raise AssertionError(f"{msg}: |{a-b}|>{tol}")

# Exponent bookkeeping in N-powers.
# Q0=N^(1/2), P=N^beta, H=P/Q0, R=H^2, G=Q0/R.
for beta in [Fraction(9,16), Fraction(23,40), Fraction(7,12)]:
    q0 = Fraction(1,2)
    P = beta
    H = beta - q0
    R = 2*H
    G = q0 - R
    F = 1 - beta
    assert_eq(R + G, q0, "RG=Q0")
    assert_eq(H + q0, P, "HQ0=P")
    assert_eq(H + R + G, P, "HRG=P")
    assert_eq(2*R + 2*G, 1, "R^2 G^2=N")
    assert_eq(F - q0, -H, "F/q gives H^-1")
    # Direct determinant and optimistic hard-prime BC deficits from frozen G722.
    assert Fraction(39,40) - beta > 0
    assert Fraction(15,16) - beta > 0

# A concrete exact scaling model: choose H,R,G,Q0,P,N satisfying the same identities.
H = 2
R = H*H
G = 9
Q0 = R*G
P = H*Q0
N = Q0*Q0
assert_eq((Q0,P,N), (36,72,1296), "toy scales")

# Normalize a=H*x, r=R*y, p=G*z, n=P*u. Verify determinant and reciprocal phase.
scale_cases = 0
max_phase_err = 0.0
for x1 in [1,2,3]:
    for x2 in [1,2]:
        for y1 in [1,2]:
            for y2 in [1,3]:
                for z1 in [1,2]:
                    for z2 in [1,2]:
                        c = 1
                        num = x2*y1*z1 - x1*y2*z2
                        if num == 0:
                            continue
                        u = num/c
                        a1,a2 = H*x1,H*x2
                        r1,r2 = R*y1,R*y2
                        p1,p2 = G*z1,G*z2
                        n = P*u
                        lhs = a2*r1*p1-a1*r2*p2
                        rhs = c*n
                        assert_eq(lhs, rhs, "normalized determinant")
                        original = -N*c/(r1*r2*p1*p2)
                        normalized = -c/(y1*y2*z1*z2)
                        max_phase_err = max(max_phase_err, abs(original-normalized))
                        scale_cases += 1
assert_close(max_phase_err, 0.0, 1e-15, "phase scale cancellation")

# Delta-Fourier scaling: delta(P*Phi) has dual variable at scale 1/P.
# We only check the algebraic Fourier exponent: t_orig * P * Phi = tau * Phi for tau=P*t_orig.
for P0 in [17,72,101]:
    for phi in [-3.5,-1.0,0.25,2.75]:
        for tau in [-4,-1,0,2,5]:
            t_orig = tau/P0
            assert_close(t_orig*P0*phi, tau*phi, 1e-15, "delta Fourier rescaling")

# Toy identity-orbit diagnostic: exact additive orthogonality for a determinant congruence.
# The zero additive frequency is a nonzero product-average term; it is not killed by transform algebra.
def det_mod(x, y, u, v, m):
    return (x*v-y*u) % m

fourier_cases = 0
max_fourier_err = 0.0
for m in [5,7,8,9]:
    X = [(x,y) for x in range(1,m) for y in range(1,m)]
    B = [(u,v) for u in range(1,m) for v in range(1,m)]
    # deterministic nonconstant smooth-like positive weights
    wx = {(x,y): 1.0 + 0.1*math.cos(2*math.pi*x/m) + 0.05*math.sin(2*math.pi*y/m) for x,y in X}
    wb = {(u,v): 1.0 + 0.07*math.sin(2*math.pi*u/m) + 0.03*math.cos(2*math.pi*v/m) for u,v in B}
    target = 1 % m
    direct = sum(wx[a]*wb[b] for a in X for b in B if det_mod(*a,*b,m) == target)
    total = 0j
    zero = 0j
    for t in range(m):
        term = 0j
        for a in X:
            for b in B:
                phase = cmath.exp(2j*math.pi*t*(det_mod(*a,*b,m)-target)/m)
                term += wx[a]*wb[b]*phase
        term /= m
        total += term
        if t == 0:
            zero = term
    max_fourier_err = max(max_fourier_err, abs(total-direct))
    if zero.real <= 0 or abs(zero.imag) > 1e-12:
        raise AssertionError("zero frequency should be a positive nonzero average in toy model")
    fourier_cases += 1
assert max_fourier_err < 1e-9

# G924 half-material frontier identity, used only as a successor-theorem comparison.
theta = Fraction(1,2)
beta_theta = (4-theta)/(7-2*theta)
assert_eq(beta_theta, Fraction(7,12), "half-material frontier")

print("G974 CHECKER PASS")
print("scale identity cases=", scale_cases, "max phase error=", max_phase_err)
print("delta-Fourier rescaling cases=", 3*4*5)
print("toy identity-orbit Fourier cases=", fourier_cases, "max error=", max_fourier_err)
print("BC direct deficit endpoints=", Fraction(39,40)-Fraction(7,12), Fraction(39,40)-Fraction(9,16))
print("BC hard-prime deficit endpoints=", Fraction(15,16)-Fraction(7,12), Fraction(15,16)-Fraction(9,16))
print("half-material successor frontier=", beta_theta)
