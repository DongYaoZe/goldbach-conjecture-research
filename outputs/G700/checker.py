from fractions import Fraction
from math import gcd, pi, cos, sin

# Exact exponent margins for alpha=3/5 designated conductor prime.
alpha = Fraction(3,5)
for beta in [Fraction(4,7), Fraction(23,40), Fraction(7,12)]:
    Uexp = 2*beta
    Hexp = 2*beta - 1
    assert 2*alpha - Uexp >= Fraction(1,30) if beta <= Fraction(7,12) else True
    assert Hexp < alpha

# Small diagnostic for CRT Gauss factorization using quadratic primitive characters.
def primes_upto(n):
    out=[]
    for x in range(2,n+1):
        if all(x%p for p in range(2,int(x**0.5)+1)):
            out.append(x)
    return out

def legendre(a,p):
    a%=p
    if a==0: return 0
    v=pow(a,(p-1)//2,p)
    return 1 if v==1 else -1

def inv(a,m):
    return pow(a,-1,m)

def gauss_prime(p):
    z=0j
    for a in range(p):
        z += legendre(a,p)*complex(cos(2*pi*a/p), sin(2*pi*a/p))
    return z

def gauss_composite(ps):
    q=1
    for p in ps:q*=p
    z=0j
    for a in range(q):
        ch=1
        for p in ps:
            ch*=legendre(a,p)
        z += ch*complex(cos(2*pi*a/q), sin(2*pi*a/q))
    return q,z

checks=0
for p in [3,5,7,11]:
    for l in [13,17,19]:
        if p==l: continue
        q,z = gauss_composite([p,l])
        rhs = legendre(l,p)*legendre(p,l)*gauss_prime(p)*gauss_prime(l)
        assert abs(z-rhs) < 1e-8
        checks += 1
print(f'CHECK=PASS crt_gauss_checks={checks} margin_top={float(2*alpha-Fraction(7,6)):.12f}')
