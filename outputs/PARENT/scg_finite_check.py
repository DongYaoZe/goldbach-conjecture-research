import math
from math import gcd


def sieve(N):
    spf=list(range(N+1)); mu=[1]*(N+1); phi=list(range(N+1)); isprime=[True]*(N+1)
    if N>=0: isprime[0]=False
    if N>=1: isprime[1]=False
    primes=[]; mu[0]=0; phi[0]=0
    # linear sieve for mu, phi, primes, spf
    mu=[0]*(N+1); phi=[0]*(N+1); spf=[0]*(N+1); mu[1]=1; phi[1]=1
    for i in range(2,N+1):
        if spf[i]==0:
            spf[i]=i; primes.append(i); mu[i]=-1; phi[i]=i-1
        for p in primes:
            if p>spf[i] or i*p>N: break
            spf[i*p]=p
            if i%p==0:
                mu[i*p]=0; phi[i*p]=phi[i]*p
                break
            mu[i*p]=-mu[i]; phi[i*p]=phi[i]*(p-1)
    lam=[0.0]*(N+1)
    for p in primes:
        x=p
        lp=math.log(p)
        while x<=N:
            lam[x]=lp
            if x>N//p: break
            x*=p
    return primes,mu,phi,spf,lam


def squarefree_divisors(m, spf):
    fac=[]; x=m
    while x>1:
        p=spf[x]; fac.append(p); x//=p
        if x%p==0:
            return []
    ds=[1]
    for p in fac:
        ds += [d*p for d in ds]
    return ds


def one(N,L=2):
    primes,mu,phi,spf,lam=sieve(N)
    K=min(N-1, int(math.sqrt(N)*(math.log(N)**L)))
    alpha=(N-1)/K
    Cmu=0.0; Cmulog=0.0
    for n in range(1,N):
        if lam[n]==0: continue
        m=N-n
        Cmu += lam[n]*mu[m]
        if m>1 and mu[m]: Cmulog += lam[n]*mu[m]*math.log(m)
    E=0.0; S3=0.0; S4=0.0
    acoef=0.0; bcoef=0.0
    for k in range(1,K):
        if mu[k]==0 or gcd(k,N)!=1: continue
        Ak=Bk=0.0
        for m in range(k,N,k):
            n=N-m
            if n<=0: break
            if lam[n] and mu[m]:
                v=lam[n]*mu[m]
                Ak += v
                if m>1: Bk += v*math.log(m)
        dmu=Ak-Cmu/phi[k]
        dml=Bk-Cmulog/phi[k]
        E += mu[k]*(math.log(k)*dmu-dml)
        S3 += mu[k]*math.log(k)*Ak
        S4 += mu[k]*Bk
        acoef += mu[k]*math.log(k)/phi[k]
        bcoef += mu[k]/phi[k]
    # direct high-divisor squarefree piece
    S2dir=0.0
    for n in range(1,N):
        if lam[n]==0: continue
        m=N-n
        if mu[m]==0: continue
        ds=squarefree_divisors(m,spf)
        t=0.0
        for d in ds:
            if d>alpha:
                t += -mu[d]*math.log(d)
        S2dir += lam[n]*t
    identity=S3-S4
    reconstructed=Cmu*acoef-Cmulog*bcoef+E
    scale=N/(math.log(N)**2)
    return dict(N=N,K=K,alpha=alpha,Cmu=Cmu,Cmulog=Cmulog,E=E,E_over_N=E/N,E_over_Nlog2=E/scale,
                S2_direct=S2dir,S3_minus_S4=identity,identity_err=S2dir-identity,
                reconstructed_err=identity-reconstructed,acoef=acoef,bcoef=bcoef)

if __name__=='__main__':
    for N in (10000,50000,100000,200000):
        r=one(N,2)
        print(' '.join(f'{k}={v:.12g}' if isinstance(v,float) else f'{k}={v}' for k,v in r.items()))
