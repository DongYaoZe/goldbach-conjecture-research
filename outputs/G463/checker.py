import cmath, math
from itertools import product

TOL=2e-9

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

def phi(n):
    out=n; x=n; p=2
    while p*p<=x:
        if x%p==0:
            out=out//p*(p-1)
            while x%p==0: x//=p
        p += 1 if p==2 else 2
    if x>1: out=out//x*(x-1)
    return out

def primes_of_squarefree(n):
    ps=[]; x=n; p=2
    while p*p<=x:
        if x%p==0:
            x//=p; ps.append(p)
            if x%p==0: raise ValueError('not squarefree')
        p += 1 if p==2 else 2
    if x>1: ps.append(x)
    return ps

def primitive_root(p):
    fac=[]; x=p-1; q=2
    while q*q<=x:
        if x%q==0:
            fac.append(q)
            while x%q==0: x//=q
        q+=1
    if x>1: fac.append(x)
    for g in range(2,p):
        if all(pow(g,(p-1)//q,p)!=1 for q in fac): return g
    raise RuntimeError

def log_table(p):
    g=primitive_root(p); tab={}; y=1
    for j in range(p-1):
        tab[y]=j; y=y*g%p
    return tab

def local_char(p,k,a,tabs):
    a%=p
    if a==0: return 0j
    return cmath.exp(2j*math.pi*k*tabs[p][a]/(p-1))

def primitive_chars_squarefree(r):
    ps=primes_of_squarefree(r)
    tabs={p:log_table(p) for p in ps}
    # each local exponent nonzero => conductor includes every p
    for ks in product(*[range(1,p-1) for p in ps]):
        def chi(a, ks=ks):
            z=1+0j
            for p,k in zip(ps,ks):
                z*=local_char(p,k,a,tabs)
            return z
        yield chi

def e(n,a): return cmath.exp(2j*math.pi*(a%n)/n)

def inv(a,n): return pow(a,-1,n)

def divisors(n):
    ds=[]
    for d in range(1,n+1):
        if n%d==0: ds.append(d)
    return ds

checked=0; maxerr=0.0
for r in [15,21,35,55,65,77]:
    if mobius(r)==0: continue
    chars=list(primitive_chars_squarefree(r))
    assert len(chars)==sum(mobius(r//d)*phi(d) for d in divisors(r))
    units=[a for a in range(1,r) if math.gcd(a,r)==1]
    for B in units[:6]:
      for u in units[-6:]:
        # character side: sum primitive tau(chi) chi(u) bar chi(B)
        lhs=0j
        for chi in chars:
            tau=sum(chi(x)*e(r,x) for x in units)
            lhs += tau*chi(u)*chi(B).conjugate()
        rhs=0j
        for d in divisors(r):
            m=r//d
            # after Gauss variable x and primitive projector
            phase = 1+0j if d==1 else e(d, (B*inv((m*u)%d,d))%d)
            rhs += phi(d)*phase
        err=abs(lhs-rhs); maxerr=max(maxerr,err)
        assert err<TOL,(r,B,u,lhs,rhs,err)
        # physical normalization equivalence
        rhs2=0j
        for d in divisors(r):
            m=r//d
            phase=1+0j if d==1 else e(d,(B*inv((m*u)%d,d))%d)
            rhs2 += mobius(d)*mobius(m)/phi(m)*phase
        lhs2=mobius(r)/phi(r)*lhs
        err=abs(lhs2-rhs2); maxerr=max(maxerr,err)
        assert err<TOL,(r,B,u,lhs2,rhs2,err)
        # reciprocity when d>1
        for d in divisors(r):
            m=r//d
            if d==1: continue
            v=m*u
            if math.gcd(v,d)!=1: continue
            left=e(d,B*inv(v,d))
            right=e(v,-B*inv(d,v))*cmath.exp(2j*math.pi*B/(d*v))
            err=abs(left-right); maxerr=max(maxerr,err)
            assert err<TOL
        checked+=1
print('checked fixed-r primitive Gauss reassemblies:',checked)
print('max numerical error:',maxerr)
print('ALL G463 EXACT CHECKS PASSED')
