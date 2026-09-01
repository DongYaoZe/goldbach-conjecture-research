from __future__ import annotations

"""Validated interval certificate for the full repaired-support G856 coefficient.

This generalizes the G807 support-capped calculation.  For a fixed rational a
near the optimized root, U=1/a is the largest L in the global bad-semiprime
integral.  On the repaired Proposition-4.5 transfer range U<29/50, the local
Lemma-5.2 inequalities extend verbatim, so the full correction is

    E(a) = integral_{1/2}^{1/a} Delta(L)/(L(1-L)) dL,
    K(a) = 4(2-a-log(a-1)) - E(a).

The double correction integral is reversed exactly.  In the root neighborhood
we have
    1/9 < b:=2/a-1 < 25/128,
    2/9 < d:=2-a < 1/3,
so E(a)=E_plus-E_minus is a sum of six smooth one-dimensional integrals.
Each is enclosed by interval arithmetic plus Simpson's exact fourth-derivative
remainder on rational panels.
"""

from fractions import Fraction
import math
import sympy as sp
import mpmath as mp

iv = mp.iv
iv.dps = 70
x, c = sp.symbols("x c", positive=True)
log = sp.log

# Positive h(theta(s)/s-1) contribution after reversing L,s.
f1a = 8 * log((1 - 3*x)/(2*x)) * log((1+x)/(1-x)) / (x*(1-x))
f1b = 8 * log((1 - 3*x)/(2*x)) * c / (x*(1-x))
f1c = 256 * log((57 - 224*x)/(64*x)) * c / (x*(57 - 160*x))

# Negative h(L/s-1) contribution after x=s/L and reversing order.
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


def qiv(q: Fraction | int):
    q = Fraction(q)
    return iv.mpf(q.numerator) / q.denominator


def validated_simpson(f, d4, a: Fraction, b: Fraction, n: int, param):
    a, b = Fraction(a), Fraction(b)
    if not a < b:
        raise ValueError((a, b))
    step = (b - a) / n
    total = iv.mpf(0)
    for i in range(n):
        qa = a + i * step
        qb = qa + step
        qm = (qa + qb) / 2
        A, B, M = qiv(qa), qiv(qb), qiv(qm)
        W = B - A
        S = W / 6 * (f(A, param) + 4*f(M, param) + f(B, param))

        # Widen binary64 endpoints outward before interval derivative evaluation.
        lo = math.nextafter(float(qa), -math.inf)
        hi = math.nextafter(float(qb), math.inf)
        D4 = d4(iv.mpf([lo, hi]), param)
        err = abs(D4) * W**5 / 2880
        total += S + iv.mpf([-1, 1]) * err
    return total


TARGET = qiv(Fraction(1233, 625))


def full_eval(a: Fraction, panels: int = 256):
    a = Fraction(a)
    U = Fraction(a.denominator, a.numerator)  # 1/a exactly
    b = 2*U - 1
    d = 2 - a

    # Root-neighborhood branch structure used in the exact reversal.
    assert Fraction(1,9) < b < Fraction(25,128)
    assert Fraction(2,9) < d < Fraction(1,3)
    assert U < Fraction(29,50)

    A = qiv(a)
    C = -iv.log(A - 1)  # log(U/(1-U)) = -log(a-1)
    C3 = C + 2 - A      # inner L-integral constant on x>=2-a

    pieces = [
        (0, Fraction(1,9), b, C),
        (1, b, Fraction(25,128), C),
        (2, Fraction(25,128), Fraction(19,96), C),
        (3, Fraction(1,5), Fraction(2,9), C),
        (4, Fraction(2,9), d, C),
        (5, d, Fraction(1,3), C3),
    ]
    vals = [validated_simpson(*funcs[i], lo, hi, panels, p)
            for i, lo, hi, p in pieces]
    E_plus = vals[0] + vals[1] + vals[2]
    E_minus = vals[3] + vals[4] + vals[5]
    E = E_plus - E_minus
    K0 = 4 * (2 - A - iv.log(A - 1))
    K = K0 - E
    return {
        "a": a, "U": U, "b": b, "d": d,
        "E_plus": E_plus, "E_minus": E_minus, "E": E,
        "K0": K0, "K": K, "diff": K - TARGET,
    }


def show(label: str, r):
    print(label)
    print("a=", float(r["a"]), "U=1/a=", float(r["U"]))
    print("b=2/a-1=", float(r["b"]), "d=2-a=", float(r["d"]))
    print("E_plus=", r["E_plus"])
    print("E_minus=", r["E_minus"])
    print("E_full=", r["E"])
    print("K0=", r["K0"])
    print("K=", r["K"])
    print("K-1.9728=", r["diff"])


# Narrow rational root bracket around the source's diagnostic 1.75105580114...
a_lo = Fraction(17510558011, 10_000_000_000)   # 1.7510558011
a_hi = Fraction(17510558012, 10_000_000_000)   # 1.7510558012
r_lo = full_eval(a_lo)
r_hi = full_eval(a_hi)
show("ROOT_LO", r_lo)
show("ROOT_HI", r_hi)

# The theorem-friendly decimal/rational point suggested by the source.
a_1752 = Fraction(219, 125)
r_1752 = full_eval(a_1752)
show("A_1_752", r_1752)
print("1.9728-K(1.752)=", TARGET - r_1752["K"])

# Advertised rational point for comparison.
a_1768 = Fraction(221,125)
r_1768 = full_eval(a_1768)
show("A_1_768", r_1768)
print("1.9728-K(1.768)=", TARGET - r_1768["K"])

# Sign certificate for the unique crossing once monotonicity is proved analytically.
assert float(r_lo["diff"].a) > 0.0
assert float(r_hi["diff"].b) < 0.0
assert float((TARGET-r_1752["K"]).a) > 0.0
assert float((TARGET-r_1768["K"]).a) > 0.0

print("CERTIFIED FULL-SUPPORT ROOT: 1.7510558011 < a_* < 1.7510558012")
print("CERTIFIED FULL-SUPPORT TEST: a=1.752 has K(a)<1.9728")
print("CERTIFIED ADVERTISED TEST: a=1.768 has K(a)<1.9728")
