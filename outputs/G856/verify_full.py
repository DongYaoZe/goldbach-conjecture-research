from __future__ import annotations
from fractions import Fraction
import math
import sympy as sp
import mpmath as mp

iv = mp.iv
iv.dps = 70
x, c = sp.symbols("x c", positive=True)
log = sp.log

# Complete repaired-support correction E(a), valid when
# U=1/a<29/50 and the extension of Lemma 5.2 is admitted.
# Reverse the (L,s) integral exactly.  Near the expected root:
# 1/9 < sU=2/a-1 < 25/128, and 2/9 < x0=2-a < 1/3.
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
    step = (b-a)/n
    total = iv.mpf(0)
    for i in range(n):
        qa = a+i*step
        qb = qa+step
        qm = (qa+qb)/2
        A,B,M=qiv(qa),qiv(qb),qiv(qm)
        W=B-A
        S=W/6*(f(A,param)+4*f(M,param)+f(B,param))
        lo=math.nextafter(float(qa),-math.inf)
        hi=math.nextafter(float(qb),math.inf)
        D4=d4(iv.mpf([lo,hi]),param)
        err=abs(D4)*W**5/2880
        total += S + iv.mpf([-1,1])*err
    return total

TARGET=qiv(Fraction(1233,625))

def full_eval(a: Fraction, panels=64):
    a=Fraction(a)
    A=qiv(a)
    U=1/A
    C=iv.log(U/(1-U))      # = -log(a-1)
    C3=C + 2-A             # integral_L 1/[L^2(1-L)] from 1/2 to U
    sU=Fraction(2,1)/a - 1 # 2/a-1
    x0=Fraction(2,1)-a     # 2-a
    assert Fraction(1,9) < sU < Fraction(25,128)
    assert Fraction(2,9) < x0 < Fraction(1,3)
    assert Fraction(1,2) < Fraction(1,1)/a < Fraction(29,50)

    ep = (
        validated_simpson(*funcs[0], Fraction(1,9), sU, panels, C)
        + validated_simpson(*funcs[1], sU, Fraction(25,128), panels, C)
        + validated_simpson(*funcs[2], Fraction(25,128), Fraction(19,96), panels, C)
    )
    em = (
        validated_simpson(*funcs[3], Fraction(1,5), Fraction(2,9), panels, C)
        + validated_simpson(*funcs[4], Fraction(2,9), x0, panels, C)
        + validated_simpson(*funcs[5], x0, Fraction(1,3), panels, C3)
    )
    E=ep-em
    K0=4*(2-A-iv.log(A-1))
    K=K0-E
    return K0,ep,em,E,K,K-TARGET

candidates=[
    Fraction(175105580,100000000), # 1.75105580
    Fraction(175105581,100000000), # 1.75105581
    Fraction(219,125),             # 1.752
]
results={}
for a in candidates:
    results[a]=full_eval(a)
    K0,ep,em,E,K,d=results[a]
    print('a=', float(a), 'exact=', a, flush=True)
    print('  K0=',K0, flush=True)
    print('  Eplus=',ep, flush=True)
    print('  Eminus=',em, flush=True)
    print('  E=',E, flush=True)
    print('  K=',K, flush=True)
    print('  K-1.9728=',d, flush=True)

lo=results[candidates[0]][-1]
hi=results[candidates[1]][-1]
assert float(lo.a)>0
assert float(hi.b)<0
margin=TARGET-results[Fraction(219,125)][-2]
assert float(margin.a)>0
print('CERTIFIED FULL ROOT BRACKET: 1.75105580 < a_full < 1.75105581', flush=True)
print('CERTIFIED FULL TEST POINT: a=219/125=1.752 has K_full(a)<1.9728', flush=True)
print('support margin at a=219/125: tau-21/50 = 101/10950 > 0', flush=True)
