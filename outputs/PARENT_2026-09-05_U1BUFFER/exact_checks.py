"""Finite checks of exact identities behind the U1 buffered Vaughan lemmas.
No finite check is asserted to prove an asymptotic covariance theorem.
"""
from fractions import Fraction as Q
from collections import Counter
from math import gcd,isqrt
from pathlib import Path
import json

LIMIT=2400
spf=list(range(LIMIT+1))
for p in range(2,isqrt(LIMIT)+1):
    if spf[p]==p:
        for m in range(p*p,LIMIT+1,p):
            if spf[m]==m:spf[m]=p

def factors(n):
    out=Counter()
    while n>1:
        p=spf[n];out[p]+=1;n//=p
    return out
fac=[factors(n) for n in range(LIMIT+1)]
mu=[0]*(LIMIT+1)
mu[1]=1
for n in range(2,LIMIT+1):
    mu[n]=0 if any(e>1 for e in fac[n].values()) else (-1)**len(fac[n])
divs=[[] for _ in range(LIMIT+1)]
for d in range(1,LIMIT+1):
    for n in range(d,LIMIT+1,d):divs[n].append(d)
lam=[next(iter(fac[n])) if len(fac[n])==1 else 0 for n in range(LIMIT+1)]

checked=0
for z,r in [(z,r) for z in [2,3,5,7,11,17,31] for r in [z,2*z+1,3*z+2]]:
    for n in range(1,LIMIT+1):
        rhs=Counter()
        for d in divs[n]:
            if d<=z and mu[d]:
                for p,e in fac[n//d].items():rhs[p]+=mu[d]*e
                for k in divs[n//d]:
                    if k<=r and lam[k]:rhs[lam[k]]-=mu[d]
        if n<=r and lam[n]:rhs[lam[n]]+=1
        for k in divs[n]:
            if k>r and lam[k]:
                rhs[lam[k]]+=sum(mu[d] for d in divs[n//k] if d>z)
        rhs={p:c for p,c in rhs.items() if c}
        lhs={lam[n]:1} if lam[n] else {}
        assert rhs==lhs,(z,r,n,lhs,rhs)
        if n>z:
            assert sum(mu[d] for d in divs[n] if d>z)==-sum(mu[d] for d in divs[n] if d<=z)
        checked+=1

# Exact support split for the truncated divisor coefficient.
support_cases=0
for z in [2,3,5,7,11,17,31]:
    for m in range(z+1,LIMIT+1):
        bz=-sum(mu[d] for d in divs[m] if d<=z)
        radical=1
        for p in fac[m]:
            if p<=z:radical*=p
        if radical==1:assert bz==-1
        if 1<radical<=z:assert bz==0
        support_cases+=1

asymmetric=[]
for eta in [Q(1,36),Q(1,72),Q(1,1000)]:
    alpha=Q(1,12)+eta
    rho=Q(1,6)-2*eta
    assert rho>=alpha
    assert Q(3,4)+alpha+rho==1-eta
    assert alpha-Q(1,12)==eta
    assert rho/4>=eta
    assert rho+5*alpha-Q(7,12)==3*eta
    asymmetric.append({"eta":str(eta),"Z_exponent":str(alpha),"R_exponent":str(rho),"error_exponent":str(1-eta)})

# Unit-projector convolution identity, exact for all tested n and q.
projector_cases=0
for modulus in [2,6,30,77,210,1009]:
    for n in range(1,LIMIT+1):
        rhs=sum(mu[n//d] for d in divs[n] if all(modulus%p==0 for p in fac[d]))
        assert rhs==mu[n]*(gcd(n,modulus)==1)
        projector_cases+=1

def isprime(n):
    return n>=2 and all(n%p for p in range(2,isqrt(n)+1))
def nextprime(n):
    while not isprime(n):n+=1
    return n

configurations=0
edges=0
for hcap in [1,2,3,5,8]:
    for u0 in [hcap+1,2*hcap+1,4*hcap+1,8*hcap+1]:
        pp=[u for u in range(u0,2*u0) if lam[u]]
        proper=[u for u in pp if sum(fac[u].values())>1]
        for scale,target in [(1,2),(3,6)]:
            prime=nextprime(4*hcap*u0+5)
            q=scale*prime
            assert 4*hcap*u0<q//gcd(q,target)
            seen={}
            power_edges=0
            for h in range(-hcap,hcap+1):
                if h==0:continue
                for u in pp:
                    if gcd(u,q)>1:continue
                    z=(target*h*pow(u,-1,q))%q
                    assert z not in seen,(hcap,u0,q,seen.get(z),(h,u))
                    seen[z]=(h,u)
                    b=Q(h,u).denominator
                    assert b>=Q(u,abs(h))>=Q(u0,hcap)
                    edges+=1
                    power_edges+=u in proper
            assert sum(1 for h,u in seen.values() if u in proper)==power_edges
            configurations+=1

# Buffer alone does not give injectivity for arbitrary composite support.
assert Q(2,10)==Q(3,15)
assert max(2,3)<min(10,15)
assert len(fac[10])>1 and len(fac[15])>1

beta_top=Q(7,12); zexp=Q(1,9)
ledger={
    "full_type_I":Q(3,4)+2*zexp,
    "minimum_ratio_denominator_margin":zexp-(beta_top-Q(1,2)),
    "maximum_V_over_Q_exponent":beta_top-zexp-Q(1,2),
    "short_proper_power":1-zexp/4,
    "long_proper_power":Q(1,2)+Q(3,4)*beta_top,
    "bad_target_gcd":beta_top+Q(3,8),
}
assert ledger["full_type_I"]==ledger["short_proper_power"]==Q(35,36)
assert ledger["minimum_ratio_denominator_margin"]==Q(1,36)
assert ledger["maximum_V_over_Q_exponent"]==-Q(1,36)
assert ledger["long_proper_power"]==Q(15,16)
assert ledger["bad_target_gcd"]==Q(23,24)
assert max(ledger[k] for k in ["long_proper_power","bad_target_gcd"])<Q(35,36)

# Exact neutral-scale resonance for the unbuffered, generic class.
q=1009; H=13
# Complete Ramanujan orthogonality: H diagonal terms q-1, H^2-H terms -1.
assert Q(H*(q-1)-(H*H-H),H)==q-H

out={"status":"EXACT_IDENTITY_AND_SUPPORT_CHECKS_PASS",
     "formal_log_Vaughan_cases":checked,
     "truncated_divisor_support_cases":support_cases,
     "unit_projector_identity_cases":projector_cases,
     "asymmetric_parameters":asymmetric,
     "ratio_lift_configurations":configurations,
     "injective_ratio_edges":edges,
     "exponents":{k:str(v) for k,v in ledger.items()},
     "generic_composite_collision":["2/10","3/15"],
     "scope":"finite identity checks and exact exponent algebra; asymptotic proofs are in RESULT.md"}
Path(__file__).with_suffix(".json").write_text(json.dumps(out,indent=2),encoding="utf-8")
print(json.dumps(out,indent=2))
