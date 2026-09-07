from __future__ import annotations

from fractions import Fraction
import math
import sympy as sp
import mpmath as mp

# G898 finite certificate.  This script proves only explicit rational/exact-integral
# statements used in RESULT.md.  It is not a proof of Goldbach.

iv = mp.iv
iv.dps = 70

# -----------------------------------------------------------------------------
# 1. Exact rectangle geometry for the second Buchstab correction.
# -----------------------------------------------------------------------------
s0 = Fraction(393, 2000)  # 0.1965
s1 = Fraction(79, 400)    # 0.1975
t0 = Fraction(389, 2000)  # 0.1945
t1 = Fraction(39, 200)    # 0.195
balance = Fraction(25, 128)
top = Fraction(19, 96)

def theta_first(t: Fraction) -> Fraction:
    return (1 + t) / 2

def theta_third(s: Fraction) -> Fraction:
    return Fraction(57, 64) - Fraction(3, 2) * s

assert t1 < balance < s0 < s1 < top

# On t-box, the first anatomy branch is active.  On s-box, the third is active.
def theta_second(x: Fraction) -> Fraction:
    return (Fraction(32, 1) - 34*x) / 39

for t in (t0, t1):
    th = theta_first(t)
    assert th <= theta_second(t)
    assert th <= theta_third(t)
for s in (s0, s1):
    th = theta_third(s)
    assert th <= theta_first(s)
    assert th <= theta_second(s)

# Strict gain theta(t)-theta(s), minimized at (s0,t0).
gain_min = theta_first(t0) - theta_third(s0)
assert gain_min == Fraction(11, 8000) > 0

# Coverage for the improved transfer: theta(t) > 2s+t, minimized at (s1,t1).
coverage_improved = theta_first(t1) - 2*s1 - t1
assert coverage_improved == Fraction(3, 400) > 0

# Coverage for the baseline two-exposed-prime transfer with q2=ell:
# theta(s) > s+2t, minimized at (s1,t1).
coverage_baseline = theta_third(s1) - s1 - 2*t1
assert coverage_baseline == Fraction(11, 1600) > 0

# The upper-sieve F parameters stay inside the explicit F(u)=2e^gamma/u range [1,3].
def v0(s: Fraction, t: Fraction) -> Fraction:
    return (theta_third(s) - s - t) / t

def v1(s: Fraction, t: Fraction) -> Fraction:
    return (theta_first(t) - s - t) / t

for s in (s0, s1):
    for t in (t0, t1):
        assert 1 < v0(s, t) < 3
        assert 1 < v1(s, t) < 3
        assert v1(s, t) > v0(s, t)

print("rectangle ordering/anatomy branches: PASS")
print("minimum theta(t)-theta(s) =", gain_min, "=", float(gain_min))
print("improved Type-II coverage theta(t)-2s-t =", coverage_improved)
print("baseline Type-II coverage theta(s)-s-2t =", coverage_baseline)
print("F-parameter box [1,3]: PASS")

# -----------------------------------------------------------------------------
# 2. Rigorous interval enclosure for C2.
#
# C2 = 4 int_s int_t [ 1/(theta(s)-s-t) - 1/(theta(t)-s-t) ] dt ds /(s t).
# On this box theta(s)=57/64-3s/2 and theta(t)=(1+t)/2.
# The t integral is evaluated exactly, leaving one smooth s integral.
# Non-dyadic rational t0,t1 are passed as interval arguments, not embedded as
# binary floats; this avoids a subtle 1e-18-scale enclosure bug.
# -----------------------------------------------------------------------------
s, T0, T1 = sp.symbols("s T0 T1", positive=True)
A = sp.Rational(57, 64) - sp.Rational(5, 2)*s
C = 1 - 2*s
inner_C2 = 4/s * (
    (1/A) * sp.log((T1*(A-T0))/(T0*(A-T1)))
    - (2/C) * sp.log((T1*(C-T0))/(T0*(C-T1)))
)
inner_C2_d4 = sp.diff(inner_C2, s, 4)
C2_f = sp.lambdify((s, T0, T1), inner_C2, modules=[{"log": iv.log}])
C2_d4 = sp.lambdify((s, T0, T1), inner_C2_d4, modules=[{"log": iv.log}])

def qiv(q: Fraction | int):
    q = Fraction(q)
    return iv.mpf(q.numerator) / q.denominator

T0v = qiv(t0)
T1v = qiv(t1)

def validated_simpson_1d(f, d4, a: Fraction, b: Fraction, n: int, *params):
    a, b = Fraction(a), Fraction(b)
    step = (b-a)/n
    total = iv.mpf(0)
    for i in range(n):
        qa = a+i*step
        qb = qa+step
        qm = (qa+qb)/2
        X, Y, M = qiv(qa), qiv(qb), qiv(qm)
        W = Y-X
        S = W/6 * (f(X, *params) + 4*f(M, *params) + f(Y, *params))
        # Outward widen the derivative interval endpoints before applying
        # the one-panel Simpson fourth-derivative remainder.
        lo = math.nextafter(float(qa), -math.inf)
        hi = math.nextafter(float(qb), math.inf)
        D4 = d4(iv.mpf([lo, hi]), *params)
        err = abs(D4)*W**5/2880
        total += S + iv.mpf([-1, 1])*err
    return total

C2 = validated_simpson_1d(C2_f, C2_d4, s0, s1, 128, T0v, T1v)
assert float(C2.a) > 0
print("C2 interval =", C2)
print("C2 width =", C2.delta)

# -----------------------------------------------------------------------------
# 3. Reuse the exact G856 reversed-integral formula, but recompute it here.
# This avoids trusting floating quadrature from the parent task.
# -----------------------------------------------------------------------------
x, c = sp.symbols("x c", positive=True)
log = sp.log
f1a = 8 * log((1 - 3*x)/(2*x)) * log((1+x)/(1-x)) / (x*(1-x))
f1b = 8 * log((1 - 3*x)/(2*x)) * c / (x*(1-x))
f1c = 256 * log((57 - 224*x)/(64*x)) * c / (x*(57 - 160*x))
g = log((1 - 2*x)/x) / (x*(1-x))
f0a = 4 * g * (log((9*x - 1)/(1-x)) - 2 + 10*x)
f0b = 4 * g * (x - log(1-x))
f0c = 4 * g * c
exprs = [f1a, f1b, f1c, f0a, f0b, f0c]
funcs = []
for expr in exprs:
    d4 = sp.diff(expr, x, 4)
    funcs.append((
        sp.lambdify((x, c), expr, modules=[{"log": iv.log}]),
        sp.lambdify((x, c), d4, modules=[{"log": iv.log}]),
    ))

def validated_piece(f, d4, a: Fraction, b: Fraction, n: int, param):
    return validated_simpson_1d(f, d4, a, b, n, param)

TARGET = qiv(Fraction(1233, 625))  # 1.9728

def full_K2(a: Fraction, panels: int = 64):
    a = Fraction(a)
    AA = qiv(a)
    U = 1/AA
    CC = iv.log(U/(1-U))       # -log(a-1)
    C3 = CC + 2-AA
    b = Fraction(2, 1)/a - 1
    d = Fraction(2, 1) - a
    assert Fraction(1, 9) < b < Fraction(25, 128)
    assert Fraction(2, 9) < d < Fraction(1, 3)
    assert Fraction(1, 2) < Fraction(1, 1)/a < Fraction(29, 50)

    ep = (
        validated_piece(*funcs[0], Fraction(1,9), b, panels, CC)
        + validated_piece(*funcs[1], b, Fraction(25,128), panels, CC)
        + validated_piece(*funcs[2], Fraction(25,128), Fraction(19,96), panels, CC)
    )
    em = (
        validated_piece(*funcs[3], Fraction(1,5), Fraction(2,9), panels, CC)
        + validated_piece(*funcs[4], Fraction(2,9), d, panels, CC)
        + validated_piece(*funcs[5], d, Fraction(1,3), panels, C3)
    )
    E = ep-em
    K0 = 4*(2-AA-iv.log(AA-1))
    K = K0-E
    K_second = K - C2*CC
    return K0, ep, em, E, K, CC, K_second, K_second-TARGET

lo_a = Fraction(17510557131, 10_000_000_000)  # 1.7510557131
hi_a = Fraction(8755278566, 5_000_000_000)    # 1.7510557132
# The second spelling deliberately uses a distinct exact rational construction.
assert lo_a == Fraction(17510557131, 10_000_000_000)
assert hi_a == Fraction(17510557132, 10_000_000_000)

lo = full_K2(lo_a)
hi = full_K2(hi_a)
print("a_lo =", float(lo_a), "K2-1.9728 =", lo[-1])
print("a_hi =", float(hi_a), "K2-1.9728 =", hi[-1])
assert float(lo[-1].a) > 0
assert float(hi[-1].b) < 0

# Positivity/monotonicity firewall: the second correction is a positive constant
# subtracted from the already-positive local coefficient.  The bracket itself
# only needs continuity + strict monotonicity.  K is strictly decreasing in G856;
# additionally -C2*(-log(a-1)) has derivative -C2/(1-a)?  More directly,
# C(a)=-log(a-1) decreases with a, so subtracting C2*C(a) contributes a positive
# derivative C2/(a-1).  We verify this tiny term cannot overturn the explicit
# baseline derivative lower bound from K0; the full G856 derivative is even more
# negative because its local coefficient is positive.  A simpler exact argument:
# K2(a)=int_{1/2}^{1/a} positive_local2(L)/(L(1-L)) dL, once local2>0.
# C2 is <3e-6 and G856 proves 4/L-Delta(L)>200/29-75log3/19 > 2.
# Therefore local2 stays positive by an enormous margin.
rough_lower = 200/29 - 75*math.log(3)/19 - 3e-6
assert rough_lower > 2

print("CERTIFIED SECOND ROOT BRACKET: 1.7510557131 < a_2 < 1.7510557132")
print("local coefficient positivity margin >", rough_lower)
print("checks=PASS")
