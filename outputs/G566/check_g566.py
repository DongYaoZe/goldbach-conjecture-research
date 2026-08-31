from fractions import Fraction
from math import gcd, isqrt, tau, pi
import cmath


def mobius(n):
    if n == 1:
        return 1
    x=n; p=2; s=0
    while p*p<=x:
        if x%p==0:
            e=0
            while x%p==0:
                x//=p; e+=1
            if e>1: return 0
            s+=1
        p += 1 if p==2 else 2
    if x>1: s+=1
    return -1 if s%2 else 1


def squarefree(n):
    return mobius(n)!=0

# 1) exact gcd-stratum bijection on primitive numerator support.
checks=0
for q in range(2,180):
    if not squarefree(q):
        continue
    for N in range(2,80):
        if gcd(N,q)!=1:
            continue
        for j in range(1,100):
            m=gcd(q,j)
            d=q//m
            assert gcd(d,m)==1
            for u in range(1,80):
                if gcd(u,q)!=1:
                    continue
                lhs=(d!=0 and (N-j*u)%d==0)
                if lhs:
                    # on incidence support, d and j must be coprime; hence m=(q,j)
                    assert gcd(d,j)==1
                    assert gcd(q,j)==m
                    # reverse fixed-m description: m|j, d=q/m, d|N-ju
                    k=j//m
                    assert j==m*k and (N-m*k*u)%d==0
                checks+=1

# 2) fixed m Poisson-dual rescaling j=mk preserves incidence exactly.
for m in range(1,20):
    if not squarefree(m):
        continue
    for d in range(2,80):
        if not squarefree(d) or gcd(d,m)!=1:
            continue
        for N in range(2,50):
            if gcd(N,d)!=1:
                continue
            for k in range(1,30):
                j=m*k
                for u in range(1,30):
                    if gcd(m*u,d)!=1:
                        continue
                    assert ((N-m*k*u)%d==0) == ((N-j*u)%d==0)

# 3) squarefree principal Gauss/Ramanujan sum: tau_d(chi0;A)=mu(d) for (A,d)=1.
for d in range(2,80):
    if not squarefree(d):
        continue
    for A in range(1,d):
        if gcd(A,d)!=1:
            continue
        s=sum(cmath.exp(2j*pi*A*x/d) for x in range(1,d+1) if gcd(x,d)==1)
        assert abs(s-mobius(d)) < 1e-8

# 4) exact numerator-gcd descent identity.
# If g=(Nh,d), a=(g,N), t=g/a, d=g*r, h=t*h0, then
# e_d(Nh/v)=e_r((N/a)h0/v) on the unit support.
for d in range(2,100):
    if not squarefree(d):
        continue
    for N in range(2,40):
        for h in range(1,35):
            g=gcd(N*h,d)
            a=gcd(g,N)
            t=g//a
            assert h%t==0
            r=d//g
            h0=h//t
            N0=N//a
            assert gcd(N0*h0,r)==1
            for v in range(1,d+1):
                if gcd(v,d)!=1:
                    continue
                invd=pow(v,-1,d)
                z1=cmath.exp(2j*pi*((N*h*invd)%d)/d)
                if r==1:
                    z2=1+0j
                else:
                    invr=pow(v,-1,r)
                    z2=cmath.exp(2j*pi*((N0*h0*invr)%r)/r)
                assert abs(z1-z2)<1e-8

# 5) exact scale ledger in N-exponents.
# Q=N^1/2, H=N^(beta-1/2), P=N^(beta/2), U=P^2=QH, J=Q/H=N^(1-beta).
for beta in [Fraction(4,7), Fraction(23,40), Fraction(7,12)]:
    q=Fraction(1,2)
    h=beta-Fraction(1,2)
    p=beta/2
    u=2*p
    j=q-h
    assert u==q+h==beta
    assert j==1-beta
    # fixed m has no fixed-power exponent: D~Q, K~J at exponent level.
    assert j+u==1  # common j*p1*p2 product has physical size N

print('G566 EXACT CHECKS PASS')
print('finite primitive gcd-stratum tuples checked =', checks)
print('common top dual frequency: J=Q/H=N^(1-beta)')
print('common product scale: J*P^2=N')
print('primitive face m=1 is gcd(q,j)=1')
print('small proper quotient m is gcd(q,j)=m on the primitive-numerator main layer')
print('principal squarefree Gauss term verified: tau_d(chi0;A)=mu(d)')
print('exact numerator-gcd descent phase identity verified')
