import math
from math import gcd


def sieve(n):
    spf=list(range(n+1))
    if n>=1: spf[1]=1
    for p in range(2,int(n**0.5)+1):
        if spf[p]==p:
            for j in range(p*p,n+1,p):
                if spf[j]==j: spf[j]=p
    mu=[0]*(n+1); mu[1]=1
    lam=[0.0]*(n+1)
    for x in range(2,n+1):
        p=spf[x]; y=x//p
        if y%p==0: mu[x]=0
        else: mu[x]=-mu[y]
        # von Mangoldt: log p only for prime powers
        t=x
        while t%p==0: t//=p
        if t==1: lam[x]=math.log(p)
    return mu,lam

MAXN=200000
mu,Lambda=sieve(MAXN)
phi=list(range(MAXN+1))
for p in range(2,MAXN+1):
    if phi[p]==p:
        for j in range(p,MAXN+1,p): phi[j]-=phi[j]//p


def esc(N,K):
    Cmu=0.0; Cmlog=0.0
    for m in range(1,N):
        n=N-m
        if Lambda[n] and mu[m]:
            x=Lambda[n]*mu[m]
            Cmu += x
            if m>1: Cmlog += x*math.log(m)
    # progression terms: k|m. Loop over multiples, costing O(N log K).
    A_mu=[0.0]*(K+1); A_mlog=[0.0]*(K+1)
    for k in range(1,K+1):
        if mu[k]==0 or gcd(k,N)!=1: continue
        s=0.0; sl=0.0
        for m in range(k,N,k):
            n=N-m
            if Lambda[n] and mu[m]:
                x=Lambda[n]*mu[m]
                s += x
                if m>1: sl += x*math.log(m)
        A_mu[k]=s; A_mlog[k]=sl
    terms=[]
    total=0.0
    for k in range(1,K+1):
        if mu[k]==0 or gcd(k,N)!=1: continue
        dmu=A_mu[k]-Cmu/phi[k]
        dml=A_mlog[k]-Cmlog/phi[k]
        t=mu[k]*(math.log(k)*dmu-dml)
        total+=t
        terms.append((k,t))
    return total,terms,Cmu,Cmlog

for N in [10000,30000,50000,100000,200000]:
    print(f'=== N={N} ===')
    for c in [0.5,1.0,2.0,4.0]:
        K=min(N-1,max(2,int(c*math.sqrt(N))))
        E,terms,Cmu,Cmlog=esc(N,K)
        # geometric dyadic bins [1,2),[2,4),...
        bins=[]; a=1
        while a<=K:
            b=min(K+1,2*a)
            s=sum(t for k,t in terms if a<=k<b)
            bins.append((a,b-1,s))
            a*=2
        neg=sum(-s for _,_,s in bins if s<0)
        pos=sum(s for _,_,s in bins if s>0)
        print(f'K={K} c={c} E={E:.9g} E/N={E/N:.6g} neg_bins={neg/N:.6g} pos_bins={pos/N:.6g}')
        print(' bins:', ' '.join(f'[{a},{b}]:{s/N:+.4g}' for a,b,s in bins))
