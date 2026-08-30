#!/usr/bin/env python3
"""Finite exact/numerical diagnostics for G492 small-lift M2 audit.

Checks:
1. induced Gauss factorization and cancellation of the outer lift Mobius sign;
2. exact reduced-pair diagonal behind all-small-lift character orthogonality;
3. finite-divisor expansion of (h,s)=1, including the transformed d,t form;
4. prime-conductor Gauss/root-number reassembly identity;
5. the non-decaying L2 mass contributed by fixed small lifts.
"""
from __future__ import annotations
from math import gcd, isqrt, pi
import cmath


def factor(n):
    f=[]; p=2
    while p*p<=n:
        if n%p==0:
            e=0
            while n%p==0:
                n//=p; e+=1
            f.append((p,e))
        p += 1 if p==2 else 2
    if n>1: f.append((n,1))
    return f


def mu(n):
    s=0
    for p,e in factor(n):
        if e>1: return 0
        s+=1
    return -1 if s&1 else 1


def phi(n):
    out=n
    for p,_ in factor(n): out=out//p*(p-1)
    return out


def squarefree(n): return all(e==1 for _,e in factor(n))


def divisors(n):
    ds=[1]
    for p,e in factor(n):
        ds=[d*p**j for d in ds for j in range(e+1)]
    return sorted(ds)


def primitive_root_prime(p):
    fs=[q for q,_ in factor(p-1)]
    for g in range(2,p):
        if all(pow(g,(p-1)//q,p)!=1 for q in fs): return g
    raise RuntimeError('no primitive root')


def log_table_prime(p,g):
    tab={1:0}; x=1
    for j in range(1,p-1):
        x=x*g%p; tab[x]=j
    return tab


def char_prime(p,k,n,g=None,logs=None):
    n%=p
    if n==0: return 0j
    if g is None: g=primitive_root_prime(p)
    if logs is None: logs=log_table_prime(p,g)
    return cmath.exp(2j*pi*k*logs[n]/(p-1))


def gauss_prime(p,k,A=1):
    g=primitive_root_prime(p); logs=log_table_prime(p,g)
    return sum(char_prime(p,k,x,g,logs)*cmath.exp(2j*pi*A*x/p) for x in range(p))


def induced_char_prime_conductor(r,k,q,n):
    if gcd(n,q)>1: return 0j
    g=primitive_root_prime(r); logs=log_table_prime(r,g)
    return char_prime(r,k,n,g,logs)


def gauss_induced(r,k,s,A):
    q=r*s
    return sum(induced_char_prime_conductor(r,k,q,x)*cmath.exp(2j*pi*A*x/q) for x in range(q))


def check_induced_gauss():
    cases=0; err=0.0
    for r in [5,7,11,13]:
        for s in [3,5,7]:
            if s==r or gcd(r,s)>1: continue
            q=r*s
            if not squarefree(q): continue
            for A in range(1,min(q,15)):
                if gcd(A,q)>1: continue
                for k in range(1,r-1): # nonprincipal primitive chars mod prime r
                    lhs=gauss_induced(r,k,s,A)
                    g=primitive_root_prime(r); logs=log_table_prime(r,g)
                    chs=char_prime(r,k,s,g,logs)
                    chA=char_prime(r,k,A,g,logs)
                    rhs=mu(s)*chs*chA.conjugate()*gauss_prime(r,k,1)
                    err=max(err,abs(lhs-rhs)); cases+=1
                    lhs2=mu(q)*lhs
                    rhs2=mu(r)*chs*chA.conjugate()*gauss_prime(r,k,1)
                    err=max(err,abs(lhs2-rhs2))
    assert err<1e-8, err
    return cases,err


def check_reduced_pair_diagonal():
    r=1009
    S=[3,5,7,11,13]
    H=range(17,38)
    pairs=[(s,h) for s in S for h in H if gcd(s,h)==1]
    assert max(s*h for s,h in pairs)*2 < r
    off=[]
    for i,(s1,h1) in enumerate(pairs):
        for s2,h2 in pairs[i+1:]:
            if (s1*h2-s2*h1)%r==0:
                off.append(((s1,h1),(s2,h2)))
    assert not off, off[:3]
    # Exact integer reason: congruence => equality because absolute difference < r;
    # each fraction s/h is reduced, hence the pairs coincide.
    return len(pairs)


def check_divisor_expansion():
    p=1009; g=primitive_root_prime(p); logs=log_table_prime(p,g); k=137
    checked=0; err=0.0
    for s in [3,5,7,15,21,35,105]:
        if not squarefree(s): continue
        for h in range(1,120):
            chs=char_prime(p,k,s,g,logs)
            lhs=chs*(1 if gcd(h,s)==1 else 0)
            rhs=chs*sum(mu(d) for d in divisors(gcd(h,s)))
            err=max(err,abs(lhs-rhs))
            # transformed form after h=d*h': chi(s)*conj(chi(d))/phi(s)
            # = chi(s/d)/(phi(d)phi(s/d)) for squarefree s and d|s.
            for d in divisors(s):
                t=s//d
                left=chs*char_prime(p,k,d,g,logs).conjugate()/phi(s)
                right=char_prime(p,k,t,g,logs)/(phi(d)*phi(t))
                err=max(err,abs(left-right))
            checked+=1
    assert err<1e-9, err
    return checked,err


def check_prime_gauss_reassembly():
    # For prime r, primitive chars are exactly k=1,...,r-2.
    cases=0; err=0.0
    for r in [101,103,107]:
        g=primitive_root_prime(r); logs=log_table_prime(r,g)
        taus={k:gauss_prime(r,k,1) for k in range(1,r-1)}
        for a in [3,5,7,11]:
            if a%r==0: continue
            for b in [2,13,19,23]:
                if b%r==0: continue
                lhs=0j
                for k in range(1,r-1):
                    lhs += taus[k]*char_prime(r,k,a,g,logs)*char_prime(r,k,b,g,logs).conjugate()
                inva=pow(a,-1,r)
                rhs=(r-1)*cmath.exp(2j*pi*(b*inva%r)/r)+1
                err=max(err,abs(lhs-rhs)); cases+=1
    assert err<1e-7, err
    return cases,err


def l2_masses():
    out=[]
    for X in [10,30,100,300,1000,3000]:
        mass=sum(1/(phi(s)**2) for s in range(3,X+1,2) if squarefree(s))
        out.append((X,mass))
    # s=3 alone contributes 1/4 whenever admissible (e.g. fixed target N=2^k).
    assert abs(1/(phi(3)**2)-0.25)<1e-15
    return out


def main():
    c,e=check_induced_gauss(); print('induced Gauss cases',c,'maxerr',f'{e:.3e}')
    print('reduced-pair diagonal pairs',check_reduced_pair_diagonal())
    c,e=check_divisor_expansion(); print('divisor-expansion cases',c,'maxerr',f'{e:.3e}')
    c,e=check_prime_gauss_reassembly(); print('prime Gauss reassembly cases',c,'maxerr',f'{e:.3e}')
    print('odd squarefree lift L2 masses',l2_masses())
    print('ALL G492 CHECKS PASSED')

if __name__=='__main__': main()
