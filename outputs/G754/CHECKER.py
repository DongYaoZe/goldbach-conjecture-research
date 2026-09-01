import cmath, math
from itertools import product

TOL = 2e-8

def factor_sf(n):
    ps=[]
    x=n
    p=2
    while p*p<=x:
        if x%p==0:
            ps.append(p); x//=p
            if x%p==0: raise ValueError('not squarefree')
        p += 1
    if x>1: ps.append(x)
    return ps

def primitive_root_prime(p):
    phi=p-1
    fac=[]; x=phi; q=2
    while q*q<=x:
        if x%q==0:
            fac.append(q)
            while x%q==0: x//=q
        q+=1
    if x>1: fac.append(x)
    for g in range(2,p):
        if all(pow(g,phi//q,p)!=1 for q in fac):
            return g
    raise ValueError

def local_char_table(p,k):
    g=primitive_root_prime(p)
    log={1:0}; y=1
    for j in range(1,p-1):
        y=(y*g)%p; log[y]=j
    z=cmath.exp(2j*math.pi*k/(p-1))
    return {a:(z**log[a]) for a in range(1,p)}

def primitive_chars(r):
    ps=factor_sf(r)
    tables=[]
    for p in ps:
        if p==2:
            raise ValueError('checker uses odd squarefree r only')
        tables.append([local_char_table(p,k) for k in range(1,p-1)])
    chars=[]
    for choice in product(*tables):
        def chi(n, choice=choice, ps=ps):
            if math.gcd(n,r)!=1: return 0j
            v=1+0j
            for p,tab in zip(ps,choice): v*=tab[n%p]
            return v
        chars.append(chi)
    return chars

def tau(r,chi):
    return sum(chi(x)*cmath.exp(2j*math.pi*x/r) for x in range(r))

def kloosterman(d,a,b):
    if d==1: return 1+0j
    z=0j
    for x in range(1,d):
        if math.gcd(x,d)==1:
            z += cmath.exp(2j*math.pi*((a*x + b*pow(x,-1,d))%d)/d)
    return z

def mu_sf(n):
    return -1 if len(factor_sf(n))%2 else 1

def divisors_sf(r):
    ps=factor_sf(r)
    out=[1]
    for p in ps: out += [d*p for d in out[:]]
    return sorted(out)

def check_projector(r):
    chars=primitive_chars(r)
    units=[x for x in range(1,r) if math.gcd(x,r)==1]
    maxerr=0.0; cases=0
    for A in units:
        for B in units:
            lhs=sum((tau(r,ch)**2/r)*ch(A)*ch(B).conjugate() for ch in chars)/math.prod([p-1 for p in factor_sf(r)])
            rhs=0j
            for d in divisors_sf(r):
                t=r//d
                phit=math.prod([p-1 for p in factor_sf(t)]) if t>1 else 1
                if d==1:
                    kval=1+0j
                else:
                    c=(B*pow(A,-1,d))%d
                    tinv=pow(t,-1,d)
                    kval=kloosterman(d,1,(c*tinv*tinv)%d)
                rhs += mu_sf(t)/phit * kval
            rhs /= r
            err=abs(lhs-rhs); maxerr=max(maxerr,err); cases+=1
    return cases,maxerr

def check_dualization(r):
    chars=primitive_chars(r)
    units=[x for x in range(1,r) if math.gcd(x,r)==1]
    maxerr=0.0; cases=0
    for ch in chars:
        tr=tau(r,ch); tb=tau(r,lambda n,ch=ch: ch(n).conjugate())
        eps=tr/(r**0.5)
        maxerr=max(maxerr,abs(tr/tb - ch(-1)*eps*eps))
        for p in units:
            rhs=sum(ch(a).conjugate()*cmath.exp(2j*math.pi*a*p/r) for a in range(r))/tb
            maxerr=max(maxerr,abs(ch(p)-rhs)); cases+=1
    return cases,maxerr

if __name__=='__main__':
    total=0
    for r in [5,7,15,21,35]:
        c,e=check_projector(r); total+=c
        print('projector',r,c,'maxerr',e,'PASS' if e<TOL else 'FAIL')
        c2,e2=check_dualization(r); total+=c2
        print('dualization',r,c2,'maxerr',e2,'PASS' if e2<TOL else 'FAIL')
        assert e<TOL and e2<TOL
    print('TOTAL_CASES',total)
    print('FINITE_DIAGNOSTICS_PASS')
