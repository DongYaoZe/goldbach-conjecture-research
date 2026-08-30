import cmath, math
from math import gcd


def e(x):
    return cmath.exp(2j*math.pi*x)

def legendre_char_mod_prime(p, n):
    n %= p
    if n == 0: return 0
    return 1 if pow(n,(p-1)//2,p)==1 else -1

def tau(mod, chi):
    return sum(chi(a)*e(a/mod) for a in range(mod))

def induced(prime_r, q):
    return lambda n: legendre_char_mod_prime(prime_r,n) if gcd(n,q)==1 else 0

# exact induced Gauss formula for several squarefree lifts of a primitive quadratic character
for r,q in [(3,15),(3,21),(5,15),(5,35)]:
    m=q//r
    chi_star=lambda n,r=r: legendre_char_mod_prime(r,n)
    chi_q=induced(r,q)
    lhs=tau(q,chi_q)
    # mu(m) for chosen prime m
    mu_m=-1
    rhs=mu_m*chi_star(m)*tau(r,chi_star)
    assert abs(lhs-rhs)<1e-9,(r,q,lhs,rhs)
print('PASS induced Gauss formula examples')

# character completion for prime moduli: enumerate all multiplicative characters using a primitive root

def primitive_root(p):
    for g in range(2,p):
        seen={pow(g,k,p) for k in range(p-1)}
        if len(seen)==p-1:return g
    raise ValueError

def chars_prime(p):
    g=primitive_root(p)
    log={pow(g,k,p):k for k in range(p-1)}
    chars=[]
    for j in range(p-1):
        def chi(n,j=j):
            n%=p
            if n==0:return 0
            return e(j*log[n]/(p-1))
        chars.append(chi)
    return chars

for p in [5,7,11,13]:
    chars=chars_prime(p)
    for a in range(1,p):
        for x in range(1,p):
            inv=pow(x,-1,p)
            lhs=e(a*inv/p)
            rhs=sum(tau(p,chi)*chi(a).conjugate()*chi(x) for chi in chars)/(p-1)
            assert abs(lhs-rhs)<1e-8,(p,a,x,lhs,rhs)
print('PASS multiplicative-character reciprocal completion')

# primitive numerator descent identity e_q(A x^-1)=e_{q/g}((A/g) x^-1)
for q in [6,10,15,21,30,35]:
    for A in range(1,3*q):
        g=gcd(A,q); s=q//g; a=A//g
        for x in range(1,q):
            if gcd(x,q)!=1: continue
            lhs=e((A*pow(x,-1,q))/q)
            rhs=e((a*pow(x%s,-1,s))/s) if s>1 else 1+0j
            assert abs(lhs-rhs)<1e-8,(q,A,x,g,lhs,rhs)
print('PASS primitive numerator descent')
