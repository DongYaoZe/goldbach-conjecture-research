from fractions import Fraction as F
from math import gcd, isqrt

# Finite arithmetic guardrail for kappa=mu*mu and the unique cube-free m=u v^2 split.
def factor(n):
    d={}
    p=2
    while p*p<=n:
        while n%p==0:
            d[p]=d.get(p,0)+1; n//=p
        p+=1
    if n>1: d[n]=d.get(n,0)+1
    return d

def mobius(n):
    f=factor(n)
    if any(e>1 for e in f.values()): return 0
    return -1 if len(f)%2 else 1

def kappa(n):
    s=0
    for d in range(1,isqrt(n)+1):
        if n%d==0:
            s += mobius(d)*mobius(n//d)
            if d*d!=n:
                e=n//d
                s += mobius(e)*mobius(n//e)
    return s

def uv2(n):
    f=factor(n)
    if any(e>=3 for e in f.values()): return None
    u=v=1
    for p,e in f.items():
        if e==1: u*=p
        elif e==2: v*=p
    return u,v

for n in range(1,2000):
    kv=kappa(n); dec=uv2(n)
    if kv==0:
        assert dec is None
    else:
        assert dec is not None
        u,v=dec
        assert gcd(u,v)==1
        assert kappa(n)==kappa(u)

# Multiplying a primitive numerator by inv(v^2) preserves primitivity when (v,q)=1.
for q in range(2,80):
    for v in range(1,40):
        if gcd(v,q)!=1: continue
        invv2=pow((v*v)%q,-1,q)
        for K in range(1,q+1):
            assert gcd(K,q)==gcd((K*invv2)%q,q)

# Exact symbolic coefficient checks for the four squarepart-restored FS terms.
# Q=N^(1/2), V=N^nu, P=N^tau, R=N^(beta-2nu-tau).
def exponents(beta, nu, tau):
    rho = beta - 2*nu - tau
    return (
        F(5,8) + F(3,4)*beta - F(1,2)*nu - F(1,4)*tau,
        F(1,2) + F(3,4)*beta - F(1,2)*nu + F(1,4)*tau,
        F(5,8) + F(1,2)*beta + F(1,4)*tau,
        F(1,2) + beta - nu - F(1,4)*tau,
    )

def windows(beta, nu):
    return (
        (3*beta - 2*nu - F(3,2), 2 - 3*beta + 2*nu),
        (4*beta - 4*nu - 2, F(3,2) - 2*beta),
    )

def physical(beta, nu):
    x = beta - 2*nu
    return max(F(0), x-F(1,2)), min(x, F(1,2))

def feasible(beta,nu):
    x=beta-2*nu
    if not (F(0) <= nu < beta/2 and x>0):
        return False
    clo,chi=physical(beta,nu)
    if not clo<chi:
        return False
    for lo,hi in windows(beta,nu):
        if max(clo,lo) < min(chi,hi):
            return True
    return False

# Window equivalence to exponent < 1.
for beta in [F(10,19), F(7,12), F(3,5), F(2,3), F(7,10)]:
    for nu in [F(0), F(1,100), F(1,10), beta/F(3)]:
        if not (0 <= nu < beta/2):
            continue
        for tau in [F(1,100), F(1,10), F(1,4), F(2,5)]:
            E31,E32,E21,E22=exponents(beta,nu,tau)
            I3,I2=windows(beta,nu)
            assert ((E31<1 and E32<1) == (I3[0] < tau < I3[1]))
            assert ((E21<1 and E22<1) == (I2[0] < tau < I2[1]))

# Exact projected criterion on a rational grid in the H5 exterior.
for bnum in range(301, 450):
    beta=F(bnum,600)
    if not (F(1,2)<beta<F(3,4)):
        continue
    for nnum in range(0, 225):
        nu=F(nnum,600)
        if not (0<=nu<beta/2):
            continue
        predicted = (nu > F(3,2)*beta - F(7,8))
        assert feasible(beta,nu) == predicted, (beta,nu,feasible(beta,nu),predicted)

# Outside beta<3/4 there is no two-variable FS cell, on a dense grid.
for bnum in range(450, 540):
    beta=F(bnum,600)
    for nnum in range(0, 270):
        nu=F(nnum,600)
        if 0<=nu<beta/2:
            assert not feasible(beta,nu)

# p|r correction is automatically power-saving in either legal FS branch.
for bnum in range(301,450,3):
    beta=F(bnum,600)
    for nnum in range(0,225,3):
        nu=F(nnum,600)
        if not (0<=nu<beta/2):
            continue
        clo,chi=physical(beta,nu)
        for lo,hi in windows(beta,nu):
            a=max(clo,lo); b=min(chi,hi)
            if a<b:
                tau=(a+b)/2
                diag=F(1,2)+beta-nu-tau
                assert diag<1, (beta,nu,tau,diag)

# G383-style nonprimitive bad-descent bound after restoring V:
# V*(PR)*max(P,R) = N^(beta-nu+max(tau,rho)).
for bnum in range(301,450,3):
    beta=F(bnum,600)
    for nnum in range(0,225,3):
        nu=F(nnum,600); x=beta-2*nu
        if not (0<=nu<beta/2 and nu>F(3,2)*beta-F(7,8)): continue
        clo,chi=physical(beta,nu)
        for lo,hi in windows(beta,nu):
            a=max(clo,lo); b=min(chi,hi)
            if a<b:
                tau=(a+b)/2; rho=x-tau
                Ebad=beta-nu+max(tau,rho)
                assert Ebad<1, (beta,nu,tau,rho,Ebad)

# Benchmark and endpoint checks.
beta=F(3,5); nu=F(1,20); tau=F(1,4)
print('benchmark exponents', exponents(beta,nu,tau))
print('benchmark windows', windows(beta,nu), 'physical', physical(beta,nu))
assert feasible(beta,nu)

# Large-squarepart trivial family exponent Q*V*U = N^(1/2+beta-nu).
for beta in [F(10,19),F(3,5),F(3,4),F(9,10)]:
    if beta<1:
        nu=beta-F(1,2)+F(1,100)
        if nu<=beta/2:
            assert F(1,2)+beta-nu<1
    # u=1 endpoint nu=beta/2
    assert (F(1,2)+beta/2<1) == (beta<1)

print('PASS G392 exact squarepart FS algebra/projection/diagonal/trivial endpoint')
