from fractions import Fraction
from math import gcd

MAX=220
spf=list(range(MAX+1))
for p in range(2,int(MAX**0.5)+1):
    if spf[p]==p:
        for n in range(p*p,MAX+1,p):
            if spf[n]==n: spf[n]=p

def fac(n):
    out=[]
    while n>1:
        p=spf[n]; e=0
        while n%p==0:
            n//=p; e+=1
        out.append((p,e))
    return out

def is_prime(n): return n>=2 and spf[n]==n

def squarefree(n): return all(e==1 for _,e in fac(n))

def mu(n):
    if not squarefree(n): return 0
    return -1 if len(fac(n))%2 else 1

def phi(n):
    z=n
    for p,_ in fac(n): z=z//p*(p-1)
    return z

def divisors(n):
    ds=[1]
    for p,e in fac(n):
        base=ds[:]; mul=1
        for _ in range(e):
            mul*=p
            ds += [d*mul for d in base]
    return sorted(ds)

def E(m,M):
    return Fraction(1 if M%m==0 else 0,1)-Fraction(1,phi(m))

def cprime(p,M):
    return p-1 if M%p==0 else -1

primes=[p for p in range(3,24) if is_prime(p)]
qvals=[q for q in range(6,121) if squarefree(q) and not is_prime(q)]
checks=prime_unique=ram_checks=0
witness=None
for N in (100,104,106):
    for q in qvals:
        for j in range(1,q,2):
            g=gcd(q,j); d=q//g
            for a in divisors(g):
                if is_prime(q//a):
                    assert a==g and is_prime(d)
                    prime_unique+=1
            for p1 in primes[:5]:
                for p2 in primes[:5]:
                    x=p1*p2; M=N-j*x
                    orig=Fraction(0)
                    if g==1:
                        orig=mu(q)*E(q,M)
                    elif is_prime(d):
                        orig=Fraction(1,phi(g))*E(d,M)

                    comp_coeff=sum(mu(q//a) for a in divisors(g) if not is_prime(q//a))
                    rhs=comp_coeff*E(q,M)
                    if g>1 and is_prime(d):
                        corr=Fraction(1,phi(g))*(M%d==0)-(M%q==0)
                        target=(Fraction(1,phi(g))-(N%g==0))*(M%d==0)
                        assert corr==target
                        assert Fraction(1+cprime(d,M),d)==(M%d==0)
                        rhs += corr; ram_checks+=1
                        if witness is None and target and gcd(N,q)==1 and gcd(x,q)==1:
                            witness=(N,q,j,g,d,p1,p2,M,target,orig)
                    assert orig==rhs
                    checks+=1

# Deterministic explicit physical-unit-style witness for non-cancellation.
N,q,j,p1,p2=104,15,3,11,13
g=gcd(q,j); d=q//g; M=N-j*p1*p2
assert gcd(g,d)==1 and gcd(N,q)==1 and gcd(p1*p2,q)==1 and d==5 and M%d==0 and M%q!=0
assert (Fraction(1,phi(g))-(N%g==0))*(M%d==0)==Fraction(1,2)
assert witness is not None
print(f'recombination_checks={checks}')
print(f'prime_quotient_uniqueness_checks={prime_unique}')
print(f'ramanujan_residual_checks={ram_checks}')
print('explicit_nonzero_residual=(N=104,q=15,j=3,g=3,d=5,p1=11,p2=13,residual=1/2)')
print('full prime/composite cancellation: REFUTED pointwise')
print('all checks: OK')
