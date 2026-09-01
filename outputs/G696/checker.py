import cmath
import math
from fractions import Fraction
from itertools import product


def factor_squarefree(n):
    ps=[]
    x=n
    p=2
    while p*p<=x:
        if x%p==0:
            ps.append(p)
            x//=p
            if x%p==0:
                raise ValueError('not squarefree')
        p += 1 if p==2 else 2
    if x>1: ps.append(x)
    return ps


def phi(n):
    out=n
    for p in factor_squarefree(n):
        out=out//p*(p-1)
    return out


def divisors_sf(n):
    ps=factor_squarefree(n)
    ds=[1]
    for p in ps:
        ds += [d*p for d in list(ds)]
    return sorted(ds)


def primitive_root(p):
    fac=[]
    z=p-1
    q=2
    while q*q<=z:
        if z%q==0:
            fac.append(q)
            while z%q==0: z//=q
        q+=1
    if z>1: fac.append(z)
    for g in range(2,p):
        if all(pow(g,(p-1)//q,p)!=1 for q in fac):
            return g
    raise RuntimeError


def local_logs(p):
    g=primitive_root(p)
    tab={}
    x=1
    for e in range(p-1):
        tab[x]=e
        x=(x*g)%p
    return tab


def primitive_chars_squarefree(r):
    ps=factor_squarefree(r)
    if 2 in ps:
        raise ValueError('checker uses odd r')
    logs={p:local_logs(p) for p in ps}
    # Primitive modulo squarefree odd r iff each local character is nonprincipal.
    ks=[range(1,p-1) for p in ps]
    for kvals0 in product(*ks):
        kvals=tuple(kvals0)
        def chi(n, kvals=kvals):
            z=1+0j
            for p,k in zip(ps,kvals):
                a=n%p
                if a==0:
                    return 0j
                e=logs[p][a]
                z *= cmath.exp(2j*math.pi*k*e/(p-1))
            return z
        yield chi


def e(n, a):
    return cmath.exp(2j*math.pi*(a % n)/n)


def inv(a,n):
    return pow(a,-1,n)


def gauss(r,chi):
    return sum(chi(x)*e(r,x) for x in range(r))


def check_projector(r,a,b):
    lhs=0j
    chars=list(primitive_chars_squarefree(r))
    for chi in chars:
        lhs += gauss(r,chi)*chi(a)*chi(b).conjugate()
    rhs=0j
    for d in divisors_sf(r):
        t=r//d
        phase=1 if d==1 else e(d, (b*inv(a,d)*inv(t,d))%d)
        rhs += phi(d)*phase
    err=abs(lhs-rhs)
    if err>1e-8:
        raise AssertionError((r,a,b,lhs,rhs,err))
    return len(chars),err


def check_common_frequency(q,r,s,v,N,u,k):
    assert q==r*s and math.gcd(r,s)==1
    assert r%v==0
    d=r//v
    assert math.gcd(d,s*v*u)==1
    # Poisson congruence k == N/(s v u) mod d
    assert (k*s*v*u-N)%d==0
    j=s*v*k
    assert (N-j*u)%d==0
    assert math.gcd(r,j)==v, (r,j,v,math.gcd(r,j))
    # localizer argument identity H*k/d = H*j/q for any H
    assert Fraction(k,d)==Fraction(j,q)
    return j,d


def delta(p,M):
    return Fraction(1 if M%p==0 else 0,1)-Fraction(1,p-1)


def check_centering(q,r,s,j,N,u):
    v=math.gcd(r,j)
    d=r//v
    assert q==r*s and math.gcd(r,s)==1 and math.gcd(v,d)==1
    M=N-j*u
    lhs=Fraction(1 if M%d==0 else 0, phi(s)*phi(v))
    rhs=Fraction(1,phi(q))
    for p in factor_squarefree(d):
        rhs *= 1+(p-1)*delta(p,M)
    if lhs!=rhs:
        raise AssertionError((q,r,s,j,N,u,v,d,M,lhs,rhs))
    # subset expansion also exact
    total=Fraction(0,1)
    for a in divisors_sf(d):
        term=Fraction(phi(a),phi(q))
        for p in factor_squarefree(a):
            term*=delta(p,M)
        total+=term
    assert total==lhs
    # all-principal baseline is 1/phi(q), independent of v
    return v,d,lhs,Fraction(1,phi(q))

# 1) primitive Gauss projector formula on composite squarefree conductors
maxerr=0.0
cases=0
for r in (15,21,35):
    for a in range(1,r):
        if math.gcd(a,r)>1: continue
        for b in range(1,r):
            if math.gcd(b,r)>1: continue
            nc,err=check_projector(r,a,b)
            maxerr=max(maxerr,err); cases+=1
print('PASS primitive composite Gauss projector:',cases,'unit pairs; maxerr',maxerr)

# 2) exact near-primitive lift/common-frequency mapping examples.
# Choose k from the exact congruence class modulo d; s is a genuine lift.
cf=0
for r,s,v,N,u in [
    (105,2,3,11,13),
    (165,7,5,13,17),
    (385,3,7,19,23),
]:
    q=r*s; d=r//v
    assert math.gcd(N*s*v*u,d)==1
    k0=(N*inv(s*v*u,d))%d
    for z in (0,1,2):
        k=k0+z*d
        j,d2=check_common_frequency(q,r,s,v,N,u,k)
        cf+=1
print('PASS lift+projector common-frequency map:',cf,'cases')

# 3) exact local principal/centered factorization on many algebraic cases.
cc=0
for r,s in [(105,2),(165,7),(385,3)]:
    q=r*s
    for j in range(s,220,s):
        if math.gcd(s,r)>1: continue
        v=math.gcd(r,j)
        # only exact-support gcd strata with gcd(r,j)=v and d coprime to j are automatic
        d=r//v
        if math.gcd(d,j)>1: continue
        for N in (11,13,19):
            if math.gcd(N,d)>1: continue
            for u in (17,23,29):
                if math.gcd(u,q)>1: continue
                check_centering(q,r,s,j,N,u); cc+=1
print('PASS exact composite principal/centered CRT factorization:',cc,'cases')

# 4) prime boundary specialization: r=q prime, s=1, j<q gives v=1.
for q in (101,103,107):
    for j in (7,11,19):
        assert math.gcd(q,j)==1
        v,d,lhs,base=check_centering(q,q,1,j,2,13)
        assert v==1 and d==q and base==Fraction(1,q-1)
print('PASS G679 prime-boundary specialization')

print('ALL G696 DIAGNOSTIC CHECKS PASS')
