import math, random, time
from math import gcd

MAXN=20000

def sieve(n):
    spf=list(range(n+1)); spf[0]=0
    if n>=1: spf[1]=1
    for p in range(2,int(n**0.5)+1):
        if spf[p]==p:
            for j in range(p*p,n+1,p):
                if spf[j]==j: spf[j]=p
    mu=[0]*(n+1); mu[1]=1
    Lam=[0.0]*(n+1)
    phi=list(range(n+1))
    for p in range(2,n+1):
        if phi[p]==p:
            for j in range(p,n+1,p): phi[j]-=phi[j]//p
    for x in range(2,n+1):
        p=spf[x]; y=x//p
        mu[x]=0 if y%p==0 else -mu[y]
        t=x
        while t%p==0: t//=p
        if t==1: Lam[x]=math.log(p)
    return mu,Lam,phi

mu,Lam,phi=sieve(MAXN)

def etri(N,c=1.0):
    alpha=c*math.sqrt(N)
    K=int((N-1)/alpha)
    # exact progression triangular term over k, m=kr, r>alpha
    T=0.0
    for k in range(1,K+1):
        if mu[k]==0 or gcd(k,N)!=1: continue
        r0=math.floor(alpha)+1
        for r in range(r0,(N-1)//k+1):
            m=k*r
            if m>=N: break
            if mu[m] and Lam[N-m]:
                T += -mu[k]*mu[m]*Lam[N-m]*math.log(r)
    # mean term via prefix sums in k, exact x_m=ceil(m/alpha)-1
    A0=[0.0]*(K+1); A1=[0.0]*(K+1)
    s0=s1=0.0
    for k in range(1,K+1):
        if mu[k] and gcd(k,N)==1:
            s0 += mu[k]/phi[k]
            s1 += mu[k]*math.log(k)/phi[k]
        A0[k]=s0; A1[k]=s1
    M=0.0
    for m in range(1,N):
        if mu[m]==0 or Lam[N-m]==0: continue
        x=math.ceil(m/alpha)-1
        if x<1: continue
        if x>K: x=K
        J=A1[x]-math.log(m)*A0[x]
        M += Lam[N-m]*mu[m]*J
    return T-M,T,M,K,alpha

Ns=list(range(100,2502,10))
rng=random.Random(260828)
Ns += sorted(set(2*rng.randrange(1251,10000) for _ in range(220)))
for c in [0.75,1.0,1.25]:
    neg=[]; mn=None; t0=time.time()
    for N in Ns:
        E,T,M,K,a=etri(N,c)
        row=(E/N,N,E,T,M,K,a)
        if mn is None or row[0]<mn[0]: mn=row
        if E<0: neg.append(row)
    neg.sort()
    print(f'c={c} tested={len(Ns)} sec={time.time()-t0:.3f}')
    print('minimum=',mn)
    print('negative_count=',len(neg))
    print('most_negative=',neg[:20])
