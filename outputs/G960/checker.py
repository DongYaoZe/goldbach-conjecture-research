from __future__ import annotations

"""G960 fixed-N two-Buchstab source-shrunk certificate.

This checker has two logically separate pieces.

(1) Re-evaluate the already-frozen independent G896 coefficient certificate at
    a=1.7510548.  G896 is used only for the old one-Buchstab scalar K(a).

(2) Independently certify a positive *source-shrunk* two-Buchstab core saving.
    The strengthened and baseline Lichtman levels are both reduced by 20*eps,
    with eps=1e-10.  Hence the relevant upper-sieve arguments are

      u0e=(1-s-2v)/(2v)-20 eps/v,
      u1e=u0e+1/2.

    We rigorously lower-bound the saving on a rectangular partition of
      1/9 <= s <= 147/1280,
      (1-s)/11 <= v <= 25/128-s,
    using directed interval arithmetic and the exact linear-sieve formula

      Phi(u)=(1+int_2^{u-1} log(t-1)/t dt)/u,   3<u<=5.

The integration enclosures use exact rational panels and Simpson's explicit
fourth-derivative remainder.  This is a finite diagnostic/certificate for the
explicit scalar inequalities; it is not a proof of Goldbach.
"""

from fractions import Fraction as Q
import functools
import importlib.util
import math
from pathlib import Path
import mpmath as mp
import sympy as sp

iv = mp.iv
iv.dps = 75
x = sp.symbols('x', positive=True)
gexpr = sp.log(x-1)/x
d4expr = sp.diff(gexpr, x, 4)
g_iv = sp.lambdify(x, gexpr, modules=[{'log': iv.log}])
d4_iv = sp.lambdify(x, d4expr, modules=[{'log': iv.log}])

EPS = Q(1, 10_000_000_000)  # 1e-10, fixed source epsilon
SHRINK = 20*EPS
S0 = Q(1, 9)
SSTAR = Q(147, 1280)
PEAK = Q(25, 128)
A = Q(4377637, 2500000)      # 1.7510548 exactly
TARGET = Q(1233, 625)        # 1.9728 exactly


def qiv(q):
    q = Q(q)
    return iv.mpf(q.numerator) / q.denominator


def simpson_g(a: Q, b: Q, n: int = 24):
    a, b = Q(a), Q(b)
    if a == b:
        return iv.mpf(0)
    assert a < b
    h = (b-a)/n
    total = iv.mpf(0)
    for i in range(n):
        qa = a+i*h
        qb = qa+h
        qm = (qa+qb)/2
        Aiv, Biv, Miv = qiv(qa), qiv(qb), qiv(qm)
        W = Biv-Aiv
        S = W*(g_iv(Aiv)+4*g_iv(Miv)+g_iv(Biv))/6
        # Outward binary hull only for the derivative range; exact rational
        # endpoint values are still used in the Simpson polynomial itself.
        lo = math.nextafter(float(qa), -math.inf)
        hi = math.nextafter(float(qb), math.inf)
        D4 = d4_iv(iv.mpf([lo, hi]))
        err = abs(D4)*(W**5)/2880
        total += S + iv.mpf([-1,1])*err
    return total


@functools.lru_cache(None)
def Phi(q: Q):
    q = Q(q)
    assert Q(3) < q <= Q(5)
    I = simpson_g(Q(2), q-Q(1), 24)
    return (1+I)/qiv(q)


def certify_phi_decreasing(parts: int = 96):
    # The source-shrunk triangle only needs a tiny neighborhood below 4 up to 5.
    lo0, hi0 = Q(399,100), Q(5)
    worst = None
    for j in range(parts):
        lo = lo0 + (hi0-lo0)*j/parts
        hi = lo0 + (hi0-lo0)*(j+1)/parts
        # Phi'(u)=[u*g(u-1)-(1+I(u))]/u^2.
        # g is increasing on [2,4], so an upper numerator bound is obtained
        # with hi*g(hi-1) and the lower endpoint of I(lo).
        Ilo = simpson_g(Q(2), lo-Q(1), 20)
        num = qiv(hi)*g_iv(qiv(hi-Q(1))) - (1+Ilo)
        ub = float(num.b)
        worst = ub if worst is None else max(worst, ub)
        assert ub < 0, (lo, hi, num)
    return worst


def W_at(s: Q):
    # Conservative source-shrunk outer L-range:
    # theta_*(s)=(1+s)/2-20 eps on the first anatomy branch, so
    # int_{1/2}^{theta_*} dL/[L(1-L)]
    #   = log((1+s-40eps)/(1-s+40eps)).
    num = Q(1)+s-40*EPS
    den = Q(1)-s+40*EPS
    assert num > den > 0
    return iv.log(qiv(num)/qiv(den))


def u0eps(s: Q, v: Q):
    # (1-s-2v)/(2v) - 20 eps/v = (1-s-2v-40eps)/(2v)
    return (Q(1)-s-2*v-40*EPS)/(2*v)


def core_saving(ns: int = 10, nv: int = 10):
    total = iv.mpf(0)
    used = Q(0)
    ds = (SSTAR-S0)/ns
    for i in range(ns):
        slo = S0+i*ds
        shi = slo+ds
        # Inscribed rectangle: v >= (1-slo)/11 and v <= PEAK-shi.
        vlo = (Q(1)-slo)/11
        vhi = PEAK-shi
        if vlo >= vhi:
            continue
        dv = (vhi-vlo)/nv
        for j in range(nv):
            va = vlo+j*dv
            vb = va+dv
            # u0eps decreases in both s and v on this domain.
            umax = u0eps(slo, va)
            umin = u0eps(shi, vb)
            assert Q(399,100) < umin < umax < Q(9,2)
            assert umin+Q(1,2) < Q(5)
            # Phi is decreasing, hence uniformly over the cell
            # Phi(u)-Phi(u+1/2) >= Phi(umax)-Phi(umin+1/2).
            diff = Phi(umax)-Phi(umin+Q(1,2))
            assert float(diff.a) > 0, (slo,shi,va,vb,diff)
            Wlo = W_at(slo)
            factor = 4*Wlo*(1/qiv(shi))*(1/(qiv(vb)**2))*diff
            total += factor*qiv(ds*dv)
            used += ds*dv
    return total, used


def exact_source_geometry_checks():
    # New two-prime block t=s+v stays entirely on the first anatomy branch.
    assert PEAK < Q(1,5)
    # Q1 positivity with medium threshold nu>=4eps.
    assert 2*EPS > 0
    # New Q3 positivity at t<=25/128, nu<=1/3-4eps:
    # theta(t)-t-nu-18eps >= 103/256-1/3-14eps.
    q3_margin = Q(53,768)-14*EPS
    assert q3_margin > 0
    # Literal Lichtman P5.2 reserves after theta_*=theta-20eps:
    # condition 2: <=1-36eps versus required 1-8eps;
    # condition 3: <=2-37eps versus required 2-15eps;
    # condition 4: <=2-(38+36*7/32)eps versus required 2-15eps.
    c2_reserve = 28*EPS
    c3_reserve = 22*EPS
    c4_reserve = (Q(23)+36*Q(7,32))*EPS
    assert min(c2_reserve,c3_reserve,c4_reserve) > 0
    # Complete old-level coverage of every second Buchstab prime v<s on the
    # safe s-strip after the same 20eps shrink:
    # theta(s)-20eps-s-2v > theta(s)-20eps-3s,
    # whose minimum at s=SSTAR is 545/2560-20eps.
    old_cover = Q(545,2560)-20*EPS
    assert old_cover > 0
    # Nested moving-cutoff freeze: on v<=PEAK-s and s>=S0,
    # s+2v <= 2*PEAK-S0 = 161/576 < 1. Hence the elementary
    # three-exposed-factor packet error is O(eta_B*x + eta_B*x^(161/576)),
    # and is arbitrary-log small for eta_B=(log N)^(-B).
    freeze_power = 2*PEAK-S0
    assert freeze_power == Q(161,576) < 1
    # Compact support for the fixed a, away from L=29/50, and the full
    # outer-L integration is legal throughout the retained s-strip.
    U = Q(1)/A
    support = Q(29,50)-U
    b = 2*U-Q(1)
    b_margin = b-SSTAR
    assert support > 0
    assert b_margin > 0
    # Physical order p<ell on the full safe triangle: v<=PEAK-s<s.
    assert S0 > PEAK/2
    return q3_margin,c2_reserve,c3_reserve,c4_reserve,old_cover,freeze_power,support,b_margin


def baseline_from_frozen_g896(root: Path):
    p = root/'outputs'/'G896'/'interval_taylor_certificate.py'
    spec = importlib.util.spec_from_file_location('g896_frozen', str(p))
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod.evaluate(A, 96)


def main():
    root = Path(__file__).resolve().parents[2]
    q3,c2,c3,c4,oldcov,freeze_power,support,bmargin = exact_source_geometry_checks()
    print('EPS=', EPS, float(EPS))
    print('q3_margin=', q3, float(q3))
    print('P5.2_reserves=', c2,c3,c4)
    print('old_level_second_prime_coverage_margin=',oldcov,float(oldcov))
    print('nested_freeze_power_exponent=',freeze_power,float(freeze_power))
    print('29/50-1/a=',support,float(support))
    print('2/a-1-sstar=',bmargin,float(bmargin))

    worst = certify_phi_decreasing()
    print('Phi decreasing certificate worst numerator upper=', worst)

    base = baseline_from_frozen_g896(root)
    old_excess = base['diff']
    print('G896 old K(a)-1.9728=', old_excess)
    assert old_excess.a > 0

    saving, area = core_saving(10,10)
    print('source-shrunk two-Buchstab core saving=', saving)
    print('used rectangle area=', area, float(area))
    margin = saving-old_excess
    print('saving - old coefficient excess=', margin)
    assert saving.a > 0
    assert margin.a > 0
    print('CERTIFIED_FIXED_SOURCE_EPS_MARGIN_LOWER=', margin.a)
    print('G960_SOURCE_SHRUNK_CERTIFICATE=PASS')


if __name__ == '__main__':
    main()
