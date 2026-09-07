from fractions import Fraction
import functools
import math
import sympy as sp
import mpmath as mp

# Self-contained directed interval certificate for the repaired G958 compact core.
# It does not import any unfinished G901 code.
iv = mp.iv
iv.dps = 70
x = sp.symbols('x', positive=True)
g = sp.log(x - 1) / x
d4 = sp.diff(g, x, 4)
g_iv = sp.lambdify(x, g, modules=[{'log': iv.log}])
d4_iv = sp.lambdify(x, d4, modules=[{'log': iv.log}])


def qiv(q):
    q = Fraction(q)
    return iv.mpf(q.numerator) / q.denominator


def simpson_integral(a, b, n=16):
    a, b = Fraction(a), Fraction(b)
    if a == b:
        return iv.mpf(0)
    h = (b - a) / n
    total = iv.mpf(0)
    for i in range(n):
        qa = a + i * h
        qb = qa + h
        qm = (qa + qb) / 2
        A, B, M = qiv(qa), qiv(qb), qiv(qm)
        W = B - A
        S = W / 6 * (g_iv(A) + 4 * g_iv(M) + g_iv(B))
        # nextafter encloses the exact rational subpanel endpoints.
        lo = math.nextafter(float(qa), -math.inf)
        hi = math.nextafter(float(qb), math.inf)
        D = d4_iv(iv.mpf([lo, hi]))
        err = abs(D) * W**5 / 2880
        total += S + iv.mpf([-1, 1]) * err
    return total


@functools.lru_cache(None)
def Phi(q):
    q = Fraction(q)
    assert Fraction(3) <= q <= Fraction(5)
    I = simpson_integral(Fraction(2), q - 1, 16)
    return (1 + I) / qiv(q)


def certify_Phi_decreasing(n=64):
    # For 4<=u<=5,
    # u Phi'(u) = log(u-2)/(u-1) - Phi(u).
    # On each interval [lo,hi], upper-bound the first term at hi and
    # lower-bound Phi(u) by [1+I(lo-1)]/hi.  Negative numerator proves Phi'<0.
    worst_num = None
    for i in range(n):
        lo = Fraction(4) + Fraction(i, n)
        hi = Fraction(4) + Fraction(i + 1, n)
        Ilo = simpson_integral(Fraction(2), lo - 1, 16)
        lower_phi = (1 + Ilo) / qiv(hi)
        H = qiv(hi)
        upper_delay = iv.log(H - 2) / (H - 1)
        num = upper_delay - lower_phi
        assert float(num.b) < 0
        cur = float(num.b)
        worst_num = cur if worst_num is None else max(worst_num, cur)
    return worst_num


PEAK = Fraction(25, 128)
S0 = Fraction(1, 9)
SSTAR = Fraction(147, 1280)
DELTA = Fraction(1, 10_000_000)
LEVEL_SHRINK = Fraction(1, 100_000_000)
A_FINAL = Fraction(4_377_637, 2_500_000)
NS = 8
NV = 8
# Frozen G856 gives upper endpoint 9.1399187670...e-6.  Use the simpler
# exact rational cap 9.14e-6, which is strictly larger and hence conservative.
OLD_EXCESS_CAP = Fraction(914, 100_000_000)


def Wlo(s):
    S = qiv(s)
    return iv.log((1 + S) / (1 - S)).a


def certify():
    sA = S0 + DELTA
    sB = SSTAR - 3 * DELTA
    ds = (sB - sA) / NS
    total = iv.mpf(0)
    used = Fraction(0)
    boxes = 0
    for i in range(NS):
        slo = sA + i * ds
        shi = slo + ds
        vlo = (1 - slo) / 11 + DELTA
        vhi = PEAK - shi - DELTA
        # A full rectangle spanning this entire s-strip may be empty near the
        # triangular tip; discard such a strip rather than use a non-rectangular cell.
        if vlo >= vhi:
            continue
        dv = (vhi - vlo) / NV
        for j in range(NV):
            va = vlo + j * dv
            vb = va + dv
            # On the first anatomy branch both old and new total levels are
            # literally reduced by LEVEL_SHRINK.  u0,u1 decrease in s and v.
            umax = (1 - slo - 2 * va) / (2 * va) - LEVEL_SHRINK / va
            u1min = (1 - shi - vb) / (2 * vb) - LEVEL_SHRINK / vb
            assert Fraction(4) < umax < Fraction(5)
            assert Fraction(4) < u1min < Fraction(5)
            diff = Phi(umax) - Phi(u1min)
            assert float(diff.a) > 0
            factor = (
                4
                * Wlo(slo)
                * (1 / qiv(shi))
                * (1 / (qiv(vb) ** 2))
                * diff
            )
            total += factor * qiv(ds * dv)
            used += ds * dv
            boxes += 1
    return total, used, boxes


worst_num = certify_Phi_decreasing()
saving, area, boxes = certify()
margin = saving - qiv(OLD_EXCESS_CAP)
print('G958 COMPACT INTERVAL CERTIFICATE PASS')
print('a =', A_FINAL, '=', float(A_FINAL))
print('delta =', DELTA, '=', float(DELTA))
print('literal level shrink =', LEVEL_SHRINK, '=', float(LEVEL_SHRINK))
print('frozen G856 conservative old-excess cap =', OLD_EXCESS_CAP, '=', float(OLD_EXCESS_CAP))
print('compact repaired saving =', saving)
print('net repaired margin vs rational old cap =', margin)
print('retained exact area =', area, '=', float(area))
print('retained boxes =', boxes)
print('worst certified upper numerator for Phi derivative =', worst_num)
assert float(saving.a) > float(OLD_EXCESS_CAP)
assert float(margin.a) > 0
print('CERTIFIED: repaired compact core still gives K(1.7510548)<1.9728')
