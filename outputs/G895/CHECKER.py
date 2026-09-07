from __future__ import annotations

"""G895 validated numerical checker.

This checker certifies only the finite analytic inequalities used in G895.
The infinite theorem relies on the proved project modules and published theorem
interfaces documented in RESULT.md.

We evaluate the full repaired-support correction

 E(a) = integral_{1/2}^{1/a} Delta(L)/(L(1-L)) dL,
 K(a) = 4(2-a-log(a-1)) - E(a),

near its unique crossing with 1233/625.  The double integral is reversed
algebraically into six smooth one-dimensional pieces.  Each piece is enclosed
using interval arithmetic plus the exact Simpson fourth-derivative remainder.
"""

from fractions import Fraction as F
import math
import sympy as sp
import mpmath as mp

iv = mp.iv
iv.dps = 70
x, c = sp.symbols("x c", positive=True)
log = sp.log

# Positive term after reversing (L,s).  On 1/9 <= s <= 25/128,
# theta(s)=(1+s)/2.  On 25/128 <= s <= 19/96,
# theta(s)=57/64-3s/2.
p1_moving = 8*log((1-3*x)/(2*x))*log((1+x)/(1-x))/(x*(1-x))
p1_fixed  = 8*log((1-3*x)/(2*x))*c/(x*(1-x))
p3_fixed  = 256*log((57-224*x)/(64*x))*c/(x*(57-160*x))

# Negative h(L/s-1) term after x=s/L.  h is nonzero only for 1/5<x<1/3.
g = log((1-2*x)/x)/(x*(1-x))
n1 = 4*g*(log((9*x-1)/(1-x)) - 2 + 10*x)
n2 = 4*g*(x - log(1-x))
n3 = 4*g*c

exprs = [p1_moving, p1_fixed, p3_fixed, n1, n2, n3]
compiled = []
for expr in exprs:
    d4 = sp.diff(expr, x, 4)
    compiled.append((
        sp.lambdify((x, c), expr, modules=[{"log": iv.log}]),
        sp.lambdify((x, c), d4, modules=[{"log": iv.log}]),
    ))


def qiv(q: F | int):
    q = F(q)
    return iv.mpf(q.numerator) / iv.mpf(q.denominator)


def simpson_enclosure(f, d4, a: F, b: F, panels: int, param):
    a, b = F(a), F(b)
    assert a < b and panels >= 1
    step = (b-a)/panels
    out = iv.mpf(0)
    for j in range(panels):
        qa = a + j*step
        qb = qa + step
        qm = (qa+qb)/2
        A, B, M = qiv(qa), qiv(qb), qiv(qm)
        W = B-A
        S = W/6*(f(A,param)+4*f(M,param)+f(B,param))

        # The exact rational derivative panel is contained in this widened
        # binary64 interval.  Interval evaluation then bounds max |f''''|.
        lo = math.nextafter(float(qa), -math.inf)
        hi = math.nextafter(float(qb),  math.inf)
        D4 = d4(iv.mpf([lo, hi]), param)
        err = abs(D4) * W**5 / 2880
        out += S + iv.mpf([-1,1])*err
    return out


TARGET = qiv(F(1233,625))


def evaluate(a: F, panels: int = 256):
    a = F(a)
    U = F(a.denominator, a.numerator)   # exact 1/a
    b = 2*U - 1                         # s where (1+s)/2=U
    d = 2 - a                           # x where 1/(2-x)=U

    # Branch structure used in the exact reversal, valid throughout the
    # root-to-1.752 certification interval.
    assert F(1,9) < b < F(25,128)
    assert F(2,9) < d < F(1,3)
    assert F(1,2) < U < F(29,50)

    A = qiv(a)
    C = -iv.log(A-1)                    # log(U/(1-U))
    C3 = C + 2 - A                      # int_{1/2}^U dL/[L^2(1-L)]

    vals = [
        simpson_enclosure(*compiled[0], F(1,9), b, 256, C),
        simpson_enclosure(*compiled[1], b, F(25,128), 256, C),
        simpson_enclosure(*compiled[2], F(25,128), F(19,96), 256, C),
        simpson_enclosure(*compiled[3], F(1,5), F(2,9), 256, C),
        simpson_enclosure(*compiled[4], F(2,9), d, 256, C),
        simpson_enclosure(*compiled[5], d, F(1,3), 256, C3),
    ]
    ep = vals[0]+vals[1]+vals[2]
    em = vals[3]+vals[4]+vals[5]
    E = ep-em
    K0 = 4*(2-A-iv.log(A-1))
    K = K0-E
    return dict(a=a,U=U,b=b,d=d,Eplus=ep,Eminus=em,E=E,K0=K0,K=K,diff=K-TARGET)


def lower(z): return float(z.a)
def upper(z): return float(z.b)

# Exact support and monotonicity side checks.
# Repaired transfer requires U<29/50, equivalently tau=1-U>21/50.
a_root_lo = F(17510558011, 10_000_000_000)  # 1.7510558011
a_root_hi = F(17510558012, 10_000_000_000)  # 1.7510558012
a_test = F(219,125)                          # 1.752
assert a_root_lo > F(50,29)
assert 1/a_root_lo < F(29,50)
assert 1-1/a_root_lo > F(21,50)
assert F(19,32)-F(29,50) == F(11,800) > 0
assert 2*F(29,50)-1 < F(19,96)

# For 0<=u<=4 the relevant lower-sieve gain obeys 0<=h(u)<=1/3.
# Hence Delta(L)<=4*(1/3)*int_{1/9}^{19/96}s^{-2}ds=100/19.
DELTA_COARSE = F(100,19)
assert DELTA_COARSE < 4*F(50,29)

rlo = evaluate(a_root_lo)
rhi = evaluate(a_root_hi)
rtest = evaluate(a_test)

print('G895_INTERVAL_CHECK')
for tag,r in [('ROOT_LO',rlo),('ROOT_HI',rhi),('A_1_752',rtest)]:
    print(tag, 'a=', float(r['a']))
    print('  U=', float(r['U']))
    print('  Eplus=', r['Eplus'])
    print('  Eminus=', r['Eminus'])
    print('  E=', r['E'])
    print('  K=', r['K'])
    print('  K-1.9728=', r['diff'])

assert lower(rlo['diff']) > 0.0
assert upper(rhi['diff']) < 0.0
margin_test = TARGET-rtest['K']
assert lower(margin_test) > 0.0

print('ROOT_BRACKET: 1.7510558011 < a_* < 1.7510558012')
print('STRICT_TEST: K(1.752) < 1.9728')
print('MONOTONICITY_COARSE: Delta <= 100/19 < 200/29 <= 4a on repaired support')
print('G895 CHECKER PASS')

