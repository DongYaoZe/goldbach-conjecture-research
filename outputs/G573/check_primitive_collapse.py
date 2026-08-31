from math import gcd, log


def divisors(n):
    out=[]
    for d in range(1,int(n**0.5)+1):
        if n%d==0:
            out.append(d)
            if d*d!=n: out.append(n//d)
    return sorted(out)


def factor(n):
    f={}
    p=2
    while p*p<=n:
        while n%p==0:
            f[p]=f.get(p,0)+1
            n//=p
        p+=1
    if n>1: f[n]=f.get(n,0)+1
    return f


def mobius(n):
    f=factor(n)
    if any(e>1 for e in f.values()): return 0
    return -1 if len(f)%2 else 1


def pp(n):
    """Return (p,k) if n=p^k with p prime, else None."""
    if n<2: return None
    f=factor(n)
    if len(f)!=1: return None
    p,k=next(iter(f.items()))
    return p,k


def von_mangoldt(n):
    z=pp(n)
    return 0.0 if z is None else log(z[0])

# Exhaustive classification: any nonzero r<g divisor-correction with mu(r)!=0
# has G=g/r a prime power, and the residual C0-A*n is a power of the same prime.
cases=0
for Bu in range(1,121):
    for C in range(1,181):
        g=gcd(Bu,C); A=Bu//g; C0=C//g
        assert gcd(A,C0)==1
        for n in range(1,181):
            for r in divisors(g):
                if r==g or mobius(r)==0: continue
                v=C//r-(Bu//r)*n
                if v<=0 or von_mangoldt(v)==0: continue
                cases += 1
                G=g//r
                zG=pp(G)
                assert zG is not None
                p,a=zG
                t=C0-A*n
                assert t>=1
                if t>1:
                    zt=pp(t)
                    assert zt is not None and zt[0]==p
                # squarefree g sharpens G to one prime and r=g/p
                if mobius(g)!=0:
                    assert a==1 and r==g//p

# Structural count of possible nonprimitive r with mu(r)!=0 and g/r prime power.
for g in range(1,500):
    eligible=[r for r in divisors(g) if r<g and mobius(r)!=0 and pp(g//r)]
    w=len(factor(g))
    assert len(eligible) <= 2*w
    if mobius(g)!=0:
        assert set(eligible)=={g//p for p in factor(g)}
    else:
        assert mobius(g)==0

# Endpoint atom identity for the completed projector on a finite box.
for q in range(1,60):
    for m in range(1,100):
        lhs=0.0
        for k in divisors(m):
            E=m//k
            if gcd(k,q)==1:
                lhs += mobius(E)*log(k)
        rhs=0.0
        for r in divisors(gcd(q,m)):
            rhs += mobius(r)*von_mangoldt(m//r)
        if q % m == 0:
            rhs += mobius(m)*log(m)
        assert abs(lhs-rhs)<1e-9, (q,m,lhs,rhs)

print('nonprimitive classified cases:', cases)
print('eligible-r structure through g<500: PASS')
print('completed projector endpoint identity: PASS')
print('ALL G573 INDEPENDENT ALGEBRA CHECKS PASS')
