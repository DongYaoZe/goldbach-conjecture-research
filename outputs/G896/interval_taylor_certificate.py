from __future__ import annotations

"""G896 independent rigorous interval certificate for the repaired coefficient.

This verifier is intentionally independent of G856's Simpson implementation.
It uses exact rational panel endpoints, directed mpmath interval arithmetic, and
an integrated sixth-order Taylor enclosure on every panel:

  int_{m-h}^{m+h} f(x) dx
   = 2 h f(m) + h^3 f''(m)/3 + h^5 f''''(m)/60 + R,
  |R| <= sup_I |f^(6)| h^7 / 2520.

The six one-dimensional integrals are obtained by exact reversal of the
Bado/G856 repaired local correction integral. No floating quadrature is used.
"""

from fractions import Fraction
import sys
import mpmath as mp
import sympy as sp

iv = mp.iv
iv.dps = 80
x, c = sp.symbols("x c", positive=True)
log = sp.log

# Exact reversed-integral expressions. These are derived from
# Delta(L)=4 int [h(theta(s)/s-1)-h(L/s-1)]/s^2 ds
# on the legal repaired support 1/2 <= L < 29/50.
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
    ders = [sp.diff(expr, x, k) for k in (0, 2, 4, 6)]
    funcs.append(tuple(sp.lambdify((x, c), d, modules=[{"log": iv.log}]) for d in ders))

ZERO = iv.mpf(0)
ONE = iv.mpf(1)
TARGET = Fraction(1233, 625)  # 1.9728 exactly


def qiv(q: Fraction | int):
    q = Fraction(q)
    return iv.mpf(q.numerator) / q.denominator


def hull(a: Fraction, b: Fraction):
    A, B = qiv(a), qiv(b)
    return iv.mpf([A.a, B.b])


def symmetric(err):
    return iv.mpf([-1, 1]) * err


def taylor6_integral(bundle, a: Fraction, b: Fraction, n: int, param):
    """Rigorous composite integrated-Taylor enclosure with rational panels."""
    f0, f2, f4, f6 = bundle
    a, b = Fraction(a), Fraction(b)
    if not a < b:
        raise ValueError((a, b))
    step = (b - a) / n
    total = ZERO
    for i in range(n):
        qa = a + i * step
        qb = qa + step
        qm = (qa + qb) / 2
        hq = step / 2
        M = qiv(qm)
        H = qiv(hq)
        X = hull(qa, qb)

        poly = 2*H*f0(M, param) + (H**3)*f2(M, param)/3 + (H**5)*f4(M, param)/60
        rem = abs(f6(X, param)) * (H**7) / 2520
        total += poly + symmetric(rem)
    return total


def evaluate(a: Fraction, n: int = 96):
    a = Fraction(a)
    if not Fraction(50, 29) < a < Fraction(9, 5):
        raise ValueError("certificate only configured for the repaired root neighborhood")

    A = qiv(a)
    C = -iv.log(qiv(a - 1))
    U = Fraction(1, 1) / a
    b = 2*U - 1
    d = 2 - a
    C3 = C + qiv(d)

    # Exact branch conditions required by the reversal formulas.
    assert Fraction(1, 9) < b < Fraction(25, 128)
    assert Fraction(2, 9) < d < Fraction(1, 3)
    assert Fraction(1, 2) < U < Fraction(29, 50)

    plus = (
        taylor6_integral(funcs[0], Fraction(1, 9), b, n, ZERO)
        + taylor6_integral(funcs[1], b, Fraction(25, 128), n, C)
        + taylor6_integral(funcs[2], Fraction(25, 128), Fraction(19, 96), n, C)
    )
    minus = (
        taylor6_integral(funcs[3], Fraction(1, 5), Fraction(2, 9), n, ZERO)
        + taylor6_integral(funcs[4], Fraction(2, 9), d, n, ZERO)
        + taylor6_integral(funcs[5], d, Fraction(1, 3), n, C3)
    )
    E = plus - minus
    K0 = 4*(qiv(2-a) - iv.log(qiv(a-1)))
    K = K0 - E
    diff = K - qiv(TARGET)
    return {"a": a, "U": U, "b": b, "d": d, "C": C, "E_plus": plus,
            "E_minus": minus, "E": E, "K0": K0, "K": K, "diff": diff}


def endpoints(z):
    return z.a, z.b


def show(name, z):
    print(name, z)


def certify(n: int = 96):
    a_lo = Fraction(17510558011, 10_000_000_000)
    a_hi = Fraction(8755279006, 5_000_000_000)  # 1.7510558012 exactly
    a_test = Fraction(219, 125)

    r_lo = evaluate(a_lo, n)
    r_hi = evaluate(a_hi, n)
    r_test = evaluate(a_test, n)

    print(f"G896_TAYLOR_PANELS={n}")
    for label, r in [("a_lo", r_lo), ("a_hi", r_hi), ("a_1752", r_test)]:
        print("---", label, "a=", r["a"], "U=", r["U"])
        print("29/50-U=", Fraction(29, 50) - r["U"])
        show("E_plus=", r["E_plus"])
        show("E_minus=", r["E_minus"])
        show("E=", r["E"])
        show("K=", r["K"])
        show("K-1.9728=", r["diff"])

    # Strict signs certify the crossing endpoints.
    assert r_lo["diff"].a > 0
    assert r_hi["diff"].b < 0

    margin = qiv(TARGET) - r_test["K"]
    assert margin.a > 0
    print("1.9728-K(1.752)=", margin)
    print("CERTIFIED_ROOT: 1.7510558011 < a_* < 1.7510558012")
    print("CERTIFIED_TEST: a=1.752 has K(a)<1.9728")
    print("G896_INTERVAL_TAYLOR_CERTIFICATE=PASS")


if __name__ == "__main__":
    n = int(sys.argv[1]) if len(sys.argv) > 1 else 96
    certify(n)
