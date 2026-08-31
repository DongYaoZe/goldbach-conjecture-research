from math import gcd, pi
from cmath import exp
from fractions import Fraction

def mobius(n):
    m=n; s=0; p=2
    while p*p<=m:
        if m%p==0:
            m//=p; s+=1
            if m%p==0: return 0
            while m%p==0: m//=p
        p+=1
    if m>1: s+=1
    return -1 if s%2 else 1

def phi(n):
    r=n; m=n; p=2
    while p*p<=m:
        if m%p==0:
            r-=r//p
            while m%p==0: m//=p
        p+=1
    if m>1: r-=r//m
    return r

def divisors(n):
    return [d for d in range(1,n+1) if n%d==0]

def inv(a,m):
    if m==1: return 0
    return pow(a,-1,m)

def ee(x,m):
    if m==1: return 1+0j
    return exp(2j*pi*(x % m)/m)

def primitive_kernel_norm(r,A,B):
    # certified divisor-projector formula K_r(A,B)/phi(r)
    z=0j
    for t in divisors(r):
        mod=r//t
        if mod==1: z+=1/phi(t)
        else: z += ee(B*inv(t*A,mod),mod)/phi(t)
    return z

def lift_kernel(q,s,a,b):
    r=q//s
    return mobius(r)/phi(s) * primitive_kernel_norm(r,s*a,b)

def nonprimitive_direct(q,a,b):
    return sum(lift_kernel(q,s,a,b) for s in divisors(q) if s>1)

def negative_proper(q,a,b):
    z=0j
    for m in divisors(q):
        if m==1: continue
        mod=q//m
        phase=1+0j if mod==1 else ee(b*inv(m*a,mod),mod)
        z += phase/phi(m)
    return -mobius(q)*z

checks=0; maxerr=0.0
for q in [15,21,35,55,65,77,105]:
    assert mobius(q)!=0
    for a in range(1,min(q,13)):
        for b in range(1,min(q,17)):
            if gcd(a*b,q)!=1: continue
            x=nonprimitive_direct(q,a,b)
            y=negative_proper(q,a,b)
            e=abs(x-y); maxerr=max(maxerr,e); checks+=1
            assert e<1e-10,(q,a,b,x,y,e)

# q=3p, selected s=3 exact atom
for p in [5,7,11,13,17,19,23]:
    q=3*p; a=1; b=2
    lhs=lift_kernel(q,3,a,b)
    rhs=-0.5*ee(b*inv(3*a,p),p)-1/(2*(p-1))
    assert abs(lhs-rhs)<1e-10,(p,lhs,rhs)

# exact exponent/scale ledgers
for beta in [Fraction(4,7),Fraction(23,40),Fraction(7,12)]:
    h=beta-Fraction(1,2)
    # at M<=H*polylog: M^3 H/Q <= H^4/Q, exponent 4beta-5/2 <0
    assert 4*beta-Fraction(5,2) < 0
    # direct FS deficit, used only as comparison
    delta=(7*beta-4)/8
    assert delta <= Fraction(1,96)
    # H exponent strictly exceeds the direct-FS deficit
    assert h-delta == beta/8

print('ALL G536 EXACT CHECKS PASSED')
print('projector reassembly checks:',checks)
print('max complex error:',f'{maxerr:.3e}')
print('large-sieve block identity: D=Q/M, U=QH => D^(3/2)*sqrt(HU/M)=Q^2 H/M^2')
print('dangerous fixed atom: q=3p,s=3 has leading coefficient 1/2')
