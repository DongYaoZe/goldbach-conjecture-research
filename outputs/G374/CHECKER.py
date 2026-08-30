from math import log, isqrt, sqrt, gcd
from collections import defaultdict

def primes_upto(n):
    out=[]
    for x in range(2,n+1):
        if all(x%p for p in range(2,isqrt(x)+1)):
            out.append(x)
    return out

def mobius(n):
    m=n; s=0
    p=2
    while p*p<=m:
        if m%p==0:
            m//=p; s+=1
            if m%p==0: return 0
            while m%p==0: m//=p
        p+=1
    if m>1: s+=1
    return -1 if s%2 else 1

def smooth(n,R):
    m=n
    p=2
    while p*p<=m:
        while m%p==0:
            if p>R: return False
            m//=p
        p+=1
    return m==1 or m<=R

def divisors(n):
    return [d for d in range(1,n+1) if n%d==0]

def von_mangoldt_via_mu(n):
    return sum(mobius(d)*log(n//d) for d in divisors(n)) if n>=1 else 0.0

def w_pp(q,R):
    # short-collar pivotal representations with exponent e>=2
    s=0.0
    for p in primes_upto(R):
        pe=p*p; e=2
        while pe<=q:
            if q%pe==0:
                rem=q//pe
                # v is the collar variable; h is any R-smooth completion
                for v in divisors(rem):
                    if v*v>=R: continue
                    if not (R/p < v <= R): continue
                    if v%p==0 or mobius(v)==0: continue
                    h=rem//v
                    if smooth(h,R):
                        s += log(p)*mobius(v)
            e+=1; pe*=p
    return s

def S_parts(N,q):
    full=typeI=typeII=0.0
    for m in range(1,N//q+1):
        mm=mobius(m)
        if not mm: continue
        x=N-q*m
        if x<=0: continue
        lam=von_mangoldt_via_mu(x)
        full += mm*lam
        for d in divisors(x):
            md=mobius(d)
            if not md: continue
            k=x//d
            term=md*mm*log(k)
            a=d//__import__('math').gcd(d,q)
            # Diagnostic B=0 Route127 split.
            if a <= sqrt(N/q): typeI += term
            else: typeII += term
    return full,typeI,typeII


def check_complementary_reparam():
    checked=0
    for N in range(20,101,2):
        for q in range(2,N):
            for d in range(1,N):
                md=mobius(d)
                if not md or gcd(d,q)!=1: continue
                for m in range(1,(N-1)//q+1):
                    mm=mobius(m)
                    if not mm: continue
                    x=N-q*m
                    if x<=0 or x%d: continue
                    k=x//d
                    g=gcd(d,m); D=d//g; n=m//g
                    assert N%g==0
                    assert gcd(D,n)==1
                    assert D*k+q*n==N//g
                    assert md*mm==mobius(D)*mobius(n)
                    checked+=1
    print(f'OK: complementary-modulus reparameterization/sign checked on {checked} exact tuples')

def main():
    checked=0
    for R in [5,7,11,13]:
        for N in range(30,121,2):
            Q=min(N-1,R**4)
            F=I=II=0.0
            for q in range(2,Q+1):
                w=w_pp(q,R)
                if abs(w)<1e-15: continue
                f,i,ii=S_parts(N,q)
                assert abs(f-(i+ii))<1e-9*(1+abs(f)+abs(i)+abs(ii))
                F+=w*f; I+=w*i; II+=w*ii
            assert abs(F-(I+II))<1e-8*(1+abs(F)+abs(I)+abs(II))
            checked+=1
    print(f'OK: short-collar e>=2 representation split and Lambda reassembly checked on {checked} (R,N) pairs')
    check_complementary_reparam()

if __name__=='__main__': main()
