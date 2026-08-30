import math


def mobius_sieve(N):
    primes=[]; lp=[0]*(N+1); mu=[0]*(N+1); mu[1]=1
    for i in range(2,N+1):
        if lp[i]==0:
            lp[i]=i; primes.append(i); mu[i]=-1
        for p in primes:
            if p>lp[i] or i*p>N: break
            lp[i*p]=p
            mu[i*p]=0 if p==lp[i] else -mu[i]
    return mu,primes

def conv(a,b,N):
    c=[0]*(N+1)
    for d in range(1,N+1):
        ad=a[d]
        if ad==0: continue
        for k in range(1,N//d+1):
            bk=b[k]
            if bk: c[d*k]+=ad*bk
    return c

def vp_array(p,N):
    a=[0]*(N+1)
    for n in range(1,N+1):
        x=n
        while x%p==0:
            a[n]+=1; x//=p
    return a

def exact_probe(K,x):
    N=2*x
    mu,primes=mobius_sieve(N)
    U=2*(x**(1/K))
    M=[0]*(N+1)
    for n in range(1,N+1):
        if n<=U+1e-12: M[n]=mu[n]
    ident=[0]*(N+1); ident[1]=1
    one=[0]+[1]*N
    Mpows=[]; cur=ident
    for j in range(1,K+1):
        cur=conv(cur,M,N); Mpows.append(cur)
    failures=[]
    for p in primes:
        B=vp_array(p,N)
        rhs=[0]*(N+1)
        for j in range(1,K+1):
            inner=conv(Mpows[j-1],B,N)
            coeff=(-1)**(j-1)*math.comb(K,j)
            for n in range(1,N+1): rhs[n]+=coeff*inner[n]
            B=conv(B,one,N)
        # Lambda coefficient of log p is 1 exactly on powers of p.
        powers=set(); v=p
        while v<=N:
            powers.add(v)
            if v>N//p: break
            v*=p
        for n in range(2,N+1):
            exp=1 if n in powers else 0
            if rhs[n]!=exp:
                failures.append((p,n,rhs[n],exp))
                if len(failures)>=10: break
        if failures: break
    print('K',K,'x',x,'floor(U)',math.floor(U),'exact failures',len(failures),failures[:10])

for K,x in [(1,50),(2,50),(5,80),(9,80),(26,100)]:
    exact_probe(K,x)
print('Exact integer coefficient check: log(n1) expanded in the independent basis {log p}.')
