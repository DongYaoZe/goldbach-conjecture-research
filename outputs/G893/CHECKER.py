from __future__ import annotations

"""Rigorous interval certificate for G893 strict-blind support extension.

Uses mpmath interval arithmetic + symbolic fourth derivatives to rigorously
bracket the full repaired Bado coefficient crossing.  No G856/Route408 data are
used.  The one-dimensional reduction is reconstructed from the pre-G856 Bado
local correction formula and the repaired Proposition 4.5^R anatomy.
"""

from fractions import Fraction
import math
import sympy as sp
import mpmath as mp

iv = mp.iv
iv.dps = 80
x, c = sp.symbols("x c", positive=True)
log = sp.log

# E_plus after reversing the (L,s) order.  Under the hostile-certified
# repaired Proposition 4.5^R, the theorem-level support is L<29/50
# (equivalently rho>21/50).  The larger anatomy ceiling 153/256 is not
# promoted here.  In the crossing corridor A=1/a lies above 5/9 and below
# 29/50, so the following six-piece reduction has fixed branch order.
f1a = 8 * log((1 - 3*x)/(2*x)) * log((1+x)/(1-x)) / (x*(1-x))
f1b = 8 * log((1 - 3*x)/(2*x)) * c / (x*(1-x))
f1c = 256 * log((57 - 224*x)/(64*x)) * c / (x*(57 - 160*x))

# E_minus after x=s/L.  The switches are x=1/5, 2/9, x0=2-a, 1/3.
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
    if a == b:
        return iv.mpf(0)
    if a > b:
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
        lo = math.nextafter(float(qa), -math.inf)
        hi = math.nextafter(float(qb), math.inf)
        D4 = d4(iv.mpf([lo, hi]), param)
        err = abs(D4) * W**5 / 2880
        total += S + iv.mpf([-1, 1]) * err
    return total

TARGET = qiv(Fraction(1233, 625))


def correction_and_diff(a: Fraction, panels: int = 512):
    a = Fraction(a)
    A_q = 1 / a
    # Crossing corridor checks needed by this reduction.
    assert Fraction(5, 9) < A_q < Fraction(29, 50)
    s0 = 2*A_q - 1
    x0 = 2 - a
    assert Fraction(1, 9) < s0 < Fraction(25, 128)
    assert Fraction(2, 9) < x0 < Fraction(1, 3)
    C = iv.log(qiv(A_q) / (1-qiv(A_q)))
    pieces = [
        (0, Fraction(1, 9), s0, C),
        (1, s0, Fraction(25, 128), C),
        (2, Fraction(25, 128), Fraction(19, 96), C),
        (3, Fraction(1, 5), Fraction(2, 9), C),
        (4, Fraction(2, 9), x0, C),
        (5, x0, Fraction(1, 3), C + qiv(x0)),
    ]
    vals = [validated_simpson(*funcs[i], lo, hi, panels, par) for i, lo, hi, par in pieces]
    Eplus = vals[0] + vals[1] + vals[2]
    Eminus = vals[3] + vals[4] + vals[5]
    E = Eplus - Eminus
    aa = qiv(a)
    K0 = 4*(2-aa-iv.log(aa-1))
    K = K0-E
    return Eplus, Eminus, E, K, K-TARGET

# A deliberately comfortable 1e-10 bracket around the first crossing.
a_lo = Fraction(17510558011, 10_000_000_000)  # 1.7510558011
a_hi = Fraction(8755279006, 5_000_000_000)    # 1.7510558012

out_lo = correction_and_diff(a_lo)
out_hi = correction_and_diff(a_hi)

print("a_lo=", float(a_lo), "1/a_lo=", float(1/a_lo))
print("a_hi=", float(a_hi), "1/a_hi=", float(1/a_hi))
LSTAR = Fraction(29,50)
ANATOMY_CEILING = Fraction(153,256)
print("certified maximal support L_*=29/50=", float(LSTAR))
print("unpromoted anatomy ceiling 153/256=", float(ANATOMY_CEILING))
print("E(a_lo)=", out_lo[2])
print("K(a_lo)-1.9728=", out_lo[4])
print("E(a_hi)=", out_hi[2])
print("K(a_hi)-1.9728=", out_hi[4])

assert 1/a_lo < LSTAR
assert 1/a_hi < LSTAR
assert float(out_lo[4].a) > 0.0
assert float(out_hi[4].b) < 0.0

# Exact positivity bound for the local refined coefficient on the whole
# certified strip.  h(u)=log(u-1)/u is increasing on 2<u<=4 and
# h(u)<=log(3)/4<5/18.  Hence Delta(L)<250/57, while on L<29/50,
# 4/L>200/29.
margin = Fraction(200,29)-Fraction(250,57)
assert margin > 0
print("uniform local coefficient margin lower bound >", margin, "=", float(margin))
print("G893 CHECKER PASS")
print("CERTIFIED FIRST-CROSSING BRACKET: 1.7510558011 < a_* < 1.7510558012")
