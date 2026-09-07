from __future__ import annotations
from fractions import Fraction as Q
from functools import lru_cache
from itertools import product
import mpmath as mp
import sympy as sp

# G1023 independent outward certificate.
# This file intentionally imports no G959/G960/G962 computation module.
# It certifies explicit real inequalities only; it is not a finite Goldbach search.
iv=mp.iv
iv.dps=100
mp.mp.dps=100
UNIT=iv.mpf([-1,1])

def qiv(q):
    q=Q(q)
    return iv.mpf(q.numerator)/q.denominator

def lo(x): return x.a
def hi(x): return x.b

def fmt(x,n=60): return mp.nstr(x,n)

x=sp.symbols('x', positive=True)

def make_iv(expr):
    d4=sp.diff(expr,x,4)
    return (sp.lambdify(x,expr,modules=[{'log':iv.log}]),
            sp.lambdify(x,d4,modules=[{'log':iv.log}]))

def validated_simpson(expr,a,b,panels=512):
    a,b=Q(a),Q(b)
    if a==b: return iv.mpf(0)
    assert a<b and panels>0
    f,d4=make_iv(expr)
    step=(b-a)/panels
    W=qiv(step)
    total=iv.mpf(0)
    for j in range(panels):
        qa=a+j*step; qb=qa+step; qm=(qa+qb)/2
        A=qiv(qa); B=qiv(qb); M=qiv(qm)
        simp=W*(f(A)+4*f(M)+f(B))/6
        hull=M+(W/2)*UNIT
        err=abs(d4(hull))*W**5/2880
        total += simp + UNIT*err
    return total

# ---------- Base Route417 coefficient underlying Route426 ----------
s=x
f1=sp.log((1-3*s)/(2*s))*sp.log((1+s)/(1-s))/(s*(1-s))
f2=sp.log((1-3*s)/(2*s))/(s*(1-s))
f3=sp.log((57-224*s)/(64*s))/(s*(57-160*s))
g=sp.log((1-2*s)/s)/(s*(1-s))
j1=g*(sp.log((9*s-1)/(1-s))-2+10*s)
j2=g*(s-sp.log(1-s))
ONE_NINTH=Q(1,9); PEAK=Q(25,128); S19=Q(19,96)
ONE_FIFTH=Q(1,5); TWO_NINTH=Q(2,9); ONE_THIRD=Q(1,3)
LI=Q(1233,625)

def base_excess(a,panels=512):
    a=Q(a); U=Q(1)/a; b=2*U-1; d=2-a
    assert ONE_NINTH<b<PEAK and TWO_NINTH<d<ONE_THIRD
    C=-iv.log(qiv(a-1)); C3=C+qiv(d)
    I1=validated_simpson(f1,ONE_NINTH,b,panels)
    I2=validated_simpson(f2,b,PEAK,panels)
    I3=validated_simpson(f3,PEAK,S19,panels)
    J1=validated_simpson(j1,ONE_FIFTH,TWO_NINTH,panels)
    J2=validated_simpson(j2,TWO_NINTH,d,panels)
    J3=validated_simpson(g,d,ONE_THIRD,panels)
    Eplus=8*I1+8*C*I2+256*C*I3
    Eminus=4*J1+4*J2+4*C3*J3
    E=Eplus-Eminus
    K=4*(qiv(d)+C)-E
    return K, K-qiv(LI)

# ---------- G960 source-shrunk 10x10 two-prime core ----------
EPS=Q(1,10_000_000_000)
SHRINK=20*EPS
S0=Q(1,9); SSTAR=Q(147,1280)
phi_int=sp.log(x-1)/x

@lru_cache(maxsize=None)
def Phi(q):
    q=Q(q); assert Q(399,100)<q<=Q(5)
    J=validated_simpson(phi_int,Q(2),q-1,panels=64)
    return (1+J)/qiv(q)

def certify_phi_decreasing(parts=160):
    # Phi'(u) numerator = u log(u-2)/(u-1) - (1+J(u)).
    # On a subinterval use interval hull for first term and lower J at left.
    worst=None
    for k in range(parts):
        a=Q(399,100)+(Q(5)-Q(399,100))*k/parts
        b=Q(399,100)+(Q(5)-Q(399,100))*(k+1)/parts
        M=qiv((a+b)/2); R=qiv((b-a)/2); U=M+R*UNIT
        T=U*iv.log(U-2)/(U-1)
        Jleft=validated_simpson(phi_int,Q(2),a-1,panels=48)
        ub=hi(T)-1-lo(Jleft)
        if worst is None or float(ub)>float(worst): worst=ub
        assert float(ub)<0
    return worst

def outerW(s):
    s=Q(s)
    return iv.log(qiv(1+s-40*EPS)/qiv(1-s+40*EPS))

def u0e(s,v): return (Q(1)-s-2*v-40*EPS)/(2*v)

def E2_core():
    ns=nv=10
    ds=(SSTAR-S0)/ns
    total=iv.mpf(0); area=Q(0)
    for i in range(ns):
        sa=S0+i*ds; sb=sa+ds
        va=(Q(1)-sa)/11
        vmax=PEAK-sb
        if va>=vmax: continue
        dv=(vmax-va)/nv
        for j in range(nv):
            v0=va+j*dv; v1=v0+dv
            umax=u0e(sa,v0); umin=u0e(sb,v1)
            assert Q(399,100)<umin<umax<Q(9,2)
            assert umin+Q(1,2)<Q(5)
            diff=Phi(umax)-Phi(umin+Q(1,2))
            assert float(lo(diff))>0
            fac=4*outerW(sa)*(1/qiv(sb))*(1/qiv(v1)**2)*diff
            total += fac*qiv(ds*dv)
            area += ds*dv
    assert area==Q(90601,16220160000)
    return total,area

# ---------- G962 third-prime box; independent exact corners + monotone envelope ----------
BS0,BS1=Q(223,2000),Q(9,80)
BV0,BV1=Q(997,10000),Q(1001,10000)
BW0,BW1=Q(947,10000),Q(951,10000)

def theta(t):
    t=Q(t)
    return min((1+t)/2,(Q(32)-34*t)/39,Q(57,64)-3*t/2)

def h_iv(u): return iv.log(u-1)/u

def E3_core():
    # Exact ordering/branch/source margins used by the same explicit disjoint box.
    assert BS0>Q(1,9) and BS0>BV1>BW1 and BV0>BW1
    assert BV1+BW1<PEAK and BS0+BV0>PEAK
    disjoint=BV0+BS0-PEAK
    assert disjoint==Q(1271,80000)>0
    old_margin=min(theta(ss+vv)-(ss+3*vv) for ss,vv in product((BS0,BS1),(BV0,BV1)))-SHRINK
    new_margin=min(theta(vv+ww)-(2*ss+vv+ww) for ss,vv,ww in product((BS0,BS1),(BV0,BV1),(BW0,BW1)))-SHRINK
    gain=min(theta(vv+ww)-theta(ss+vv) for ss,vv,ww in product((BS0,BS1),(BV0,BV1),(BW0,BW1)))
    assert old_margin>0 and new_margin>0 and gain==Q(187,8000)>0

    # Independently instantiate Lichtman's complete 8-term top-three formula
    # (prop:piecewiseeta) at alpha=1, spectral theta=7/32.
    def psi(X,Y): return X if X>=Y else Q(0)
    def source_w(t1,t2,t3):
        A=(Q(66)-34*t3)/107
        B=Q(153,256)-Q(3,8)*t3
        C=Q(1)-2*t2
        return psi(min(A,B,C),(Q(1)+t1)/2)
    source_gap=None
    for ss,vv,ww in product((BS0,BS1),(BV0,BV1),(BW0,BW1)):
        terms={
            'theta(s)':theta(ss),'theta(v)':theta(vv),'theta(s+v)':theta(ss+vv),
            'theta(s+v+w)':theta(ss+vv+ww),'w(s,v,w)':source_w(ss,vv,ww),
            'w(s,w,v)':source_w(ss,ww,vv),
            'psi(theta(s+w),s+2v+w)':psi(theta(ss+ww),ss+2*vv+ww),
            'psi(theta(v+w),2s+v+w)':psi(theta(vv+ww),2*ss+vv+ww),
        }
        winner='psi(theta(v+w),2s+v+w)'
        assert terms[winner]==theta(vv+ww)==max(terms.values())
        gap0=terms[winner]-max(v for k,v in terms.items() if k!=winner)
        source_gap=gap0 if source_gap is None else min(source_gap,gap0)
    assert source_gap==Q(127,8000)>0

    u0s=[];u1s=[]
    for ss,vv,ww in product((BS0,BS1),(BV0,BV1),(BW0,BW1)):
        u0s.append((theta(ss+vv)-SHRINK-ss-vv-ww)/ww)
        u1s.append((theta(vv+ww)-SHRINK-ss-vv-ww)/ww)
    u0min,u0max=min(u0s),max(u0s); u1min,u1max=min(u1s),max(u1s)
    assert Q(2)<u0min<u0max<u1min<u1max<Q(4)
    # h increases on [2,4]; use endpoint envelope.
    dh=h_iv(qiv(u1min))-h_iv(qiv(u0max))
    assert float(lo(dh))>0
    W=iv.log(qiv(1+BS0-40*EPS)/qiv(1-BS0+40*EPS))
    Is=iv.log(qiv(BS1)/qiv(BS0))
    Iv=iv.log(qiv(BV1)/qiv(BV0))
    Iw=1/qiv(BW0)-1/qiv(BW1)
    E3=4*W*dh*Is*Iv*Iw
    assert float(lo(E3))>0
    return E3,disjoint,old_margin,new_margin,gain,(u0min,u0max,u1min,u1max)

def floor_rational_from_lower(lower_interval, digits_after_decimal):
    # Parse a decimal lower endpoint conservatively by taking a lower decimal truncation.
    val=mp.mpf(lower_interval)
    scale=10**digits_after_decimal
    n=mp.floor(val*scale)
    return Q(int(n),scale)

def support(a):
    a=Q(a); U=Q(1)/a
    return Q(29,50)-U, 2*U-1-SSTAR, Q(160,89)-a

def main():
    print('G1023 independent outward certificate')
    worst=certify_phi_decreasing()
    print('Phi decreasing worst numerator upper =',fmt(worst,45))
    E2,area=E2_core()
    E3,disjoint,oldm,newm,gain,ur=E3_core()
    print('E2 interval = [',fmt(lo(E2),80),',',fmt(hi(E2),80),']')
    print('E2 area exact =',area)
    print('E3 interval = [',fmt(lo(E3),80),',',fmt(hi(E3),80),']')
    print('disjoint gap exact =',disjoint)
    print('third old/new/gain margins =',oldm,newm,gain)
    print('third u ranges =',ur)

    # Fixed guaranteed savings: truncate strictly downward at 22 decimal places.
    S2=floor_rational_from_lower(lo(E2),22)
    S3=floor_rational_from_lower(lo(E3),22)
    ST=S2+S3
    assert qiv(S2).b < lo(E2) and qiv(S3).b < lo(E3)
    print('S2_SAFE=',S2,'=',float(S2))
    print('S3_SAFE=',S3,'=',float(S3))
    print('S_TOTAL_SAFE=',ST,'=',float(ST))

    # Verify the requested 1e-11 bracket for the conservative same-core functional.
    requested=[Q(175105467530,100_000_000_000),Q(175105467531,100_000_000_000)]
    reqvals=[]
    for a in requested:
        K,X=base_excess(a,panels=512)
        F=X-qiv(ST); reqvals.append(F)
        print('requested gate a',a,'f=[',fmt(lo(F),65),',',fmt(hi(F),65),'] support=',support(a))
    assert float(lo(reqvals[0]))>0
    assert float(hi(reqvals[1]))<0
    for a in requested:
        a1,a2,a3=support(a); assert a1>0 and a2>0 and a3>0
    print('G1023_REQUESTED_ROOT_BRACKET=PASS')
    print('REQUESTED_ROOT:',requested[0],'< a_safe_core <',requested[1])

if __name__=='__main__':
    main()
