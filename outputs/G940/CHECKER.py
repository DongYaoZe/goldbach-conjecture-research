#!/usr/bin/env python3
from math import gcd, ceil

def jacobi(a,n):
    assert n>0 and n%2==1
    a%=n; out=1
    while a:
        while a%2==0:
            a//=2
            if n%8 in (3,5): out=-out
        a,n=n,a
        if a%4==3 and n%4==3: out=-out
        a%=n
    return out if n==1 else 0

def chi2(k,q2,kind=0):
    if q2==1: return 1
    if gcd(k,q2)>1: return 0
    if q2==4: return 1 if k%4==1 else -1
    if q2==8:
        # primitive real character (2/k)=(-1)^((k^2-1)/8)
        return 1 if k%8 in (1,7) else -1
    raise ValueError(q2)

def check_split(qo,q2,N,H):
    # Product character chi=chi2 * Jacobi(./qo); verify residue-class linearization.
    inv=pow(q2,-1,qo) if q2>1 else 1
    direct=[]
    split=[]
    for k in range(N+1,N+H+1):
        direct.append((k,chi2(k,q2)*jacobi(k,qo)))
    for a in range(q2 if q2>1 else 1):
        if q2>1 and gcd(a,q2)>1: continue
        c2=chi2(a,q2) if q2>1 else 1
        if q2==1:
            ms=range(N+1,N+H+1)
            vals=[(m,c2*jacobi(m,qo)) for m in ms]
        else:
            m0=(N+1-a + q2-1)//q2
            m1=(N+H-a)//q2
            vals=[]
            for m in range(m0,m1+1):
                k=a+q2*m
                # chi_o(k)=chi_o(q2)*chi_o(m+a/q2 mod qo)
                val=c2*jacobi(q2,qo)*jacobi(m + a*inv,qo)
                vals.append((k,val))
        split.extend(vals)
    # Residue classes non-coprime to q2 contribute character value 0 and are omitted.
    direct=[kv for kv in direct if kv[1]!=0]
    split=[kv for kv in split if kv[1]!=0]
    return sorted(direct)==sorted(split)

split_checks=0
for qo in (3,5,7,11,15,21,33,35,55,77,105):
    # all are odd squarefree; Jacobi is a real character, primitive in the samples used for identity.
    for q2 in (1,4,8):
        if gcd(qo,q2)>1: continue
        for N in (0,1,7,19,41):
            for H in (1,3,8,17,31):
                assert check_split(qo,q2,N,H)
                split_checks+=1

# Verify the exponent ledger used in the theorem for several eta.
ledger=0
for eta in (0.01,0.02,0.05,0.1,0.2):
    r=max(3,ceil(1/eta))
    epsB=eta/4
    source_threshold=1/(2*r)+epsB
    physical=1/4+eta
    assert source_threshold < physical
    relative_exp=-(physical)/r + (r+1)/(4*r*r) + epsB/(3*r)
    claimed=-2*eta/(3*r)
    assert relative_exp <= claimed + 1e-15
    assert claimed < 0
    ledger+=1

# Elementary 2-adic square fact used in conductor reduction:
# all units ==1 mod 8 are squares modulo 2^a, checked finitely for a<=12.
square_checks=0
for a in range(4,13):
    mod=2**a
    squares={x*x%mod for x in range(1,mod,2)}
    target={x for x in range(1,mod,2) if x%8==1}
    assert squares==target
    square_checks+=1

print('G940 DIAGNOSTIC CHECK PASS')
print('two_adic_residue_split_checks', split_checks)
print('burgess_exponent_ledger_checks', ledger)
print('two_adic_square_subgroup_checks', square_checks)
print('finite checks are diagnostic only')
