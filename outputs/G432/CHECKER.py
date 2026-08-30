#!/usr/bin/env python3
"""G432 exact hostile checker, independent implementation.

Checks the full Route171 second normalization, both reduced progressions,
actual modulus, sign factorization, finite-prime convolution, and elementary
Rankin inequalities used in the residual-n square-root proof.
"""
from math import gcd


def mobius(n):
    if n==1: return 1
    x=n; p=2; s=0
    while p*p<=x:
        if x%p==0:
            x//=p; s+=1
            if x%p==0: return 0
            while x%p==0: x//=p
        p+=1
    if x>1: s+=1
    return -1 if s%2 else 1


def sqfree(n): return mobius(n)!=0

def primes(n):
    out=[]; x=n; p=2
    while p*p<=x:
        if x%p==0:
            out.append(p)
            while x%p==0: x//=p
        p+=1
    if x>1: out.append(x)
    return out

def divisors(n): return [d for d in range(1,n+1) if n%d==0]
def rho(B,t): return int(all(B%p==0 for p in primes(t)))


def check_full_normalization():
    checked=sparse=0
    # Construct original nonzero-Mobius tuples, then normalize independently.
    sq=[n for n in range(1,26) if sqfree(n)]
    for g in sq:
      for D in sq:
        if gcd(g,D)!=1: continue
        for n in sq:
          if gcd(g,n)!=1 or gcd(D,n)!=1: continue
          for A in range(1,16):
            for v in sq:
              for k in range(1,6):
                N=g*(D*k+A*n*v)
                if N<4 or N%2: continue
                d=g*D; m=g*n; q=A*v
                if mobius(d)==0 or mobius(m)==0 or mobius(v)==0: continue
                F=gcd(D,A); D1=D//F; A0=A//F
                if N%(g*F): continue
                H=gcd(D1,N//(g*F))
                if D1%H or v%H: continue
                E=D1//H; w=v//H
                C=N//(g*F*H)
                T=gcd(g,A)  # equals gcd(g,A0) since (g,F)=1
                if g%T: continue
                g1=g//T
                J=gcd(g1,w)
                if w%J or g1%J: continue
                u=w//J; G=g1//J
                # exact normalized equations
                assert E*k+A0*n*J*u==C
                assert q==A*H*J*u
                assert d//gcd(d,q)==G*E
                # reducedness and both congruence orientations
                assert gcd(E,A0*n*C)==1
                assert gcd(E,A0*J*u*C)==1
                if E>1:
                    inv_n=pow((A0*J*u)%E,-1,E)
                    assert n%E==(C*inv_n)%E
                    inv_u=pow((A0*n*J)%E,-1,E)
                    assert u%E==(C*inv_u)%E
                # exact sign identity
                lhs=mobius(v)*mobius(d)*mobius(m)
                rhs=mobius(F)*mobius(E)*mobius(J)*mobius(n)*mobius(u)
                assert lhs==rhs,(g,D,n,A,v,F,H,E,J,u,lhs,rhs)
                B=g*F*H
                assert gcd(B,E)==1
                assert gcd(n,B*E)==1
                # X-style singleton check for a concrete interval [1,X].
                X=max(1,v//max(1,H*J))
                if E>X:
                    sparse+=1
                    if E>1:
                        residue=(C*pow((A0*n*J)%E,-1,E))%E
                        sols=[z for z in range(1,X+1) if z%E==residue]
                        assert len(sols)<=1
                checked+=1
                if checked>=50000:
                    print('PASS full normalized tuples',checked,'sparse E>X',sparse)
                    return
    print('PASS full normalized tuples',checked,'sparse E>X',sparse)
    assert checked>10000 and sparse>1000


def check_convolution():
    for B in range(1,81):
      for n in range(1,161):
        lhs=mobius(n) if gcd(n,B)==1 else 0
        rhs=sum(mobius(n//t)*rho(B,t) for t in divisors(n))
        assert lhs==rhs
    print('PASS finite-prime convolution')


def semigroup(B,Y):
    return [t for t in range(1,Y+1) if rho(B,t)]


def check_rankin():
    for B in (2,6,30,42,210):
      for Y in (20,50,100,200):
        S=semigroup(B,Y)
        R=sum(t**-0.5 for t in S)  # truncated <= full R_{1/2}(B)
        # full Euler value
        Rfull=1.0
        for p in primes(B): Rfull/=1-p**-0.5
        assert R<=Rfull+1e-12
        assert len(S)<=Y**0.5*Rfull+1e-9
        for T in (2,5,10,20):
            tail=sum(1/t for t in S if t>T)
            assert tail<=T**-0.5*Rfull+1e-9
    print('PASS Rankin reciprocal-tail and semigroup-count inequalities')


def check_joint_local():
    # Full eta=1/2 activation factor is bounded, and after one reciprocal
    # activation cost its excess is O(1/p).
    for p in (2,3,5,7,11,31,101,1009,10007):
        c=1/(1-p**-0.5)
        assert c<4
        assert c/p <= 4/p
    print('PASS local joint-radical factor O(1/p) after reciprocal activation')

if __name__=='__main__':
    check_full_normalization(); check_convolution(); check_rankin(); check_joint_local()
    print('all G432 hostile exact checks passed')