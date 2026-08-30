from math import gcd, log


def mobius_upto(n):
    mu=[1]*(n+1)
    prime=[True]*(n+1)
    primes=[]
    mu[0]=0
    lp=[0]*(n+1)
    mu[1]=1
    for i in range(2,n+1):
        if lp[i]==0:
            lp[i]=i; primes.append(i); mu[i]=-1
        for p in primes:
            if p>lp[i] or i*p>n: break
            lp[i*p]=p
            if p==lp[i]: mu[i*p]=0
            else: mu[i*p]=-mu[i]
    return mu


def divisors(n):
    ds=[]
    d=1
    while d*d<=n:
        if n%d==0:
            ds.append(d)
            if d*d!=n: ds.append(n//d)
        d+=1
    return ds


def r3_direct(N,Q,mu):
    s=0.0
    for n in range(1,N):
        h1=sum(mu[d]*log(d) for d in divisors(n) if d>Q)
        h2=sum(mu[d]*log(d) for d in divisors(N-n) if d>Q and gcd(d,N)==1)
        s+=h1*h2
    return s


def r3_quad(N,Q,mu):
    s=0.0
    bad_local=[]
    count=0
    for d1 in range(Q+1,N):
        if mu[d1]==0: continue
        for d2 in range(Q+1,N):
            if mu[d2]==0 or gcd(d2,N)!=1: continue
            # d1*m1+d2*m2=N with m1,m2>=1
            for m1 in range(1,(N-d2)//d1+1):
                rem=N-d1*m1
                if rem<=0: break
                if rem%d2==0:
                    m2=rem//d2
                    if m2>=1:
                        count+=1
                        if gcd(d1,d2)!=1 or gcd(d2,m1)!=1:
                            bad_local.append((d1,d2,m1,m2))
                        s += mu[d1]*mu[d2]*log(d1)*log(d2)
    return s,count,bad_local


if __name__=='__main__':
    for N,Q in [(200,7),(500,13),(1000,20)]:
        mu=mobius_upto(N)
        a=r3_direct(N,Q,mu)
        b,c,bad=r3_quad(N,Q,mu)
        print(f'N={N} Q={Q} direct={a:.12f} quadruple={b:.12f} diff={a-b:.3e} solutions={c} bad_local={len(bad)}')
