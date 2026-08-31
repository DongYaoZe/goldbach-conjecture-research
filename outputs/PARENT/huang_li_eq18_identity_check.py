import math


def linear_sieve(N):
    mu=[0]*(N+1); spf=[0]*(N+1); lam=[0.0]*(N+1); primes=[]
    mu[1]=1
    for i in range(2,N+1):
        if spf[i]==0:
            spf[i]=i; primes.append(i); mu[i]=-1
        for p in primes:
            if i*p>N: break
            spf[i*p]=p
            if i%p==0:
                mu[i*p]=0
                break
            mu[i*p]=-mu[i]
    for p in primes:
        lp=math.log(p); x=p
        while x<=N:
            lam[x]=lp
            if x>N//p: break
            x*=p
    return mu,spf,lam


def divisors_squarefree(m, spf):
    # caller uses only squarefree m
    ps=[]; x=m
    while x>1:
        p=spf[x]; ps.append(p); x//=p
    ds=[1]
    for p in ps:
        ds += [d*p for d in ds]
    return ds


def check(N, alpha):
    mu,spf,lam=linear_sieve(N)
    K=(N-1)/alpha
    S2=0.0
    Tri=0.0
    Rect=0.0
    LowPartial=0.0
    LowFull=0.0
    for n in range(1,N):
        if lam[n]==0.0: continue
        m=N-n
        if mu[m]==0: continue
        ds=divisors_squarefree(m,spf)
        # original S1/S2 in d-coordinate
        for d in ds:
            term=lam[n]*mu[d]*(-math.log(d))
            if d>alpha:
                S2 += term
            else:
                LowFull += term
                k=m//d
                if k<K:
                    LowPartial += term
        # transformed k-coordinate
        for k in ds:
            if not (k<K): continue
            term=lam[n]*mu[m]*mu[k]*math.log(k/m)
            Rect += term
            if k < m/alpha:  # equivalent to n < N-alpha*k
                Tri += term
    return {
        'N':N,'alpha':alpha,'K':K,
        'S2':S2,'Tri':Tri,'Rect':Rect,
        'Tri_minus_S2':Tri-S2,
        'Rect_minus_S2':Rect-S2,
        'LowPartial':LowPartial,
        'Rect_minus_Tri':Rect-Tri,
        'wedge_minus_LowPartial':(Rect-Tri)-LowPartial,
        'LowFull':LowFull,
    }

if __name__=='__main__':
    for N in (10000,50000,100000,200000):
        for alpha in (2.0,3.0,5.0,10.0,math.sqrt(N)/10):
            if alpha<1 or alpha>=N: continue
            r=check(N,alpha)
            print(' '.join(f'{k}={v:.12g}' if isinstance(v,float) else f'{k}={v}' for k,v in r.items()))
