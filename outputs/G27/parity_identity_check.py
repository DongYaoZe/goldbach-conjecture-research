from math import isqrt

def omega_big(n):
    x=n; k=0; p=2
    while p*p<=x:
        while x%p==0:
            x//=p; k+=1
        p += 1 if p==2 else 2
    if x>1: k+=1
    return k

def mobius(n):
    x=n; mu=1; p=2
    while p*p<=x:
        if x%p==0:
            x//=p; mu=-mu
            if x%p==0: return 0
            while x%p==0: x//=p
        p += 1 if p==2 else 2
    if x>1: mu=-mu
    return mu

def isprime(n):
    if n<2:return False
    if n%2==0:return n==2
    d=3
    while d*d<=n:
        if n%d==0:return False
        d+=2
    return True

bad=[]; outside=[]
for n in range(2,501):
    Om=omega_big(n); mu=mobius(n); lam=(-1)**Om
    I=int(isprime(n))
    f_lam=(1-lam)//2
    f_mu=(mu*mu-mu)//2
    f_Om=Om*(2-Om)
    if Om<=2 and (I!=f_lam or I!=f_mu or I!=f_Om):
        bad.append((n,Om,mu,lam,I,f_lam,f_mu,f_Om))
    if Om>=3 and (I!=f_lam or I!=f_mu or I!=f_Om):
        outside.append((n,Om,mu,lam,I,f_lam,f_mu,f_Om))
print('bad_on_Omega_le_2=',bad[:5], 'count=',len(bad))
print('first_outside_counterexamples=',outside[:8])
# verify square selector lambda-mu on Omega<=2
bad_sq=[]
for n in range(2,501):
    Om=omega_big(n); mu=mobius(n); lam=(-1)**Om
    # n is p^2 for prime p iff Om=2 and integer sqrt prime
    r=isqrt(n); sq=int(r*r==n and isprime(r))
    if Om<=2 and sq != lam-mu:
        bad_sq.append((n,Om,mu,lam,sq,lam-mu))
print('bad_square_selector=',bad_sq[:5], 'count=',len(bad_sq))
