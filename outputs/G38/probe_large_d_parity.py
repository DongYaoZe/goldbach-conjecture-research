import math, json

MAXN=500000

def sieve(n):
    spf=list(range(n+1)); spf[0]=0
    if n>=1: spf[1]=1
    for p in range(2,int(n**0.5)+1):
        if spf[p]==p:
            for j in range(p*p,n+1,p):
                if spf[j]==j: spf[j]=p
    mu=[0]*(n+1); mu[1]=1
    omega=[0]*(n+1)
    Lam=[0.0]*(n+1)
    for x in range(2,n+1):
        p=spf[x]; y=x//p
        if y%p==0:
            mu[x]=0
            omega[x]=omega[y]
        else:
            mu[x]=-mu[y]
            omega[x]=omega[y]+1
        t=x
        while t%p==0: t//=p
        if t==1: Lam[x]=math.log(p)
    return mu,omega,Lam

mu,omega,Lam=sieve(MAXN)

def one(N):
    by_omega={}
    signed=absolute=negative=positive=0.0
    # Exact d>N/2 => k=1 only in the high-divisor form.
    for d in range(N//2+1,N):
        if mu[d]==0 or Lam[N-d]==0: continue
        term=-mu[d]*math.log(d)*Lam[N-d]
        r=omega[d]
        by_omega[r]=by_omega.get(r,0.0)+term
        signed += term
        absolute += abs(term)
        if term<0: negative += term
        else: positive += term
    return {
        'N':N,
        'large_d_signed':signed,
        'large_d_over_N':signed/N,
        'large_d_absolute':absolute,
        'cancellation_ratio':signed/absolute if absolute else None,
        'dangerous_mu_plus_negative':negative,
        'dangerous_mu_plus_over_N':negative/N,
        'discarded_mu_minus_positive':positive,
        'discarded_mu_minus_over_N':positive/N,
        'by_omega':{str(k):v for k,v in sorted(by_omega.items())},
        'by_omega_over_N':{str(k):v/N for k,v in sorted(by_omega.items())},
    }

rows=[one(N) for N in [100000,100002,131072,200000,262144,300000,400000,500000]]
print(json.dumps(rows,indent=2))
