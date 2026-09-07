"""Finite diagnostics for Route448/U85. No numerical experiment proves Goldbach."""
import cmath
import itertools
import json
import math
import random
from fractions import Fraction
from pathlib import Path

TAU=2*math.pi
def e(a,m):
    return 1+0j if m==1 else cmath.exp(1j*TAU*(a % m)/m)
def factors(n):
    out=[]
    p=2
    while p*p<=n:
        if n%p==0:
            out.append(p)
            while n%p==0: n//=p
        p+=1
    if n>1: out.append(n)
    return out
def divisors_squarefree(n):
    out=[1]
    for p in factors(n): out += [d*p for d in out]
    return sorted(out)
def phi(n):
    return math.prod(p-1 for p in factors(n))
def root(p):
    if p==2: return 1
    for g in range(2,p):
        if len({pow(g,k,p) for k in range(p-1)})==p-1: return g
    raise AssertionError(p)
def block(c,A,f,n):
    value=1+0j
    for p in factors(c):
        Ap=A*pow(c//p,-1,p) % p
        if f%p==0:
            value *= e(Ap*pow(n,-1,p),p)+1/(p-1)
        else:
            value *= -1/(p-1)
    return value
def characters(c,units):
    ps=factors(c)
    logs={p:{pow(root(p),k,p):k for k in range(p-1)} for p in ps}
    out=[]
    for ks in itertools.product(*(range(p-1) for p in ps)):
        f=math.prod(p for p,k in zip(ps,ks) if k!=0)
        values=[]
        for n in units:
            phase=sum((Fraction(k*logs[p][n%p],p-1) for p,k in zip(ps,ks)),Fraction())
            values.append(cmath.exp(1j*TAU*float(phase % 1)))
        out.append((f,values))
    return out

counts={"character_block_values":0,"block_energy_checks":0,"full_reconstructions":0,
        "crt_conductor_cases":0,"congruence_cases":0,"projected_frequency_checks":0}
errors={"block_max_abs":0.0,"energy_max_abs":0.0,"sum_max_abs":0.0,"frequency_max_abs":0.0}
for c in [1,2,3,5,6,7,10,14,15,21,30,35,42,55,66,70,105,165,210,231]:
    units=[n for n in range(c) if math.gcd(n,c)==1]
    chars=characters(c,units)
    ds=divisors_squarefree(c)
    As=sorted(set([1,-1]+units[1:3]))
    for A in As:
        if math.gcd(A,c)!=1: continue
        E=[e(A*pow(n,-1,c),c) for n in units]
        direct={f:[0j]*len(units) for f in ds}
        for f,values in chars:
            alpha=sum(z*v.conjugate() for z,v in zip(E,values))/len(units)
            for j,v in enumerate(values): direct[f][j]+=alpha*v
        for f in ds:
            vals=[block(c,A,f,n) for n in units]
            expected_energy=Fraction(f*math.prod(p-2 for p in factors(f)),phi(c)**2)
            energy=sum(abs(z)**2 for z in vals)/len(units)
            errors["energy_max_abs"]=max(errors["energy_max_abs"],abs(energy-float(expected_energy)))
            assert abs(energy-float(expected_energy))<2e-11
            counts["block_energy_checks"]+=1
            for j,z in enumerate(vals):
                err=abs(z-direct[f][j])
                errors["block_max_abs"]=max(errors["block_max_abs"],err)
                assert err<2e-11, (c,A,f,units[j],err)
                assert abs(z)<=float(Fraction(f,phi(c)))+2e-11
                counts["character_block_values"]+=1
        for j,n in enumerate(units):
            err=abs(sum(block(c,A,f,n) for f in ds)-E[j])
            errors["sum_max_abs"]=max(errors["sum_max_abs"],err)
            assert err<2e-11
            counts["full_reconstructions"]+=1

rng=random.Random(44885)
small=[2,3,5,7,11,13]
giants=[1009,1013,1019,1021,1031,1033]
for _ in range(5000):
    r1=math.prod(rng.sample(small,rng.randint(1,3)))
    r2=math.prod(rng.sample(small,rng.randint(1,3)))
    p1,p2=rng.sample(giants,2)
    assert min(p1,p2)>max(r1,r2)
    h1,h2=rng.choice([-1,1])*rng.randint(1,25),rng.choice([-1,1])*rng.randint(1,25)
    N=2*rng.randint(2,200)
    q1,q2=r1*p1,r2*p2
    L0=math.lcm(r1,r2); ell=L0*p1*p2
    n=rng.randint(2,5000)
    while math.gcd(n,ell)!=1: n+=1
    E0=h1*(r2//math.gcd(r1,r2))*p2-h2*(r1//math.gcd(r1,r2))*p1
    A=N*E0; z=math.gcd(A,L0)
    c=L0//z; C=c*p1*p2; Aeff=A//z
    L1=L0//math.gcd(N,L0)
    assert c==L1//math.gcd(E0,L1)
    assert math.gcd(Aeff,C)==1
    lhs=Fraction(N*h1*pow(n,-1,q1),q1)-Fraction(N*h2*pow(n,-1,q2),q2)
    rhs=Fraction(Aeff*pow(n,-1,C),C)
    assert (lhs-rhs).denominator==1
    Pi=p1*p2
    Ac=0 if c==1 else Aeff*pow(Pi,-1,c)%c
    Api=Aeff*pow(c,-1,Pi)%Pi
    local=Fraction(Api*pow(n,-1,Pi),Pi)
    if c>1: local+=Fraction(Ac*pow(n,-1,c),c)
    assert (rhs-local).denominator==1
    counts["crt_conductor_cases"]+=1

# Test congruence reduction independently, including the insoluble local cases.
gps=[p for p in range(101,200) if factors(p)==[p]]
for _ in range(350):
    r1,r2=rng.choice([6,10,14,15,21,30]),rng.choice([6,10,14,15,21,30])
    g=math.gcd(r1,r2); a,b=r1//g,r2//g
    d=rng.choice(divisors_squarefree(math.lcm(r1,r2)))
    h1,h2=rng.randint(-8,8),rng.randint(-8,8)
    if h1==0 or h2==0: continue
    u,v=b*h1,a*h2
    d0=math.gcd(d,math.gcd(u,v))
    bad=any((u%p==0)!=(v%p==0) for p in factors(d))
    d1=d//d0
    for p1,p2 in itertools.product(gps,gps):
        original=(u*p2-v*p1)%d==0
        reduced=(not bad) and (d1==1 or (p2-v*pow(u,-1,d1)*p1)%d1==0)
        assert original==reduced
        counts["congruence_cases"]+=1

# The exact conductor block has no additive frequencies divisible by active primes.
# Small complete tensor: residual c=3, giants 5,7; f=3.
C=3*5*7
W=[]
for n in range(C):
    if math.gcd(n,C)>1: W.append(0j); continue
    value=1+0j
    for p in [3,5,7]:
        Ap=pow(C//p,-1,p)
        value*=e(Ap*pow(n,-1,p),p)+1/(p-1)
    W.append(value)
for t in range(C):
    if math.gcd(t,C)>1:
        ft=sum(z*e(-t*n,C) for n,z in enumerate(W))
        errors["frequency_max_abs"]=max(errors["frequency_max_abs"],abs(ft))
        assert abs(ft)<2e-10
        counts["projected_frequency_checks"]+=1

# Exact restoration ledger; theta=1/10 improves cutoff 6/5 to 9/5.
for beta in [Fraction(9,16),Fraction(7,12)]:
    h=beta-Fraction(1,2); G=Fraction(3,2)-2*beta
    assert beta+G==1-h
    assert Fraction(1,2)+beta/2<1
    assert 2*beta-Fraction(1,4)<1
    eta=Fraction(9,5)
    restored=beta+G+eta*h/2
    assert restored==1-h/10
    assert beta+2*G+(eta+2)*h == 1+beta-h/5
# Strict beta<7/12 is required for G/H^4 to tend to infinity.
assert Fraction(7,2)-6*Fraction(9,16)>0
assert Fraction(7,2)-6*Fraction(7,12)==0

# U84: V in (84.1) already contains the residual phase.
N,r1,r2,p1,p2,h1,h2,n=2,3,5,17,19,1,1,23
c=r1*r2; Pi=p1*p2; C=c*Pi
A=N*(r2*p2*h1-r1*p1*h2)
Ac=A*pow(Pi,-1,c)%c
extra_phase=(Fraction(Ac*pow(n,-1,c),c)%1)
assert extra_phase==Fraction(7,15)
out={"status":"FINITE_DIAGNOSTICS_PASSED_NOT_AN_ASYMPTOTIC_PROOF",
     "counts":counts,"max_floating_errors":errors,
     "u84_extra_residual_phase":str(extra_phase),
     "cutoff_old":"H^(6/5)","cutoff_new":"H^(9/5)",
     "restored_bound_both":"N H^(-1/10+o(1))",
     "scope":"Full arguments and input assumptions are in RESULT.md; Fourier diagnostics use ordinary complex arithmetic."}
Path(__file__).with_name("check.json").write_text(json.dumps(out,indent=2,ensure_ascii=False)+"\n",encoding="utf-8")
print(json.dumps(out,ensure_ascii=True))
