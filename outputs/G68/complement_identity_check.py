from math import gcd, log

def factorint(n):
    f={}; p=2
    while p*p<=n:
        while n%p==0:
            f[p]=f.get(p,0)+1; n//=p
        p += 1 if p==2 else 2
    if n>1: f[n]=f.get(n,0)+1
    return f

def mobius(n):
    f=factorint(n)
    if any(e>1 for e in f.values()): return 0
    return -1 if len(f)%2 else 1

def divisors(n):
    ds=[1]
    for p,e in factorint(n).items():
        ds=[d*p**j for d in ds for j in range(e+1)]
    return ds

def von_mangoldt(n):
    if n < 2: return 0.0
    f=factorint(n)
    if len(f)==1: return log(next(iter(f)))
    return 0.0

def mu_conv_Lambda(n):
    return sum(mobius(d)*von_mangoldt(n//d) for d in divisors(n))

rows=[]
for k in range(2,80):
    if mobius(k)==0: continue
    for ell in range(2,80):
        if mobius(ell)==0 or gcd(k,ell)!=1: continue
        lhs=mobius(k)*mobius(k*ell)*log(k/(k*ell))
        rhs=-mobius(ell)*log(ell)
        conv=mu_conv_Lambda(ell)
        err=max(abs(lhs-rhs),abs(rhs-conv))
        rows.append((k,ell,lhs,rhs,conv,err))
assert max(r[-1] for r in rows)<1e-12
print('checked squarefree coprime (k,ell) pairs:',len(rows))
print('max error:',max(r[-1] for r in rows))
print('identity: mu(k)mu(k ell) log(k/(k ell)) = -mu(ell)log ell = (mu*Lambda)(ell)')
for r in rows[:12]: print(r)
