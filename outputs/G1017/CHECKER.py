from fractions import Fraction
from math import gcd, log
import random


def mobius(n):
    x=n; cnt=0; p=2
    while p*p<=x:
        if x%p==0:
            x//=p; cnt+=1
            if x%p==0: return 0
            while x%p==0: x//=p
        p+=1
    if x>1: cnt+=1
    return -1 if cnt%2 else 1


def divisors(n):
    out=[]
    for d in range(1,int(n**0.5)+1):
        if n%d==0:
            out.append(d)
            if d*d!=n: out.append(n//d)
    return out


def phi_over_n(n):
    x=n; val=Fraction(1,1); p=2
    while p*p<=x:
        if x%p==0:
            val*=Fraction(p-1,p)
            while x%p==0:x//=p
        p+=1
    if x>1: val*=Fraction(x-1,x)
    return val


def prime_factors(n):
    fs=[];x=n;p=2
    while p*p<=x:
        if x%p==0:
            fs.append(p)
            while x%p==0:x//=p
        p+=1
    if x>1:fs.append(x)
    return fs

# Euler/divisor identity and high-prime tail inequality.
for C in range(1,1200):
    lhs=phi_over_n(C)
    rhs=sum((Fraction(mobius(d),d) for d in divisors(C)), Fraction())
    assert lhs==rhs
    for Z in [2,3,5,7,11,17,31,53]:
        dz=Fraction(1,1)
        for p in prime_factors(C):
            if p<=Z: dz*=Fraction(p-1,p)
        diff=abs(lhs-dz)
        bound=0.0 if C==1 else log(C)/(Z*log(2))
        assert float(diff) <= bound + 1e-12

# Resonance transform on arbitrary complex stand-ins.
rng=random.Random(1017)
for trial in range(200):
    states=[]
    for _ in range(30):
        C=rng.randint(1,300)
        F=complex(rng.randint(-5,5),rng.randint(-5,5))
        states.append((C,F))
    direct=sum(complex(float(phi_over_n(C)))*F for C,F in states)
    all_d=sorted({d for C,_ in states for d in divisors(C)})
    moments={d:sum(F for C,F in states if C%d==0) for d in all_d}
    recon=sum((mobius(d)/d)*moments[d] for d in all_d)
    assert abs(direct-recon)<1e-10

# Elementary short-shift pair count: ordered j1,j2 in [0,K), 0<|Delta|<=H.
for K in [10,25,100,257]:
    for H in [1,2,max(1,K//10),max(1,K//2)]:
        H=min(H,K-1)
        cnt=sum(1 for j1 in range(K) for j2 in range(K) if 0<abs(j2-j1)<=H)
        assert cnt <= 2*K*H

print('euler_divisor_identity_checks',1199)
print('high_prime_tail_checks',1199*8)
print('resonance_transform_checks',200)
print('short_shift_count_checks',16)
print('G1017_DIAGNOSTICS_PASS')
