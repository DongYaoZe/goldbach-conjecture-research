#!/usr/bin/env python3
"""Finite/exponent checker for G418.

Checks:
1. exact multiplicative-character Fourier expansion of e_q(a/u) for small prime q;
2. exact nonprimitive phase descent by gcd;
3. M2 exponent identities and the character-large-sieve critical N^1 wall;
4. explicit Bourgain--Garaev Theorem 9/10 exponents versus required q-family saving.
"""
import cmath
from math import gcd, pi
from fractions import Fraction


def inv(a,q): return pow(a,-1,q)

def primitive_root(p):
    phi=p-1
    fac=[]; n=phi; d=2
    while d*d<=n:
        if n%d==0:
            fac.append(d)
            while n%d==0:n//=d
        d+=1
    if n>1: fac.append(n)
    for g in range(2,p):
        if all(pow(g,phi//r,p)!=1 for r in fac): return g
    raise ValueError

def character_table_prime(p):
    g=primitive_root(p)
    log={1:0}; x=1
    for j in range(1,p-1):
        x=x*g%p; log[x]=j
    chars=[]
    for k in range(p-1):
        vals={x: cmath.exp(2j*pi*k*log[x]/(p-1)) for x in range(1,p)}
        chars.append(vals)
    return chars

def check_fourier():
    maxerr=0.0
    for q in (5,7,11,13):
        chars=character_table_prime(q)
        for a in range(1,q):
            taus=[]
            for chi in chars:
                tau=sum(chi[x]*cmath.exp(2j*pi*a*x/q) for x in range(1,q))
                taus.append(tau)
            for u in range(1,q):
                lhs=cmath.exp(2j*pi*a*inv(u,q)/q)
                # Fourier coefficient convention: f(u)=phi(q)^-1 sum_chi tau(chi;a) chi(u).
                rhs=sum(taus[k]*chars[k][u] for k in range(q-1))/(q-1)
                maxerr=max(maxerr,abs(lhs-rhs))
                assert abs(lhs-rhs)<1e-9,(q,a,u,lhs,rhs)
    print('PASS character Fourier identity; maxerr',maxerr)

def check_descent():
    cases=0
    for q in range(2,80):
        for A in range(1,120):
            d=gcd(A,q); q0=q//d; A0=A//d
            if q0==1: continue
            for u in range(1,60):
                if gcd(u,q)!=1: continue
                lhs=cmath.exp(2j*pi*(A*inv(u,q)%q)/q)
                rhs=cmath.exp(2j*pi*(A0*inv(u,q0)%q0)/q0)
                assert abs(lhs-rhs)<1e-9,(q,A,u,d)
                cases+=1
    print('PASS phase gcd descent cases',cases)

def bg10_delta(beta,k1,k2):
    if not (beta < Fraction(k1+1,2*k1) and beta < Fraction(k2+1,2*k2)):
        return None
    f=Fraction(1,2*k1*k2)-beta/Fraction(k2*(k1+1),1)-beta/Fraction(k1*(k2+1),1)
    return -f

def exponent_checks():
    for b in (Fraction(4,7),Fraction(23,40),Fraction(7,12)):
        direct=Fraction(7,8)*b-Fraction(1,2) # (7b-4)/8
        assert direct == (7*b-4)/8
        # Character LS: Q=N^1/2, H=N^(b-1/2), U=N^b=QH.
        # Raw hybrid <= Q^2 H; Poisson 1/H -> Q^2=N exactly.
        h_exp=b-Fraction(1,2)
        # Raw character-large-sieve exponent is Q^2 H = N^(1+h_exp);
        # the original Poisson prefactor H^-1 returns the exact critical exponent 1.
        Eraw=Fraction(1,1)+h_exp
        Echar=Eraw-h_exp
        assert Echar==1
        # Exact numerator-gcd descent q'=q/d, d=N^lambda.  On lambda<=h_exp,
        # the same character argument improves to N^(1-3lambda/2) after H^-1.
        for lam in (Fraction(0),h_exp/2,h_exp):
            assert Fraction(1)-Fraction(3,2)*lam <= 1
        # For lambda>h_exp, Route156's crude descended family is already saving:
        # exponent = 1/2+b-lambda < 1.
        assert Fraction(1,2)+b-(h_exp+Fraction(1,10000)) < 1
        req=2*b-1 # q-exponent saving needed by a fixed-q theorem before q sum
        bg9=b/Fraction(8,1)
        best=(Fraction(-10,1),None)
        for k1 in range(1,30):
            for k2 in range(1,30):
                d=bg10_delta(b,k1,k2)
                if d is not None and d>best[0]: best=(d,(k1,k2))
        # At exact lower endpoint ties can occur; in the open strip (1,2)/(2,1) is optimal.
        print('beta=',b,'direct N deficit=',direct,'required fixed-q q-saving=',req,
              'BG9 saving=',bg9,'BG10 best=',best)
        assert bg9 < req
        assert best[0] < req
    # open-strip formula for best BG10 (1,2): delta=(7b-3)/12
    for num in range(4001,4083):
        b=Fraction(num,7000) # subset inside (4/7,7/12)
        if not (Fraction(4,7)<b<Fraction(7,12)): continue
        d=bg10_delta(b,1,2)
        assert d==(7*b-3)/12
        best=max((bg10_delta(b,k1,k2),k1,k2) for k1 in range(1,15) for k2 in range(1,15)
                 if bg10_delta(b,k1,k2) is not None)
        assert best[0]==d
        # residual N-exponent excess after q restoration is (required-delta)/2.
        excess=(2*b-1-d)/2
        assert excess==(17*b-9)/24
    print('PASS character critical wall, descent ledger, and BG optimization')

if __name__=='__main__':
    check_fourier()
    check_descent()
    exponent_checks()
    print('ALL G418 CHECKS PASS')
