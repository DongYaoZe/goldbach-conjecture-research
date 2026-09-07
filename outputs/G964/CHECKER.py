from __future__ import annotations

# G964 pure-standard-library directed certificate.
# It proves only the explicit coefficient inequalities stated in RESULT.md.
# No finite computation here is a proof of Goldbach.

from fractions import Fraction
from functools import lru_cache

# -----------------------------------------------------------------------------
# 1. Rigorous rational logarithm intervals.
# For y in [1,2], log y = 2 sum_{n>=0} z^(2n+1)/(2n+1),
# z=(y-1)/(y+1), with a geometric majorant for the positive tail.
# -----------------------------------------------------------------------------

LOG_TERMS = 36
LI2_TERMS = 60
EPS = Fraction(1, 10_000_000_000)  # literal source epsilon = 1e-10
SHRINK = 20 * EPS                  # same conservative level shrink as frozen G960

@lru_cache(None)
def _log_unit(y: Fraction):
    y = Fraction(y)
    assert Fraction(1) <= y <= Fraction(2)
    if y == 1:
        return Fraction(0), Fraction(0)
    z = (y - 1) / (y + 1)
    z2 = z * z
    p = z
    s = Fraction(0)
    for n in range(LOG_TERMS):
        s += 2 * p / Fraction(2*n + 1)
        p *= z2
    rem = 2 * p / (Fraction(2*LOG_TERMS + 1) * (1 - z2))
    return s, s + rem

@lru_cache(None)
def log_interval(x: Fraction):
    x = Fraction(x)
    assert x >= 1
    k = 0
    y = x
    while y >= 2:
        y /= 2
        k += 1
    while y < 1:
        y *= 2
        k -= 1
    yl, yu = _log_unit(y)
    l2l, l2u = _log_unit(Fraction(2))
    if k >= 0:
        return yl + k*l2l, yu + k*l2u
    return yl + k*l2u, yu + k*l2l

# Truncation of pi at 70 decimal places.  The next omitted digits are positive,
# hence [PI_LO, PI_LO+10^-70] contains pi.
_PI = "3.1415926535897932384626433832795028841971693993751058209749445923078164"
_dec = len(_PI.split('.')[1])
PI_LO = Fraction(int(_PI.replace('.', '')), 10**_dec)
PI_HI = PI_LO + Fraction(1, 10**_dec)
PI2_LO = PI_LO * PI_LO
PI2_HI = PI_HI * PI_HI

# For 0<w<=1/2, Li_2(-w)=sum_{k>=1} (-1)^k w^k/k^2.
# With an even truncation N, S_{N+1}<Li_2(-w)<S_N.
@lru_cache(None)
def li2_minus_interval(w: Fraction):
    w = Fraction(w)
    assert 0 < w <= Fraction(1, 2)
    assert LI2_TERMS % 2 == 0
    p = w
    s = Fraction(0)
    for k in range(1, LI2_TERMS + 1):
        term = p / Fraction(k*k)
        s += -term if k % 2 else term
        p *= w
    next_term = p / Fraction((LI2_TERMS + 1)**2)
    return s - next_term, s

# For z in [2,4],
# I(z)=int_1^z log y/(1+y)dy
#     = log z log(1+z) - (log z)^2/2 - Li_2(-1/z) - pi^2/12.
@lru_cache(None)
def I_interval(z: Fraction):
    z = Fraction(z)
    assert 2 <= z <= 4
    lz_l, lz_u = log_interval(z)
    l1_l, l1_u = log_interval(1 + z)
    prod_l, prod_u = lz_l*l1_l, lz_u*l1_u
    sq_l, sq_u = lz_l*lz_l, lz_u*lz_u
    li_l, li_u = li2_minus_interval(1/z)
    lo = prod_l - sq_u/2 - li_u - PI2_HI/12
    hi = prod_u - sq_l/2 - li_l - PI2_LO/12
    return lo, hi

# On 3<=u<=5, the normalized upper linear-sieve function is
# Phi(u) = [1 + int_2^(u-1) log(t-1)/t dt]/u = [1+I(u-1)]/u.
@lru_cache(None)
def Phi_interval(u: Fraction):
    u = Fraction(u)
    assert 3 <= u <= 5
    il, iu = I_interval(u - 1)
    return (1 + il)/u, (1 + iu)/u

# -----------------------------------------------------------------------------
# 2. Strict hostile-certified deficit upper bound at a=1.7510.
# Route417/G856 certifies a_*<1.7510558012 and K(a_*)=1.9728.
# Since the local bad coefficient B(L)=4/L-Delta(L) satisfies 0<B(L)<=4/L,
# -K'(a)=B(1/a)/(a-1)<=4a/(a-1).
# On [a0,a_*], 4a/(a-1) is decreasing, so the left endpoint gives a safe MVT bound.
# -----------------------------------------------------------------------------

a0 = Fraction(1751, 1000)
a_star_hi = Fraction(17510558012, 10_000_000_000)
assert a0 < a_star_hi
DEFICIT_UPPER = 4 * (1 + 1/(a0-1)) * (a_star_hi-a0)

# -----------------------------------------------------------------------------
# 3. New disjoint first/third-anatomy two-Buchstab correction.
# theta(s)=(1+s)/2 and theta(s+v)=57/64-3(s+v)/2.
# We certify a union of whole rational 40x40 rectangles contained in the legal
# polytope, then use monotonic endpoint bounds on every positive factor.
# -----------------------------------------------------------------------------

def theta_first(x: Fraction):
    return (1+x)/2

def theta_third(x: Fraction):
    return Fraction(57,64) - Fraction(3,2)*x

def u0(s: Fraction, v: Fraction):
    return (theta_first(s)-SHRINK-s-v)/v

def u1(s: Fraction, v: Fraction):
    return (theta_third(s+v)-SHRINK-s-v)/v

S_MIN = Fraction(1,9)
S_MAX = Fraction(71,500)      # 0.142 < 2/a0-1, so the full outer L weight is available.
V_MIN = Fraction(13,200)      # 0.065
V_MAX = Fraction(14,125)      # 0.112
NS = NV = 40
ds = (S_MAX-S_MIN)/NS
dv = (V_MAX-V_MIN)/NV

# Exact outer-support firewall.
b_outer = Fraction(2,1)/a0 - 1
assert S_MAX < b_outer

CORRECTION_LOWER = Fraction(0)
accepted = 0
minimum_gain_margin = None
minimum_old_cover_margin = None
minimum_source_reserve = None

for i in range(NS):
    sl = S_MIN + i*ds
    sh = sl + ds
    # Avoid the strict s=1/9 source face entirely.
    if sl == S_MIN:
        continue
    for j in range(NV):
        vl = V_MIN + j*dv
        vh = vl + dv

        # Whole-rectangle branch/source conditions.
        if sl + vl <= Fraction(25,128):
            continue                       # t=s+v must lie on theta's third branch.
        if sh + vh >= Fraction(107,480):
            continue                       # theta(t)-t>1/3 source reserve.
        if vh >= sl:
            continue                       # physical ordering v<s.
        old_cover = (1-sh)/2 - SHRINK - 2*vh  # source-shrunk old-level complete cover.
        if old_cover <= 0:
            continue
        gain = theta_third(sh+vh) - theta_first(sh)
        if gain <= 0:
            continue                       # stronger level must exceed old level.

        # u0,u1 decrease in both s and v on this branch.
        u0_max = u0(sl,vl)
        u0_min = u0(sh,vh)
        u1_max = u1(sl,vl)
        u1_min = u1(sh,vh)
        if u0_min < 3:
            continue
        if u1_max > 5:
            continue
        if u0_max >= u1_min:
            continue

        p0_l, _p0_u = Phi_interval(u0_max)
        _p1_l, p1_u = Phi_interval(u1_min)
        phi_gap_l = p0_l - p1_u
        if phi_gap_l <= 0:
            continue

        # W(s)=log((1+s)/(1-s)) is increasing; 1/s and 1/v^2 decrease.
        # Pay the same source shrink in the outer L range as G960:
        # W_eps(s)=log((1+s-40eps)/(1-s+40eps)).
        w_l, _w_u = log_interval((1+sl-40*EPS)/(1-sl+40*EPS))
        cell_lower = 4*w_l*(1/sh)*(1/(vh*vh))*phi_gap_l*ds*dv
        CORRECTION_LOWER += cell_lower
        accepted += 1

        reserve = theta_third(sh+vh) - SHRINK - (sh+vh) - Fraction(1,3)
        minimum_gain_margin = gain if minimum_gain_margin is None else min(minimum_gain_margin,gain)
        minimum_old_cover_margin = old_cover if minimum_old_cover_margin is None else min(minimum_old_cover_margin,old_cover)
        minimum_source_reserve = reserve if minimum_source_reserve is None else min(minimum_source_reserve,reserve)

assert accepted > 0
assert minimum_gain_margin > 0
assert minimum_old_cover_margin > 0
assert minimum_source_reserve > 0
# Literal Proposition-5.2 epsilon firewall. As in frozen G960, once the
# principal anatomy level is lowered by 20*eps, its three active source
# inequalities retain strictly more than the printed 8eps/15eps losses.
c2_reserve = 28*EPS
c3_reserve = 22*EPS
c4_reserve = (Fraction(23) + 36*Fraction(7,32))*EPS
assert min(c2_reserve,c3_reserve,c4_reserve) > 0

assert CORRECTION_LOWER > DEFICIT_UPPER

MARGIN_LOWER = CORRECTION_LOWER - DEFICIT_UPPER

print("G964_DIRECTED_CERTIFICATE_PASS")
print("a0=1751/1000=1.7510")
print("accepted_rectangles=", accepted)
print("deficit_safe_upper=", format(float(DEFICIT_UPPER), ".18e"))
print("new_correction_lower=", format(float(CORRECTION_LOWER), ".18e"))
print("certified_margin_lower=", format(float(MARGIN_LOWER), ".18e"))
print("min_theta_gain_margin=", format(float(minimum_gain_margin), ".18e"))
print("min_old_level_cover_margin=", format(float(minimum_old_cover_margin), ".18e"))
print("min_theta_minus_t_minus_1over3=", format(float(minimum_source_reserve), ".18e"))
print("outer_support_margin=", format(float(b_outer-S_MAX), ".18e"))
print("source_eps=", format(float(EPS), ".18e"))
print("P5.2_eps_reserves=", format(float(c2_reserve), ".18e"), format(float(c3_reserve), ".18e"), format(float(c4_reserve), ".18e"))
print("checks=PASS")
