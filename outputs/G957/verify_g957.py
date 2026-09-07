from decimal import Decimal, getcontext
from fractions import Fraction

getcontext().prec = 70

PEAK = Fraction(25, 128)
S0 = Fraction(1, 9)
SSTAR = Fraction(147, 1280)
A0 = Fraction(4377637, 2500000)          # 1.7510548
ASTAR_HI = Fraction(17510558012, 10_000_000_000)  # Route417: a_* < 1.7510558012

# Deliberately huge compared with 70-digit Decimal roundoff.  This guard is
# subtracted from the certified second-Buchstab saving at the end.
GLOBAL_NUMERIC_GUARD = Decimal('1e-10')


def D(q):
    q = Fraction(q)
    return Decimal(q.numerator) / Decimal(q.denominator)


def g(x):
    return (x - 1).ln() / x


def simpson_g(a, b, n=128):
    """Composite Simpson for int_a^b log(x-1)/x dx, with analytic error bound.

    On [2,4], direct differentiation gives
      g''''(x)= -24/(x^5-x^4) -14/(x(x-1)^4) +8/(x^2(x-1)^4)
                -12/(x^3(x-1)^2) +24 log(x-1)/x^5.
    Crude termwise estimates on [2,4] give |g''''| < 13.
    Composite Simpson error <= (b-a) h^4 max|g''''| / 180.
    """
    a, b = D(a), D(b)
    if a == b:
        return Decimal(0), Decimal(0)
    assert Decimal(2) <= a <= b <= Decimal(4)
    assert n % 2 == 0
    h = (b - a) / Decimal(n)
    total = g(a) + g(b)
    for i in range(1, n):
        x = a + Decimal(i) * h
        total += (Decimal(4) if i % 2 else Decimal(2)) * g(x)
    approx = total * h / Decimal(3)
    err = Decimal(13) * (b - a) * (h ** 4) / Decimal(180)
    return approx, err


def phi_interval(q):
    """Normalized upper linear-sieve function Phi=F/(2e^gamma), 3<=q<=5."""
    q = Fraction(q)
    assert Fraction(3) <= q <= Fraction(5)
    I, err = simpson_g(Fraction(2), q - 1)
    Q = D(q)
    return (Decimal(1) + I - err) / Q, (Decimal(1) + I + err) / Q


def log_ratio_lower(s):
    S = D(s)
    # Decimal ln is evaluated at 70-digit precision; the final 1e-10 global guard
    # dwarfs accumulated arithmetic/transcendental roundoff.
    return ((Decimal(1) + S) / (Decimal(1) - S)).ln()


def second_buchstab_core_lower(ns=8, nv=8):
    ds = (SSTAR - S0) / ns
    total = Decimal(0)
    used_area = Fraction(0)
    min_diff = None
    for i in range(ns):
        slo = S0 + i * ds
        shi = slo + ds
        # Inscribed rectangle below the triangle v in [(1-s)/11, PEAK-s].
        vlo = (1 - slo) / 11
        vhi = PEAK - shi
        if vlo >= vhi:
            continue
        dv = (vhi - vlo) / nv
        for j in range(nv):
            va = vlo + j * dv
            vb = va + dv
            # u0=(1-s-2v)/(2v) decreases in both s and v.
            umax = (1 - slo - 2 * va) / (2 * va)
            umin = (1 - shi - 2 * vb) / (2 * vb)
            # Phi is decreasing on [4,5]. Thus
            # Phi(u0)-Phi(u0+1/2) >= Phi(umax)-Phi(umin+1/2).
            p1_lo, _ = phi_interval(umax)
            _, p2_hi = phi_interval(umin + Fraction(1, 2))
            diff = p1_lo - p2_hi
            if diff <= 0:
                continue
            if min_diff is None or diff < min_diff:
                min_diff = diff
            factor = (Decimal(4) * log_ratio_lower(slo)
                      / D(shi) / (D(vb) ** 2) * diff)
            area = ds * dv
            total += factor * D(area)
            used_area += area
    return total - GLOBAL_NUMERIC_GUARD, used_area, min_diff


def old_excess_upper_from_route417():
    """Avoid G901/G856 numerical K(a): use only Route417's root bracket.

    If K(a_*)=1.9728 and a_*<ASTAR_HI, then
      K(A0)-1.9728 = int_{1/a_*}^{1/A0} B(L)/(L(1-L)) dL.
    Since Delta(L)>=0 on the repaired layer, B(L)=4/L-Delta(L)<=4/L.
    On our tiny interval L<2/3, 4/(L^2(1-L)) decreases with L, hence the
    maximum is bounded by its value at 1/ASTAR_HI.
    """
    L0 = Fraction(1, 1) / A0
    Lmin = Fraction(1, 1) / ASTAR_HI
    fmax = Fraction(4, 1) / (Lmin * Lmin * (1 - Lmin))
    return (L0 - Lmin) * fmax


def exact_geometry_checks():
    assert S0 > PEAK / 2
    assert (1 - SSTAR) / 11 == PEAK - SSTAR
    assert Fraction(1, 1) / A0 < Fraction(29, 50)
    assert 2 / A0 - 1 > SSTAR
    # u1=5 at the lower wall; u0>4 at the upper wall over s>=S0.
    assert 10 * PEAK - 1 < 9 * S0
    # No-medium fallback reserve: theta(t)=(1+t)/2 on t<=PEAK.
    assert (1 + PEAK) / 2 == Fraction(153, 256)
    assert Fraction(2, 3) - Fraction(153, 256) == Fraction(53, 768)


if __name__ == '__main__':
    exact_geometry_checks()
    save_lo, area, mindiff = second_buchstab_core_lower(8, 8)
    old_frac = old_excess_upper_from_route417()
    old_hi = D(old_frac)
    margin = save_lo - old_hi
    print('second_buchstab_core_lower_guarded =', save_lo)
    print('used_rectangle_area =', D(area))
    print('minimum_Phi_difference_lower =', mindiff)
    print('old_excess_upper_from_Route417 =', old_hi)
    print('old_excess_upper_exact =', old_frac)
    print('independent_positive_margin =', margin)
    assert save_lo > Decimal('9.79e-6')
    assert old_hi < Decimal('9.34e-6')
    assert margin > Decimal('4.4e-7')
    print('G957 CERTIFICATE: PASS')
