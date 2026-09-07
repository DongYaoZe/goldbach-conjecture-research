from __future__ import annotations

"""G1032 rigorous post-peak two-Buchstab certificate.

The new gain is taken only from the descending anatomy branch

    25/128 < t=s+v < 107/480,
    theta(s)=(1+s)/2,
    theta(t)=57/64-3t/2,

with the ordered exposed source block Q2=ell*p.  The same fixed Lichtman
source shrink as frozen G960 is paid at both old and new levels:

    eps=1e-10,  shrink=20 eps.

The code has three finite-certification jobs:

(1) exact rational geometry/source/one-count/freeze/support margins;
(2) an outward interval lower bound for the post-peak saving, using a rational
    rectangle partition and rigorous piecewise-constant lower bounds for
    -Phi'(u) on 3<=u<=5;
(3) the frozen G896 outward interval evaluator for the old one-Buchstab
    coefficient at a=1.75099.

For 3<=u<=5,

  Phi(u) = (1 + int_2^{u-1} log(t-1)/t dt)/u,

so

  -Phi'(u) = [1+I(u)-u*log(u-2)/(u-1)]/u^2.

On a derivative bin [a,b], I(u)>=I(a).  We interval-evaluate the remaining
factor on the whole bin and divide by b^2, obtaining a rigorous lower bound.
Those lower bounds are converted downward to exact binary rationals before
being integrated over the rational rectangle cells.

This certifies explicit real coefficient inequalities only.  It is not a
finite search over Goldbach targets and does not prove binary Goldbach.
"""

from fractions import Fraction as Q
import importlib.util
import math
from pathlib import Path
import mpmath as mp
import sympy as sp

iv = mp.iv
iv.dps = 80

# Fixed theorem/certificate parameters.
EPS = Q(1, 10_000_000_000)       # 1e-10
SHRINK = 20 * EPS                 # 2e-9 total-level shrink
DELTA = Q(1, 1_000_000)           # fixed strict geometric inset
A = Q(175099, 100000)             # 1.75099, strictly below 1.751
TARGET = Q(1233, 625)             # 1.9728
PEAK = Q(25, 128)
TSRC = Q(107, 480)
S0 = Q(11251, 100000)             # 0.11251 > 0.1125 source crossing
# Exact crossing of the two lower walls PEAK-s and u1=5 after source shrink.
SWITCH = Q(147, 1280) + SHRINK / 5
S1 = Q(7, 50)                     # 0.14
ZEXP = Q(1, 20)                   # choose z=x^(1/20) in the exact 2nd Buchstab identity

# Numerical partition parameters.  Exact rectangle boundaries are rational.
NS = 128
NV = 128
DERIV_PARTS = 256
SIMPSON_PANELS = 24

x = sp.symbols('x', positive=True)
gexpr = sp.log(x - 1) / x
d4expr = sp.diff(gexpr, x, 4)
h_u_expr = x * sp.log(x - 2) / (x - 1)
g_iv = sp.lambdify(x, gexpr, modules=[{'log': iv.log}])
d4_iv = sp.lambdify(x, d4expr, modules=[{'log': iv.log}])
h_u_iv = sp.lambdify(x, h_u_expr, modules=[{'log': iv.log}])


def qiv(q: Q):
    q = Q(q)
    return iv.mpf(q.numerator) / q.denominator


def lo_float(z) -> float:
    return float(z.a)


def hi_float(z) -> float:
    return float(z.b)


def simpson_g(a: Q, b: Q, n: int = SIMPSON_PANELS):
    """Outward enclosure of int_a^b log(t-1)/t dt.

    Composite Simpson on exact rational panels; each panel uses the explicit
    fourth-derivative remainder.  Only the derivative hull endpoints pass
    through binary floats, enlarged by one ulp outwards.
    """
    a, b = Q(a), Q(b)
    if a == b:
        return iv.mpf(0)
    assert Q(2) <= a < b <= Q(4)
    h = (b - a) / n
    total = iv.mpf(0)
    for i in range(n):
        qa = a + i * h
        qb = qa + h
        qm = (qa + qb) / 2
        Aiv, Biv, Miv = qiv(qa), qiv(qb), qiv(qm)
        W = Biv - Aiv
        S = W * (g_iv(Aiv) + 4 * g_iv(Miv) + g_iv(Biv)) / 6
        lo = math.nextafter(float(qa), -math.inf)
        hi = math.nextafter(float(qb), math.inf)
        D4 = d4_iv(iv.mpf([lo, hi]))
        err = abs(D4) * (W ** 5) / 2880
        total += S + iv.mpf([-1, 1]) * err
    return total


def derivative_bins(parts: int = DERIV_PARTS):
    """Piecewise exact-rational lower bounds for -Phi'(u) on [3,5]."""
    bins = []
    width = Q(2, parts)
    worst = None
    for j in range(parts):
        a = Q(3) + j * width
        b = a + width
        Ia = simpson_g(Q(2), a - Q(1))
        # For u in [a,b], I(u)>=I(a).  Interval evaluation gives an inclusion
        # hull for h(u)=u log(u-2)/(u-1) on the full bin.
        flo = math.nextafter(float(a), -math.inf)
        fhi = math.nextafter(float(b), math.inf)
        H = h_u_iv(iv.mpf([flo, fhi]))
        numerator = 1 + Ia - H
        lb_iv = numerator / qiv(b * b)
        raw = lo_float(lb_iv)
        # One extra ulp downward makes the stored binary float a certified
        # point lower bound. Fraction.from_float then represents it exactly.
        safe = math.nextafter(raw, -math.inf)
        assert safe > 0, (j, a, b, lb_iv)
        c = Q.from_float(safe)
        bins.append((a, b, c))
        worst = c if worst is None or c < worst else worst
    return bins, worst


def integrate_derivative_lower(a: Q, b: Q, bins) -> Q:
    """Exact integral of the piecewise-constant certified lower envelope."""
    a, b = Q(a), Q(b)
    assert Q(3) <= a < b <= Q(5)
    total = Q(0)
    for lo, hi, c in bins:
        left = max(a, lo)
        right = min(b, hi)
        if left < right:
            total += (right - left) * c
    assert total > 0
    return total


def theta0(s: Q) -> Q:
    return (Q(1) + s) / 2


def theta1(s: Q, v: Q) -> Q:
    return Q(57, 64) - Q(3, 2) * (s + v)


def u0(s: Q, v: Q) -> Q:
    # [theta0(s)-SHRINK-s-v]/v
    return (Q(1) - s - 2 * v - 2 * SHRINK) / (2 * v)


def u1(s: Q, v: Q) -> Q:
    # [theta1(s,v)-SHRINK-s-v]/v
    return (Q(57, 64) - Q(5, 2) * s - Q(5, 2) * v - SHRINK) / v


def low_peak(s: Q) -> Q:
    # Strictly after the anatomy peak t=25/128.
    return PEAK - s + DELTA


def low_u1(s: Q) -> Q:
    # Strictly inside u1<5 after the fixed source shrink.
    return Q(19, 160) - s / 3 - 2 * SHRINK / 15 + DELTA


def upper_gain(s: Q) -> Q:
    # Strictly inside theta1(s+v)>theta0(s); gap is exactly >=3 DELTA/2.
    return Q(25, 96) - Q(4, 3) * s - DELTA


def W_at(s: Q):
    # On the whole retained strip theta0(s)-SHRINK < 1/a, so the outer L
    # integral runs from 1/2 to theta0(s)-SHRINK.
    num = Q(1) + s - 2 * SHRINK
    den = Q(1) - s + 2 * SHRINK
    assert num > den > 0
    return iv.log(qiv(num) / qiv(den))


def exact_geometry_checks():
    assert A < Q(1751, 1000)
    assert S0 < SWITCH < S1 < PEAK
    assert ZEXP < Q(7, 100)  # comfortably below every retained second-prime exponent

    # The upper wall yields a fixed old/new anatomy gap 3*DELTA/2.
    gain_gap = Q(3, 2) * DELTA
    assert gain_gap > 0

    # Strong-source Q3 positivity.  At the worst medium exponent,
    # C >= theta1(t)-t-1/3-14 eps.  The largest t occurs at s=S0,
    # v=upper_gain(S0), so this is an exact lower bound.
    tmax = S0 + upper_gain(S0)
    assert PEAK < tmax < TSRC
    q3_margin = Q(57, 64) - Q(5, 2) * tmax - Q(1, 3) - 14 * EPS
    assert q3_margin > 0

    # Literal P5.2 reserves inherited from the same algebra as G851/G960.
    c2_reserve = 28 * EPS
    c3_reserve = 22 * EPS
    c4_reserve = (Q(23) + 36 * Q(7, 32)) * EPS
    assert min(c2_reserve, c3_reserve, c4_reserve) > 0

    # Full old-level upper transfer for every second prime in the exact
    # Buchstab expansion of every expanded first-prime cell. Worst v<s.
    old_cover = theta0(S1) - SHRINK - 3 * S1
    assert old_cover > 0

    # Physical second-prime order and a concrete z below every retained v.
    vmin = min(low_peak(SWITCH), low_u1(S1))
    assert ZEXP < vmin < S0

    # Moving-p cutoff freeze: all retained v<s and hence s+2v<3 S1<1.
    freeze_power = 3 * S1
    assert freeze_power < 1

    # Outer L support: theta0(S1)-SHRINK is below both 1/a and 29/50.
    U = Q(1) / A
    outer_margin = U - (theta0(S1) - SHRINK)
    endpoint_margin = Q(29, 50) - U
    assert outer_margin > 0
    assert endpoint_margin > 0

    # No-medium fallback: descending theta1 is <= theta(PEAK)=153/256 <2/3.
    nomedium_margin = Q(2, 3) - Q(153, 256)
    assert nomedium_margin == Q(53, 768) > 0

    return {
        'gain_gap': gain_gap,
        'tmax': tmax,
        'q3_margin': q3_margin,
        'c2_reserve': c2_reserve,
        'c3_reserve': c3_reserve,
        'c4_reserve': c4_reserve,
        'old_cover': old_cover,
        'vmin': vmin,
        'freeze_power': freeze_power,
        'outer_margin': outer_margin,
        'endpoint_margin': endpoint_margin,
        'nomedium_margin': nomedium_margin,
    }


def postpeak_saving(bins, ns: int = NS, nv: int = NV):
    total = iv.mpf(0)
    used_area = Q(0)
    used_cells = 0
    skipped_gap_cells = 0
    min_u0 = None
    max_u1 = None
    min_subset_gap = None

    pieces = [
        (S0, SWITCH, low_peak),
        (SWITCH, S1, low_u1),
    ]

    for sa, sb, lower in pieces:
        ds = (sb - sa) / ns
        for i in range(ns):
            slo = sa + i * ds
            shi = slo + ds
            # lower(s) and upper_gain(s) are decreasing; these are therefore
            # inscribed rectangle walls valid for every s in [slo,shi].
            vlo = lower(slo)
            vhi = upper_gain(shi)
            if vlo >= vhi:
                continue
            dv = (vhi - vlo) / nv
            Wlo = W_at(slo)

            for j in range(nv):
                va = vlo + j * dv
                vb = va + dv

                # Both u0,u1 decrease in both s and v on this domain.
                u0min = u0(shi, vb)
                u0max = u0(slo, va)
                u1min = u1(shi, vb)
                u1max = u1(slo, va)

                min_u0 = u0min if min_u0 is None or u0min < min_u0 else min_u0
                max_u1 = u1max if max_u1 is None or u1max > max_u1 else max_u1
                gap = u1min - u0max
                min_subset_gap = gap if min_subset_gap is None or gap < min_subset_gap else min_subset_gap

                # Domain construction guarantees all actual arguments are in
                # (3,5); assert rather than silently use an out-of-branch cell.
                assert Q(3) < u0min <= u0max < Q(5)
                assert Q(3) < u1min <= u1max < Q(5)

                # For a finite rectangle the common guaranteed subinterval
                # [u0max,u1min] can be empty near the gain boundary.  Dropping
                # such a rectangle is safe because the true density is >=0.
                if u0max >= u1min:
                    skipped_gap_cells += 1
                    continue

                diff_lb = integrate_derivative_lower(u0max, u1min, bins)
                # W(s) increases, 1/s decreases, and 1/v^2 decreases.
                factor = 4 * Wlo * (1 / qiv(shi)) * (1 / (qiv(vb) ** 2)) * qiv(diff_lb)
                total += factor * qiv(ds * dv)
                used_area += ds * dv
                used_cells += 1

    return {
        'saving': total,
        'used_area': used_area,
        'used_cells': used_cells,
        'skipped_gap_cells': skipped_gap_cells,
        'min_u0': min_u0,
        'max_u1': max_u1,
        'min_subset_gap': min_subset_gap,
    }


def baseline_from_frozen_g896(root: Path):
    p = root / 'outputs' / 'G896' / 'interval_taylor_certificate.py'
    spec = importlib.util.spec_from_file_location('g896_frozen', str(p))
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod.evaluate(A, 96)


def main():
    root = Path(__file__).resolve().parents[2]

    geom = exact_geometry_checks()
    print('A=', A, float(A))
    print('A<1.751=', A < Q(1751, 1000))
    for k, v in geom.items():
        print(k, '=', v, float(v))

    bins, worst = derivative_bins()
    print('derivative_bins=', len(bins))
    print('worst certified -Phi prime lower=', worst, float(worst))

    post = postpeak_saving(bins)
    print('postpeak source-shrunk saving=', post['saving'])
    print('postpeak used rectangle area=', post['used_area'], float(post['used_area']))
    print('postpeak used cells=', post['used_cells'])
    print('postpeak skipped-gap cells=', post['skipped_gap_cells'])
    print('postpeak actual-argument min u0=', post['min_u0'], float(post['min_u0']))
    print('postpeak actual-argument max u1=', post['max_u1'], float(post['max_u1']))
    print('minimum common-subinterval gap over all cells=', post['min_subset_gap'], float(post['min_subset_gap']))

    base = baseline_from_frozen_g896(root)
    old_excess = base['diff']
    print('G896 old K(a)-1.9728=', old_excess)
    assert old_excess.a > 0

    margin = post['saving'] - old_excess
    print('postpeak saving - old coefficient excess=', margin)
    assert post['saving'].a > old_excess.b, (post['saving'], old_excess, margin)
    assert margin.a > 0

    print('CERTIFIED_POSTPEAK_MARGIN_LOWER=', margin.a)
    print('G1032_A_1_75099_CERTIFICATE=PASS')


if __name__ == '__main__':
    main()
