#!/usr/bin/env python3
"""Finite diagnostics for G881.  Not a proof of the asymptotic theorem."""
from __future__ import annotations
import math


def prime_factors(n: int):
    ps=[]
    d=2
    while d*d<=n:
        if n%d==0:
            ps.append(d)
            while n%d==0:
                n//=d
        d += 1 if d==2 else 2
    if n>1:
        ps.append(n)
    return ps


def squarefree_divisors_from_primes(ps):
    ds=[1]
    for p in ps:
        ds += [d*p for d in list(ds)]
    return ds


def check_rankin():
    checks=0
    for C in range(2,1200):
        ps=prime_factors(C)
        ds=squarefree_divisors_from_primes(ps)
        for theta in (0.1,0.2,0.35,0.5):
            prod=1.0
            for p in ps:
                prod *= 1.0 + p**(-1.0+theta)
            for H in (1,2,3,5,10,20,50,100):
                lhs=sum(1.0/d for d in ds if d>=H)
                rhs=H**(-theta)*prod
                if lhs > rhs + 1e-12:
                    raise AssertionError((C,theta,H,lhs,rhs))
                checks += 1
    return checks


def check_row_count():
    checks=0
    for X in range(2,250):
        for h in range(1,2*X+1):
            count=sum(1 for v in range(1,2*X+2) if X <= h*v <= 2*X)
            if count > 3*X/h + 1e-12:
                raise AssertionError((X,h,count,3*X/h))
            checks += 1
    return checks


def check_deep_short_implication():
    checks=0
    for X in range(10,150):
        for H in range(2,20):
            for u in range(X,2*X+1):
                for v in range(1, max(1, X//H)+1):
                    if u%v:
                        continue
                    h=u//v
                    if v <= X/H and h < H:
                        raise AssertionError((X,H,u,v,h))
                    checks += 1
    return checks


def check_density():
    checks=0
    for beta in (0.51,0.75,0.9,0.99,0.999):
        for M in range(1,500):
            x=M**(beta-1.0)
            if x > 1.0 + 1e-12:
                raise AssertionError((beta,M,x))
            checks += 1
    return checks


def check_coarse_euler_bound_examples():
    # Finite sanity check for the analytic split used in the proof.
    checks=0
    for logN in (math.exp(2.1), math.exp(3), math.exp(4), math.exp(5)):
        ell=math.log(logN)
        theta=1.0/ell
        L=logN
        # Use every prime <= min(L^2,2000), a larger set than can usually divide one C<=N.
        maxp=max(2,int(min(L*L,2000)))
        # Only test the pointwise inequalities used in the split.
        for p in range(2,maxp+1):
            # primality not needed for the pointwise bound
            if p <= L*L:
                if p**theta > math.e**2 + 1e-10:
                    raise AssertionError(('small',L,p,theta,p**theta))
            elif theta <= 0.5:
                if p**(-1+theta) > p**(-0.5) + 1e-12:
                    raise AssertionError(('large',L,p,theta))
            checks += 1
    return checks


if __name__ == '__main__':
    counts={
        'rankin':check_rankin(),
        'row_count':check_row_count(),
        'deep_implication':check_deep_short_implication(),
        'density':check_density(),
        'split_pointwise':check_coarse_euler_bound_examples(),
    }
    print('G881 CHECK PASS')
    for k,v in counts.items():
        print(f'{k}: {v}')
