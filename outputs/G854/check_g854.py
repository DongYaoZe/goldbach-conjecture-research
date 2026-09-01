from fractions import Fraction
from math import isqrt, log

def pp_count(x):
    s=set()
    p=2
    # diagnostic brute force: bases need not be prime; using all bases only enlarges
    for a in range(2,isqrt(2*x)+2):
        y=a*a
        while y<=2*x:
            if x < y <= 2*x:
                s.add(y)
            y*=a
    return len(s)

# Exact exponent margins used in RESULT.
assert Fraction(153,256) < Fraction(3,5)
assert Fraction(21,50) > 0
assert Fraction(29,50) < 1
assert Fraction(1,2) < 1
print('PASS exact exponent envelopes')

# Diagnostic: proper powers in dyadic intervals grow on sqrt scale.
for X in [100,1000,10000,100000]:
    c=pp_count(X)
    assert c <= 20*isqrt(X)
print('PASS finite proper-power sparsity diagnostic')

# Diagnostic terminal survivor characterization on modest even targets.
def primes_upto(n):
    sieve=[True]*(n+1)
    if n>=0: sieve[0]=False
    if n>=1: sieve[1]=False
    for p in range(2,isqrt(n)+1):
        if sieve[p]:
            sieve[p*p:n+1:p]=[False]*(((n-p*p)//p)+1)
    return [i for i,v in enumerate(sieve) if v]

def least_prime(n):
    for p in primes_upto(isqrt(n)+1):
        if n%p==0:return p
    return n

for N in range(20,220,2):
    ps=primes_upto(N)
    pset=set(ps)
    for r in ps:
        for q in ps:
            if r>q or r*q>=N: continue
            m=N-r*q
            if m<=1 or m in pset: continue
            t=least_prime(m)
            if t>=isqrt(N)+1: continue
            # survivor means no prime <sqrt(N), not dividing N, divides m
            survivor=True
            for z in ps:
                if z*z>=N: break
                if N%z and m%z==0:
                    survivor=False; break
            if survivor:
                assert N%t==0 and (t==r or t==q)
print('PASS finite terminal-survivor characterization diagnostic')

print('G854 DIAGNOSTIC PASS')


# Diagnostic: unique-largest-prime map (ell,d)->ell*d is injective when P+(d)<ell.
def prime_factors(n):
    out=[]; t=n; p=2
    while p*p<=t:
        if t%p==0:
            out.append(p)
            while t%p==0:t//=p
        p+=1
    if t>1:out.append(t)
    return out
pairs={}
ps=primes_upto(80)
for ell in ps:
    for d in range(1,120):
        fac=prime_factors(d)
        if fac and max(fac)>=ell: continue
        if d%ell==0: continue
        m=ell*d
        old=pairs.get(m)
        if old is not None:
            assert old==(ell,d)
        pairs[m]=(ell,d)
print('PASS exposed-prime injectivity diagnostic')

# Diagnostic: reciprocal-phi squarefree majorant tau(d)^B/phi(d) <= K^omega(d)/d.
def phi(n):
    ans=n
    for p in prime_factors(n): ans=ans//p*(p-1)
    return ans
def tau(n):
    c=0
    for d in range(1,isqrt(n)+1):
        if n%d==0:c+=1+(d*d!=n)
    return c
def squarefree(n):
    for p in prime_factors(n):
        if n%(p*p)==0:return False
    return True
for B in range(4):
    K=2**(B+1)
    for d in range(1,500):
        if not squarefree(d): continue
        omega=len(prime_factors(d))
        assert tau(d)**B * d <= K**omega * phi(d)
print('PASS reciprocal-phi squarefree majorant diagnostic')
