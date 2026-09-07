from __future__ import annotations
from fractions import Fraction as Q
from itertools import product
import importlib.util
import mpmath as mp

iv = mp.iv
iv.dps = 70

# ---------- exact source geometry, independently reimplemented ----------
S0,S1=Q(223,2000),Q(9,80)
V0,V1=Q(997,10000),Q(1001,10000)
W0,W1=Q(947,10000),Q(951,10000)
MU=Q(25,128)
EPS=Q(1,10_000_000_000)
SH=20*EPS
THETA=Q(7,32)
A_TARGET=Q(175105467531,100_000_000_000) # 1.75105467531


def vartheta(t:Q)->Q:
    return min((1+t)/2,(Q(32)-34*t)/39,Q(57,64)-Q(3,2)*t)

def psi(x:Q,y:Q)->Q:
    return x if x>=y else Q(0)

def source_w(t1:Q,t2:Q,t3:Q)->Q:
    return psi(min((Q(66)-34*t3)/107, Q(153,256)-Q(3,8)*t3, Q(1)-2*t2),(Q(1)+t1)/2)

def source_terms(s:Q,v:Q,w:Q):
    return {
        'th(s)':vartheta(s), 'th(v)':vartheta(v), 'th(s+v)':vartheta(s+v),
        'th(s+v+w)':vartheta(s+v+w), 'w(s,v,w)':source_w(s,v,w),
        'w(s,w,v)':source_w(s,w,v),
        'psi(th(s+w),s+2v+w)':psi(vartheta(s+w),s+2*v+w),
        'psi(th(v+w),2s+v+w)':psi(vartheta(v+w),2*s+v+w),
    }

assert S0>Q(1,9) and S0>V1>W1 and V0>W1
assert V1+W1<MU and S0+V0>MU
print('ORDER s0-1/9',S0-Q(1,9),'s0-v1',S0-V1,'v0-w1',V0-W1)
print('BALANCE mu-(v1+w1)',MU-(V1+W1),'s0+v0-mu',S0+V0-MU)

winner='psi(th(v+w),2s+v+w)'
gap=None
for s,v,w in product((S0,S1),(V0,V1),(W0,W1)):
    terms=source_terms(s,v,w)
    assert terms[winner]==vartheta(v+w)==max(terms.values())
    g=terms[winner]-max(x for k,x in terms.items() if k!=winner)
    gap=g if gap is None else min(gap,g)
assert gap==Q(127,8000)
print('SOURCE_FORMULA_WINNER_GAP',gap)
assert gap>SH

# Literal MainProp source coverage after theta_*=theta-20eps.
old_principal=min(vartheta(s+v)-(s+3*v) for s,v in product((S0,S1),(V0,V1)))
old_shrunk=old_principal-SH
new_principal=min(vartheta(v+w)-(2*s+v+w) for s,v,w in product((S0,S1),(V0,V1),(W0,W1)))
new_shrunk=new_principal-SH
assert old_principal==Q(6357,40000)
assert new_principal==Q(887,5000)
assert old_shrunk>0 and new_shrunk>0
print('OLD_ALL_THIRD_PRIMES_MARGIN',old_shrunk)
print('NEW_Q2_PQ_MARGIN',new_shrunk)

# MainProp literal reserve algebra with A=nu-2eps, C=Theta-B-nu+2eps,
# Theta=vartheta(B)-20eps: same reserves as promoted G960.
R2=28*EPS; R3=22*EPS; R4=Q(247,8)*EPS
assert min(R2,R3,R4)>0
print('MAINPROP_RESERVES',R2,R3,R4)

# no-medium, disjointness, packet errors, one-count ordering
new_theta_max=max(vartheta(v+w) for v,w in product((V0,V1),(W0,W1)))
assert Q(2,3)-new_theta_max==Q(259,3750)>0
DISJ=S0+V0-MU
assert DISJ==Q(1271,80000)>0
P_FREEZE=S1+2*V1; Q_FREEZE=S1+V1+2*W1
assert P_FREEZE==Q(3127,10000)<1
assert Q_FREEZE==Q(1007,2500)<1
print('NO_MEDIUM_RESERVE',Q(2,3)-new_theta_max)
print('G960_CORE_DISJOINT_GAP',DISJ)
print('FREEZE_EXPONENTS',P_FREEZE,Q_FREEZE)

# third lower-sieve parameters and level gain
nu0=[];nu1=[]; gains=[]
for s,v,w in product((S0,S1),(V0,V1),(W0,W1)):
    T2=vartheta(s+v)-SH; T3=vartheta(v+w)-SH
    nu0.append((T2-s-v-w)/w); nu1.append((T3-s-v-w)/w); gains.append(T3-T2)
U0MIN,U0MAX=min(nu0),max(nu0); U1MIN,U1MAX=min(nu1),max(nu1)
GAIN=min(gains)
assert GAIN==Q(187,8000)>0
assert Q(2)<U0MIN<U0MAX<U1MIN<U1MAX<Q(4)
print('LEVEL_GAIN',GAIN)
print('U_RANGES',U0MIN,U0MAX,U1MIN,U1MAX)

# h(u)=log(u-1)/u is increasing on [2,4]. Analytic proof is in RESULT.
def qiv(q):
    q=Q(q); return iv.mpf(q.numerator)/q.denominator
def h(u): return iv.log(u-1)/u
DH=h(qiv(U1MIN))-h(qiv(U0MAX))
WOUT=iv.log((1+qiv(S0)-40*qiv(EPS))/(1-qiv(S0)+40*qiv(EPS)))
IS=iv.log(qiv(S1)/qiv(S0)); IV=iv.log(qiv(V1)/qiv(V0)); IW=1/qiv(W0)-1/qiv(W1)
E3=4*WOUT*DH*IS*IV*IW
S3=Q(3097359195477,10**20)
assert float(E3.a)>float(qiv(S3).b)
print('E3_INTERVAL',E3)
print('S3_SAFE',S3,float(S3))

# Frozen promoted two-prime safe lower subtraction: chosen strictly below G960 lower endpoint.
S2=Q(25618356351569,2_500_000_000_000_000_000)
G960_E2_LO=mp.mpf('1.0247342540627665e-5')
assert mp.mpf(S2.numerator)/S2.denominator < G960_E2_LO
ST=S2+S3
assert ST==Q(1027831613258237,10**20)
print('S2_SAFE',S2,float(S2),'TOTAL_SAFE',ST,float(ST))

# Import the frozen independent Route417 interval engine, not G962 root output.
path=r'outputs\G959\interval_certificate.py'
spec=importlib.util.spec_from_file_location('g959iv',path)
g959=importlib.util.module_from_spec(spec); spec.loader.exec_module(g959)
K,excess,E=g959.old_route417(A_TARGET,panels=384)
f=excess-qiv(ST)
print('TARGET',A_TARGET,float(A_TARGET))
print('ROUTE417_EXCESS',excess)
print('FINAL_EXCESS_AFTER_S2_S3',f)
assert float(f.b)<0
margin=-f
print('FINAL_POSITIVE_MARGIN',margin)
assert float(margin.a)>4.24e-11

# Support/end-point margins at target.
U=Q(1)/A_TARGET
b=2*U-1
assert U<Q(29,50)
assert b>Q(147,1280)
assert A_TARGET<Q(160,89)
print('SUPPORT_MARGINS',Q(29,50)-U,b-Q(147,1280),Q(160,89)-A_TARGET)

print('G1024_DIAGNOSTICS_PASS')
print('finite/interval computations certify constants only; infinite theorem uses analytic source and cleanup arguments')


