import math
from math import gcd

def sieve(n):
    spf=list(range(n+1)); spf[0]=0
    if n>=1: spf[1]=1
    for p in range(2,int(n**0.5)+1):
        if spf[p]==p:
            for j in range(p*p,n+1,p):
                if spf[j]==j: spf[j]=p
    mu=[0]*(n+1); mu[1]=1; Lam=[0.0]*(n+1)
    for x in range(2,n+1):
        p=spf[x]; y=x//p
        mu[x]=0 if y%p==0 else -mu[y]
        t=x
        while t%p==0: t//=p
        if t==1: Lam[x]=math.log(p)
    return mu,Lam

MAXN=500
mu,Lam=sieve(MAXN)

def divisors_sqfree(d):
    return [g for g in range(1,d+1) if d%g==0 and mu[g]!=0]

def original(N,d):
    return sum((1.0 if mu[d*k]!=0 else 0.0)*Lam[N-d*k] for k in range(1,(N-1)//d+1))

def expanded(N,d):
    s=0.0
    for g in divisors_sqfree(d):
        mg=mu[g]
        for c in range(1,int(math.sqrt(N))+1):
            if mu[c]==0 or gcd(c,d)!=1: continue
            q=d*g*c*c
            if q>=N: break
            inner=sum(Lam[N-q*l] for l in range(1,(N-1)//q+1))
            s += mg*mu[c]*inner
    return s

mx=0.0; bad=[]; tested=0
for N in [60,84,90,120,180,210,300,420]:
    for d in range(2,N):
        if mu[d]==0: continue
        a=original(N,d); b=expanded(N,d); err=abs(a-b); tested+=1; mx=max(mx,err)
        if err>1e-10: bad.append((N,d,a,b,err))
print('tested',tested,'max_abs_err',mx,'bad',len(bad))
for row in bad[:20]: print(row)
