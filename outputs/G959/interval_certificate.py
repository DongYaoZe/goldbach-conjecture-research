from __future__ import annotations

from fractions import Fraction as Q
from functools import lru_cache
import mpmath as mp
import sympy as sp

iv = mp.iv
iv.dps = 90

# ---------------------------------------------------------------------------
# Exact-rational -> outward interval helpers
# ---------------------------------------------------------------------------

def qiv(q: Q | int) -> object:
    q = Q(q)
    return iv.mpf(q.numerator) / q.denominator


def lower(x):
    return x.a


def upper(x):
    return x.b


def strictly_positive(x) -> bool:
    return float(lower(x)) > 0.0


def strictly_negative(x) -> bool:
    return float(upper(x)) < 0.0


def fmt(x, digits=45):
    return mp.nstr(x, digits)


# ---------------------------------------------------------------------------
# Generic validated Simpson rule.
# Each panel has exact rational endpoints and uses an explicit fourth-
# derivative remainder |R| <= w^5 sup|f^(4)| / 2880.
# No ordinary floating-point hull is used.
# ---------------------------------------------------------------------------

_x = sp.symbols('x', positive=True)


def make_iv_function(expr):
    d4 = sp.diff(expr, _x, 4)
    f_iv = sp.lambdify(_x, expr, modules=[{'log': iv.log}])
    d4_iv = sp.lambdify(_x, d4, modules=[{'log': iv.log}])
    return f_iv, d4_iv


def simpson_expr(expr, a: Q, b: Q, panels: int = 384):
    a, b = Q(a), Q(b)
    if a == b:
        return iv.mpf(0)
    assert a < b
    f_iv, d4_iv = make_iv_function(expr)
    step = (b - a) / panels
    total = iv.mpf(0)
    unit = iv.mpf([-1, 1])
    for j in range(panels):
        qa = a + j * step
        qb = qa + step
        qm = (qa + qb) / 2
        W = qiv(step)
        A, B, M = qiv(qa), qiv(qb), qiv(qm)
        S = W / 6 * (f_iv(A) + 4 * f_iv(M) + f_iv(B))
        # Exact-rational panel hull via midpoint + radius*[-1,1].
        X = M + (W / 2) * unit
        D4 = d4_iv(X)
        err = abs(D4) * W**5 / 2880
        total += S + unit * err
    return total


# ---------------------------------------------------------------------------
# Hostile-certified Route417 / G896 exact six-integral scalar functional.
# This implementation is independent of G901's wrapper and of G856's code.
# ---------------------------------------------------------------------------

s = _x
f1 = sp.log((1 - 3*s)/(2*s)) * sp.log((1+s)/(1-s)) / (s*(1-s))
f2 = sp.log((1 - 3*s)/(2*s)) / (s*(1-s))
f3 = sp.log((57 - 224*s)/(64*s)) / (s*(57 - 160*s))

g = sp.log((1 - 2*s)/s) / (s*(1-s))
j1 = g * (sp.log((9*s - 1)/(1-s)) - 2 + 10*s)
j2 = g * (s - sp.log(1-s))

ONE_NINTH = Q(1, 9)
PEAK = Q(25, 128)
S19 = Q(19, 96)
ONE_FIFTH = Q(1, 5)
TWO_NINTH = Q(2, 9)
ONE_THIRD = Q(1, 3)
LI = Q(1233, 625)  # 1.9728 exactly


def old_route417(a: Q, panels: int = 384):
    a = Q(a)
    U = Q(1, 1) / a
    b = 2*U - 1
    d = 2 - a
    assert ONE_NINTH < b < PEAK
    assert TWO_NINTH < d < ONE_THIRD

    C = -iv.log(qiv(a - 1))
    C3 = C + qiv(d)

    I1 = simpson_expr(f1, ONE_NINTH, b, panels)
    I2 = simpson_expr(f2, b, PEAK, panels)
    I3 = simpson_expr(f3, PEAK, S19, panels)
    J1 = simpson_expr(j1, ONE_FIFTH, TWO_NINTH, panels)
    J2 = simpson_expr(j2, TWO_NINTH, d, panels)
    J3 = simpson_expr(g, d, ONE_THIRD, panels)

    Eplus = 8*I1 + 8*C*I2 + 256*C*I3
    Eminus = 4*J1 + 4*J2 + 4*C3*J3
    E = Eplus - Eminus
    K0 = 4*(qiv(d) + C)
    K = K0 - E
    excess = K - qiv(LI)
    return K, excess, E


# ---------------------------------------------------------------------------
# Primary linear-sieve upper function on 4 <= u <= 5.
# With Phi=F/(2 e^gamma), the published DDE and f-branch give
# Phi(u) = [1 + int_2^(u-1) log(t-1)/t dt] / u.
# We evaluate the integral outward by the same independent Simpson engine.
# ---------------------------------------------------------------------------

phi_integrand = sp.log(s - 1) / s

@lru_cache(maxsize=None)
def phi_point(q: Q, panels: int = 48):
    q = Q(q)
    assert Q(3) <= q <= Q(5)
    J = simpson_expr(phi_integrand, Q(2), q - 1, panels)
    return (1 + J) / qiv(q)


def certify_phi_decreasing(parts: int = 256):
    # Phi'(u) has numerator u*log(u-2)/(u-1) - (1+J(u)).
    # J is increasing on [4,5], so J(u) >= J(lo) on each interval.
    worst_upper = None
    unit = iv.mpf([-1, 1])
    for i in range(parts):
        lo = Q(4) + Q(i, parts)
        hi = Q(4) + Q(i+1, parts)
        mid = (lo + hi)/2
        rad = (hi - lo)/2
        U = qiv(mid) + qiv(rad)*unit
        T = U * iv.log(U - 2) / (U - 1)
        Jlo = simpson_expr(phi_integrand, Q(2), lo - 1, 48)
        num_upper = upper(T) - 1 - lower(Jlo)
        if worst_upper is None or float(num_upper) > float(worst_upper):
            worst_upper = num_upper
        assert float(num_upper) < 0.0
    return worst_upper


# ---------------------------------------------------------------------------
# Exact G901 8x8 retained rectangle core, independently reconstructed.
# The lower bound is the same conservative factorization used in the candidate:
#   W(s)>=W(s_lo), 1/s>=1/s_hi, 1/v^2>=1/v_hi^2,
# and Phi decreasing supplies
#   Phi(u0)-Phi(u0+1/2) >= Phi(u_max)-Phi(u_min+1/2).
# ---------------------------------------------------------------------------

S0 = Q(1, 9)
SSTAR = Q(147, 1280)


def w_lower(slo: Q):
    S = qiv(slo)
    return iv.log((1+S)/(1-S))


def core_8x8():
    ns = nv = 8
    ds = (SSTAR - S0) / ns
    total = iv.mpf(0)
    used_area = Q(0)

    for i in range(ns):
        slo = S0 + i*ds
        shi = slo + ds
        # Inscribed rectangle in the sloping triangle.
        vlo = (1 - slo) / 11
        vhi = PEAK - shi
        if vlo >= vhi:
            continue
        dv = (vhi - vlo) / nv

        for j in range(nv):
            va = vlo + j*dv
            vb = va + dv
            # u0 decreases in both s and v.
            umax = (1 - slo - 2*va) / (2*va)
            umin = (1 - shi - 2*vb) / (2*vb)
            assert Q(4) < umin < umax <= Q(9,2)
            assert umax + Q(1,2) <= Q(5)

            p_left = phi_point(umax)
            p_right = phi_point(umin + Q(1,2))
            diff = p_left - p_right
            assert strictly_positive(diff)

            factor = (
                4
                * w_lower(slo)
                * (1 / qiv(shi))
                * (1 / (qiv(vb)**2))
                * diff
            )
            area = ds * dv
            total += factor * qiv(area)
            used_area += area

    return total, used_area


# ---------------------------------------------------------------------------
# Conservative threshold from the same explicit core.
# We deliberately use a fixed rational lower bound S_SAFE below the independently
# certified core lower endpoint so the root comparison is transparent.
# ---------------------------------------------------------------------------

S_G901_SAFE = Q(97912592109, 10**16)   # 9.7912592109e-6, below G901's quoted lower endpoint
S_CORE_SAFE = Q(97914805870, 10**16)   # 9.7914805870e-6, below this independent core lower endpoint
A_TARGET = Q(4377637, 2500000)          # 1.7510548
A_ROOT_LO = Q(175105472863, 10**11)     # 1.75105472863
A_ROOT_HI = Q(175105472864, 10**11)     # 1.75105472864


def support_checks(a: Q):
    U = Q(1)/a
    b = 2*U - 1
    return {
        'U_below_29_50': Q(29,50) - U,
        'b_above_sstar': b - SSTAR,
    }


def main():
    worst = certify_phi_decreasing(256)
    core, area = core_8x8()
    Kt, Xt, Et = old_route417(A_TARGET, panels=384)
    margin_g901 = qiv(S_G901_SAFE) - Xt
    margin_core = core - Xt

    Klo, Xlo, _ = old_route417(A_ROOT_LO, panels=384)
    Khi, Xhi, _ = old_route417(A_ROOT_HI, panels=384)
    flo = Xlo - qiv(S_CORE_SAFE)
    fhi = Xhi - qiv(S_CORE_SAFE)

    print('G959 independent outward/interval certificate')
    print('Phi decreasing worst numerator upper =', fmt(worst, 35))
    print('core area exact =', area, '=', float(area))
    print('core lower-bound interval = [', fmt(lower(core), 50), ',', fmt(upper(core), 50), ']')
    print('S_G901_SAFE =', S_G901_SAFE, '=', float(S_G901_SAFE))
    print('S_CORE_SAFE =', S_CORE_SAFE, '=', float(S_CORE_SAFE))
    print('target a =', A_TARGET, '=', float(A_TARGET))
    print('old K(a) interval = [', fmt(lower(Kt), 50), ',', fmt(upper(Kt), 50), ']')
    print('old excess K-1.9728 = [', fmt(lower(Xt), 50), ',', fmt(upper(Xt), 50), ']')
    print('replicated G901-safe margin = [', fmt(lower(margin_g901), 50), ',', fmt(upper(margin_g901), 50), ']')
    print('same-core sharpened margin = [', fmt(lower(margin_core), 50), ',', fmt(upper(margin_core), 50), ']')
    print('root low a =', A_ROOT_LO, 'f=old_excess-S_CORE_SAFE = [', fmt(lower(flo),45), ',', fmt(upper(flo),45), ']')
    print('root high a =', A_ROOT_HI, 'f=old_excess-S_CORE_SAFE = [', fmt(lower(fhi),45), ',', fmt(upper(fhi),45), ']')
    print('support target =', support_checks(A_TARGET))
    print('support root low =', support_checks(A_ROOT_LO))
    print('safe explicit improvement from 1.7510548 to 1.75105472864 =', A_TARGET - A_ROOT_HI, '=', float(A_TARGET-A_ROOT_HI))

    # Load-bearing assertions.
    assert float(lower(core)) > float(qiv(S_G901_SAFE).b)
    assert float(lower(core)) > float(qiv(S_CORE_SAFE).b)
    assert strictly_positive(Xt)
    assert strictly_positive(margin_g901)
    assert strictly_positive(margin_core)
    assert strictly_positive(flo)
    assert strictly_negative(fhi)
    for a in (A_TARGET, A_ROOT_LO, A_ROOT_HI):
        chk = support_checks(a)
        assert chk['U_below_29_50'] > 0
        assert chk['b_above_sstar'] > 0

    # The expected exact retained area is independently checked.
    assert area == Q(168259, 31142707200)
    print('G959_INTERVAL_CERTIFICATE=PASS')


if __name__ == '__main__':
    main()
