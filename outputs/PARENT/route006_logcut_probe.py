import math, random
from math import gcd

MAXN=16000

def sieve(n):
    spf=list(range(n+1)); spf[0]=0
    if n>=1: spf[1]=1
    for p in range(2,int(n**0.5)+1):
        if spf[p]==p:
            for j in range(p*p,n+1,p):
                if spf[j]==j: spf[j]=p
    mu=[0]*(n+1); mu[1]=1
    Lam=[0.0]*(n+1); phi=list(range(n+1))
    for p in range(2,n+1):
        if phi[p]==p:
            for j in range(p,n+1,p): phi[j]-=phi[j]//p
    for x in range(2,n+1):
        p=spf[x]; y=x//p
        mu[x]=0 if y%p==0 else -mu[y]
        t=x
        while t%p==0:t//=p
        if t==1:Lam[x]=math.log(p)
    return mu,Lam,phi
mu,Lam,phi=sieve(MAXN)

def etri(N,L):
    alpha=max(1.01,math.sqrt(N)/(math.log(N)**L))
    K=int((N-1)/alpha)
    # prefix model coefficients
    A0=[0.0]*(K+1);A1=[0.0]*(K+1);s0=s1=0.0
    for k in range(1,K+1):
        if mu[k] and gcd(k,N)==1:
            s0+=mu[k]/phi[k];s1+=mu[k]*math.log(k)/phi[k]
        A0[k]=s0;A1[k]=s1
    T=M=0.0
    # swap raw triangle by m, and mean simultaneously
    for m in range(1,N):
        n=N-m
        if not (mu[m] and Lam[n]):continue
        x=min(K,math.ceil(m/alpha)-1)
        if x<1:continue
        M += Lam[n]*mu[m]*(A1[x]-math.log(m)*A0[x])
        # raw divisor k<m/alpha, k|m
        # enumerate divisors only up to x
        r=int(math.isqrt(m))
        ds=[]
        for d in range(1,r+1):
            if m%d==0:
                ds.append(d)
                if d*d!=m:ds.append(m//d)
        for k in ds:
            if k<=x and mu[k] and gcd(k,N)==1:
                T += Lam[n]*mu[m]*mu[k]*math.log(k/m)
    return T-M,T,M,K,alpha

Ns=list(range(1000,5001,200))
rng=random.Random(260828)
Ns+=sorted(set(2*rng.randrange(2500,8000) for _ in range(70)))
for L in (0.5,1.0,1.5):
    rows=[]
    for N in Ns:
        E,T,M,K,a=etri(N,L)
        rows.append((E/N,N,E,K,a))
    rows.sort()
    neg=[r for r in rows if r[0]<0]
    print(f'L={L} count={len(rows)} negatives={len(neg)} min={rows[0]}')
    print('worst10=',neg[:10])
