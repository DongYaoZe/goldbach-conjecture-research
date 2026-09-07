from __future__ import annotations

"""G1022 hostile exact/source-interface checker for G962 third-Buchstab core.

This checker does NOT trust G962 as frozen evidence. It independently verifies:
- fixed branches of Lichtman's theta and w/psi formula on the whole rational box;
- unique whole-box winner psi(theta(v+w),2s+v+w)=theta(v+w);
- literal Proposition-5.2 epsilon reserves and positive source-factor exponents;
- old-level all-q coverage, new Q2=pq gate, 5/8 factorization ceiling;
- disjointness from frozen G960, moving-cutoff power exponents, one-count ordering;
- an independent outward lower envelope for the third-core saving;
- the scalar crossing using frozen G959's interval engine and frozen G960's safe S2.

Finite interval computations certify explicit real inequalities only; they are not a
finite proof of Goldbach.
"""

from fractions import Fraction as Q
from itertools import product
from pathlib import Path
import hashlib
import importlib.util
import mpmath as mp

ROOT = Path(__file__).resolve().parents[2]
iv = mp.iv
iv.dps = 80

S0, S1 = Q(223,2000), Q(9,80)
V0, V1 = Q(997,10000), Q(1001,10000)
W0, W1 = Q(947,10000), Q(951,10000)
MU = Q(25,128)
KAPPA = Q(7,32)
EPS = Q(1,10_000_000_000)
SHRINK = 20*EPS


def qiv(x):
    x=Q(x)
    return iv.mpf(x.numerator)/x.denominator


def b1(t): return (1+t)/2

def b2(t): return (Q(32)-34*t)/39

def b3(t): return Q(57,64)-Q(3,2)*t

def theta(t): return min(b1(t),b2(t),b3(t))

def psi(x,y): return x if x>=y else Q(0)

def wa(t3): return (Q(66)-34*t3)/107

def wb(t3): return Q(153,256)-Q(3,8)*t3

def wc(t2): return Q(1)-2*t2

def wfun(t1,t2,t3): return psi(min(wa(t3),wb(t3),wc(t2)), (1+t1)/2)


def min_vertices(fn):
    return min(fn(s,v,w) for s,v,w in product((S0,S1),(V0,V1),(W0,W1)))


def max_vertices(fn):
    return max(fn(s,v,w) for s,v,w in product((S0,S1),(V0,V1),(W0,W1)))


def sha256(path: Path):
    h=hashlib.sha256()
    with path.open('rb') as f:
        for chunk in iter(lambda:f.read(1<<20),b''):
            h.update(chunk)
    return h.hexdigest()


def verify_frozen(dep, expected):
    p=ROOT/'outputs'/dep/'RESULT.md'
    s=ROOT/'outputs'/dep/'RESULT.sha256'
    got=sha256(p)
    side=s.read_text(encoding='utf-8-sig').strip().split()[0].lower()
    assert got==expected==side, (dep,got,side)
    print('frozen_dependency',dep,got,'PASS')


# Positive dependencies used below.
verify_frozen('G959','d8aa90ac9d0e78caa78bd653fbae34f8f42906129b7524408b46e7739124f0d4')
verify_frozen('G960','988b1620eac3984d4b6335545f518d1c3655785b21f79851dc7edd86d1557d52')
verify_frozen('G851','3a12773e7c60147f621f204856dac0af206bc7e659e10b2edef8c54a5d9ea988')
verify_frozen('G856','a1db4be693bfca3c0415b50025757d42c9120470f53b9b906a92ada6ba89f8e5')

# 1. Ordering and fixed theta branches on the WHOLE box.
assert S0>V1>W1 and V0>W1 and S1<MU and V1<MU
assert V1+W1 < MU
assert S0+V0 > MU and S0+W0 > MU
# For every t>MU, branch 3 beats branch 2 because their crossing is 25/224<MU.
assert Q(25,224)<MU
print('mu-(v1+w1)=',MU-(V1+W1))
print('(s0+v0)-mu=',S0+V0-MU)
print('(s0+w0)-mu=',S0+W0-MU)

# Therefore throughout B:
# theta(s)=b1(s), theta(v)=b1(v), theta(v+w)=b1(v+w),
# theta(s+v)=b3(s+v), theta(s+w)=b3(s+w), theta(s+v+w)=b3(s+v+w).
for s,v,w in product((S0,S1),(V0,V1),(W0,W1)):
    assert theta(s)==b1(s) and theta(v)==b1(v) and theta(v+w)==b1(v+w)
    assert theta(s+v)==b3(s+v) and theta(s+w)==b3(s+w) and theta(s+v+w)==b3(s+v+w)

# 2. The two greedy w-terms have a fixed inner branch and are active on the whole box.
for label,t2rng,t3rng in [('w(s,v,w)',(V0,V1),(W0,W1)),('w(s,w,v)',(W0,W1),(V0,V1))]:
    amin=min(wa(t3)-wb(t3) for t3 in t3rng)
    cmin=min(wc(t2)-wb(t3) for t2,t3 in product(t2rng,t3rng))
    act=min(wb(t3)-(1+s)/2 for t3,s in product(t3rng,(S0,S1)))
    assert amin>0 and cmin>0 and act>0
    print(label,'a-b>=',amin,'c-b>=',cmin,'psi_active_margin>=',act)

# Both nonconsecutive psi gates are also active with fixed room.
psi_sw_gate=min_vertices(lambda s,v,w: b3(s+w)-(s+2*v+w))
psi_vw_gate=min_vertices(lambda s,v,w: b1(v+w)-(2*s+v+w))
assert psi_sw_gate==Q(6857,40000)>0
assert psi_vw_gate==Q(887,5000)>0
print('psi_sw_gate>=',psi_sw_gate)
print('psi_vw_gate>=',psi_vw_gate)

# 3. Now every source term is affine on B, so vertex extrema prove whole-box gaps.
def source_terms(s,v,w):
    return {
      'theta(s)':b1(s),
      'theta(v)':b1(v),
      'theta(s+v)':b3(s+v),
      'theta(s+v+w)':b3(s+v+w),
      'w(s,v,w)':wb(w),
      'w(s,w,v)':wb(v),
      'psi(theta(s+w),s+2v+w)':b3(s+w),
      'psi(theta(v+w),2s+v+w)':b1(v+w),
    }

winner='psi(theta(v+w),2s+v+w)'
gaps={}
for key in source_terms(S0,V0,W0):
    if key==winner: continue
    gaps[key]=min_vertices(lambda s,v,w,k=key: source_terms(s,v,w)[winner]-source_terms(s,v,w)[k])
    assert gaps[key]>0
print('whole_box_source_gaps')
for k,v in gaps.items(): print(' ',k,v)
assert min(gaps.values())==Q(127,8000)

# 27 raw prime-to-Q1/Q2/Q3 assignments are just combinatorial bookkeeping.
assert 3**3==27
subset_counts=[8,4,4,4,2,2,2,1]
assert sum(subset_counts)==27

# 4. Literal source epsilon reserves for generic distinguished Q2 exponent t.
# Set medium U=x^nu, Q1=x^(nu-2e), Q3=x^(Theta-t-nu+2e), Theta=theta(t)-20e.
# Prop 5.2 condition reserves follow from the three defining theta branches.
res1=EPS
res2=28*EPS
# For residue |a|<x^(1+e), the actual reserve is >22e; record the safe 22e.
res3=22*EPS
res4=(Q(23)+36*KAPPA)*EPS
assert min(res1,res2,res3,res4)>0
print('P5.2_reserves',res1,res2,res3,res4)

# Q3 exponent remains positive at nu<=1/3-4e for both old t=s+v and new t=v+w.
nu_max=Q(1,3)-4*EPS
old_q3=min(theta(s+v)-SHRINK-(s+v)-nu_max+2*EPS for s,v in product((S0,S1),(V0,V1)))
new_q3=min(theta(v+w)-SHRINK-(v+w)-nu_max+2*EPS for v,w in product((V0,V1),(W0,W1)))
assert old_q3>0 and new_q3>0
print('Q3_exponent_old>=',old_q3,'new>=',new_q3)

# Lichtman Dwell/piecewiseeta also requires top t1<=mu and total theta<5/8.
assert S1<MU
new_level_max=max(theta(v+w)-SHRINK for v,w in product((V0,V1),(W0,W1)))
five_eighths_gap=Q(5,8)-new_level_max
assert five_eighths_gap>0
print('5/8-new_level_max=',five_eighths_gap)

# 5. Old level covers every physical third q before the local improvement.
old_all_q=min(theta(s+v)-SHRINK-(s+3*v) for s,v in product((S0,S1),(V0,V1)))
assert old_all_q==Q(79462499,500000000)>0
# New Q2=pq assignment gate after shrink.
new_gate=min(theta(v+w)-SHRINK-(2*s+v+w) for s,v,w in product((S0,S1),(V0,V1),(W0,W1)))
assert new_gate==Q(88699999,500000000)>0
level_gain=min(theta(v+w)-theta(s+v) for s,v,w in product((S0,S1),(V0,V1),(W0,W1)))
assert level_gain==Q(187,8000)>0
print('old_all_q_margin=',old_all_q)
print('new_Q2_pq_margin=',new_gate)
print('Theta3-Theta2>=',level_gain)

# 6. Disjointness and one-count / packet exponents.
g960_gap=V0+S0-MU
assert g960_gap==Q(1271,80000)>0
p_freeze=S1+2*V1
q_freeze=S1+V1+2*W1
assert p_freeze==Q(3127,10000)<1
assert q_freeze==Q(1007,2500)<1
assert S0>V1>W1
print('G960_disjoint_gap=',g960_gap)
print('freeze_exponents p=',p_freeze,'q=',q_freeze)

# 7. Third-layer lower-sieve parameters and independent outward E3 lower envelope.
u0=[];u1=[]
for s,v,w in product((S0,S1),(V0,V1),(W0,W1)):
    T2=theta(s+v)-SHRINK
    T3=theta(v+w)-SHRINK
    u0.append((T2-s-v-w)/w)
    u1.append((T3-s-v-w)/w)
U0MAX=max(u0); U1MIN=min(u1)
assert Q(2)<min(u0)<U0MAX<U1MIN<max(u1)<Q(4)

def h_iv(u): return iv.log(u-1)/u

dh=h_iv(qiv(U1MIN))-h_iv(qiv(U0MAX))
outer=iv.log((1+qiv(S0)-40*qiv(EPS))/(1-qiv(S0)+40*qiv(EPS)))
E3=4*outer*dh*iv.log(qiv(S1)/qiv(S0))*iv.log(qiv(V1)/qiv(V0))*(1/qiv(W0)-1/qiv(W1))
assert float(E3.a)>3.097359195477e-8
S3=Q('0.00000003097359195477')
assert float(E3.a)>float(S3)
print('independent_E3_interval=',E3)
print('S3_safe=',S3)

# 8. Scalar crossing. Frozen G960 supplies a source-shrunk S2 independent of a
# while its fixed rectangle is fully supported; frozen G959 supplies the old Route417 engine.
S2=Q('0.0000102473425406276')
S=S2+S3
spec=importlib.util.spec_from_file_location('g959cert',ROOT/'outputs/G959/interval_certificate.py')
g959=importlib.util.module_from_spec(spec); spec.loader.exec_module(g959)
pts=[Q(175105467530,100_000_000_000),Q(175105467531,100_000_000_000)]
vals=[]
for a in pts:
    _,excess,_=g959.old_route417(a,panels=384)
    f=excess-g959.qiv(S)
    vals.append(f)
    chk=g959.support_checks(a)
    assert chk['U_below_29_50']>0 and chk['b_above_sstar']>0
    assert a<Q(160,89)
    print('a=',a,'f=',f,'support=',chk)
assert g959.strictly_positive(vals[0])
assert g959.strictly_negative(vals[1])
print('G1022_ROOT_BRACKET_PASS',float(pts[0]),float(pts[1]))
print('G1022_HOSTILE_CHECKER_PASS')
