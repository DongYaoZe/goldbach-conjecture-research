from __future__ import annotations

"""Validated numerical certificate for G807.

Run with the existing Anaconda Python (SymPy + mpmath 1.3):
    "D:\\Program Files\\anaconda\\python.exe" outputs/G807/verify_interval.py

The load-bearing numerical object is the *support-legal* saturated correction

    E = int_{1/2}^{125/221} Delta(L)/(L(1-L)) dL.

The Bado correction is used only where the stated improved local proposition has
L <= 125/221.  The double integral is algebraically reduced to six smooth
one-dimensional integrals.  Each integral is enclosed by interval arithmetic
and Simpson's exact fourth-derivative remainder theorem on 128 panels.
"""

from fractions import Fraction
import math
import sympy as sp
import mpmath as mp

iv = mp.iv
iv.dps = 60
x, c = sp.symbols("x c", positive=True)
log = sp.log

# E_plus: the h(theta(s)/s-1) part after reversing the (L,s) order.
# Breaks: s=29/221 (upper L changes), s=25/128 (theta branch changes).
f1a = 8 * log((1 - 3*x)/(2*x)) * log((1+x)/(1-x)) / (x*(1-x))
f1b = 8 * log((1 - 3*x)/(2*x)) * c / (x*(1-x))
f1c = 256 * log((57 - 224*x)/(64*x)) * c / (x*(57 - 160*x))

# E_minus: the h(L/s-1) part after x=s/L and reversing order.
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


def qiv(q: Fraction | int) -> object:
    q = Fraction(q)
    return iv.mpf(q.numerator) / q.denominator


LOG125_96 = iv.log(qiv(Fraction(125, 96)))
C3 = LOG125_96 + qiv(Fraction(29, 125))


def validated_simpson(f, d4, a: Fraction, b: Fraction, n: int, param):
    """Rigorous enclosure using one-panel Simpson error on each subinterval.

    For one panel [A,B], Simpson error has absolute value at most
        (B-A)^5 max|f''''| / 2880.
    Function values and derivative ranges are interval-evaluated.  Exact
    rational derivative-panel endpoints are first converted to binary64 and
    then widened by one nextafter in each direction, so the interval passed to
    d4 certainly contains the exact rational panel.
    """
    a, b = Fraction(a), Fraction(b)
    step = (b - a) / n
    total = iv.mpf(0)
    for i in range(n):
        qa = a + i * step
        qb = qa + step
        qm = (qa + qb) / 2
        A, B, M = qiv(qa), qiv(qb), qiv(qm)
        W = B - A
        S = W / 6 * (f(A, param) + 4*f(M, param) + f(B, param))

        lo = math.nextafter(float(qa), -math.inf)
        hi = math.nextafter(float(qb), math.inf)
        D4 = d4(iv.mpf([lo, hi]), param)
        err = abs(D4) * W**5 / 2880
        total += S + iv.mpf([-1, 1]) * err
    return total


pieces = [
    (0, Fraction(1, 9), Fraction(29, 221), LOG125_96),
    (1, Fraction(29, 221), Fraction(25, 128), LOG125_96),
    (2, Fraction(25, 128), Fraction(19, 96), LOG125_96),
    (3, Fraction(1, 5), Fraction(2, 9), LOG125_96),
    (4, Fraction(2, 9), Fraction(29, 125), LOG125_96),
    (5, Fraction(29, 125), Fraction(1, 3), C3),
]

vals = [validated_simpson(*funcs[i], a, b, 128, p) for i, a, b, p in pieces]
E_plus = vals[0] + vals[1] + vals[2]
E_minus = vals[3] + vals[4] + vals[5]
E = E_plus - E_minus

TARGET = qiv(Fraction(1233, 625))


def kbv_diff(a: Fraction):
    """Frozen G805 coefficient K_BV(a)-1.9728."""
    A = qiv(a)
    return 8 * (2 - A - iv.log(A - 1)) - TARGET


def kdiff(a: Fraction):
    """K_cap(a)-1.9728 in the saturated regime a <= 221/125."""
    A = qiv(a)
    K0 = 4 * (2 - A - iv.log(A - 1))
    return K0 - E - TARGET


def kval(a: Fraction):
    A = qiv(a)
    return 4 * (2 - A - iv.log(A - 1)) - E


# Narrow rational bracket for the unique root.  K_cap is strictly decreasing:
# d/da 4(2-a-log(a-1)) = -4(1+1/(a-1)) < 0.
a_lo = Fraction(17514743413, 10_000_000_000)       # 1.75147434130
a_hi = Fraction(87573717067, 50_000_000_000)       # 1.75147434134
d_lo = kdiff(a_lo)
d_hi = kdiff(a_hi)

# A simple theorem-friendly rational point if the analytic interfaces are repaired.
a_1752 = Fraction(219, 125)
K_1752 = kval(a_1752)
margin_1752 = TARGET - K_1752

print("E_plus =", E_plus)
print("E_minus=", E_minus)
print("E_legal=", E)
print("K(a_lo)-1.9728 =", d_lo)
print("K(a_hi)-1.9728 =", d_hi)
print("K(219/125) =", K_1752)
print("1.9728-K(219/125) =", margin_1752)

# Strict currently-frozen coefficient threshold from G805.
# K_BV is strictly decreasing on 1<a<2.
abv_lo = Fraction(37611548471, 20_000_000_000)  # 1.88057742355
abv_hi = Fraction(47014435589, 25_000_000_000)  # 1.88057742356
dbv_lo = kbv_diff(abv_lo)
dbv_hi = kbv_diff(abv_hi)
print("K_BV(abv_lo)-1.9728 =", dbv_lo)
print("K_BV(abv_hi)-1.9728 =", dbv_hi)

assert float(d_lo.a) > 0.0
assert float(d_hi.b) < 0.0
assert float(margin_1752.a) > 0.0
assert float(dbv_lo.a) > 0.0
assert float(dbv_hi.b) < 0.0

print("CERTIFIED ROOT BRACKET: 1.75147434130 < a_* < 1.75147434134")
print("CERTIFIED CONDITIONAL TEST POINT: a=219/125=1.752 has K_cap(a)<1.9728")
print("CURRENT FROZEN G805 ROOT BRACKET: 1.88057742355 < a_BV < 1.88057742356")
