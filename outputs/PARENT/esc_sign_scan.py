import math, random, time
from math import gcd

MAXN=60000

def sieve(n):
    spf=list(range(n+1)); spf[0]=0
    if n>=1: spf[1]=1
    for p in range(2,int(n**0.5)+1):
        if spf[p]==p:
            for j in range(p*p,n+1,p):
                if spf[j]==j: spf[j]=p
    mu=[0]*(n+1); mu[1]=1
    Lam=[0.0]*(n+1)
    for x in range(2,n+1):
        p=spf[x]; y=x//p
        mu[x]=0 if y%p==0 else -mu[y]
        t=x
        while t%p==0: t//=p
        if t==1: Lam[x]=math.log(p)
    phi=list(range(n+1))
    for p in range(2,n+1):
        if phi[p]==p:
            for j in range(p,n+1,p): phi[j]-=phi[j]//p
    return mu,Lam,phi

mu,Lam,phi=sieve(MAXN)

def esc(N,c=1.0):
    K=max(2,min(N-1,int(c*math.sqrt(N))))
    Cmu=0.0; Cml=0.0
    vals=[0.0]*N; valsl=[0.0]*N
    for m in range(1,N):
        if mu[m] and Lam[N-m]:
            x=Lam[N-m]*mu[m]
            vals[m]=x
            valsl[m]=x*(math.log(m) if m>1 else 0.0)
            Cmu+=x; Cml+=valsl[m]
    E=0.0
    for k in range(1,K+1):
        if mu[k]==0 or gcd(k,N)!=1: continue
        am=0.0; aml=0.0
        for m in range(k,N,k):
            am+=vals[m]; aml+=valsl[m]
        E += mu[k]*(math.log(k)*(am-Cmu/phi[k])-(aml-Cml/phi[k]))
    return E,K

# dense small range + deterministic random larger targets
Ns=list(range(100,5002,2))
rng=random.Random(260828)
Ns += sorted(set(2*rng.randrange(2501,30000) for _ in range(800)))
for c in (1.0,2.0):
    t=time.time(); negatives=[]; minimum=None
    for i,N in enumerate(Ns):
        E,K=esc(N,c)
        r=E/N
        if minimum is None or r<minimum[0]: minimum=(r,N,E,K)
        if E<0: negatives.append((r,N,E,K))
    negatives.sort()
    print(f'c={c} tested={len(Ns)} seconds={time.time()-t:.3f}')
    print('minimum E/N:', minimum)
    print('negative count:',len(negatives))
    print('most negative:', negatives[:20])
