import math


def sieve_all(n):
    isprime = bytearray(b'\x01')*(n+1)
    isprime[:2]=b'\x00\x00'
    primes=[]
    for p in range(2,n+1):
        if isprime[p]:
            primes.append(p)
            if p*p<=n:
                isprime[p*p:n+1:p]=b'\x00'*(((n-p*p)//p)+1)
    mu=[1]*(n+1); mu[0]=0
    phi=list(range(n+1))
    lam=[0.0]*(n+1)
    spf=[0]*(n+1)
    for p in primes:
        for j in range(p,n+1,p):
            if spf[j]==0: spf[j]=p
            mu[j]*=-1
            phi[j]=phi[j]//p*(p-1)
        pp=p
        lp=math.log(p)
        while pp<=n:
            lam[pp]=lp
            if pp>n//p: break
            pp*=p
        pp=p*p
        if pp<=n:
            for j in range(pp,n+1,pp): mu[j]=0
    return primes,mu,phi,lam


def singular_series(N,primes):
    C2=1.0
    for p in primes:
        if p==2: continue
        C2 *= 1.0-1.0/((p-1)*(p-1))
    s=2*C2
    x=N
    for p in primes:
        if p*p>x: break
        if x%p==0:
            if p>2:s*= (p-1)/(p-2)
            while x%p==0:x//=p
    if x>2:s*= (x-1)/(x-2)
    return s


def check(N):
    primes,mu,phi,L=sieve_all(N)
    alpha=math.sqrt(N)  # finite test: no log slack needed for algebra
    K=(N-1)/alpha
    # a_m = Lambda(N-m) mu(m), 1<=m<N
    a=[0.0]*N
    alog=[0.0]*N
    for m in range(1,N):
        a[m]=L[N-m]*mu[m]
        alog[m]=a[m]*math.log(m) if m>0 else 0.0
    suff=[0.0]*(N+1); sufflog=[0.0]*(N+1)
    for m in range(N-1,0,-1):
        suff[m]=suff[m+1]+a[m]
        sufflog[m]=sufflog[m+1]+alog[m]
    Cmu=suff[1]
    T_all=0.0; T_coprime=0.0
    M=0.0
    kmax=math.ceil(K)-1
    for k in range(1,kmax+1):
        # exact d>alpha and kd<N
        d0=math.floor(alpha)+1
        for d in range(d0,(N-1)//k+1):
            m=k*d
            term=mu[k]*L[N-m]*mu[m]*math.log(k/m)
            T_all += term
            if math.gcd(k,N)==1: T_coprime += term
        if math.gcd(k,N)==1:
            # m > alpha*k exactly => m >= floor(alpha*k)+1
            m0=math.floor(alpha*k)+1
            if m0<N:
                global_inner=math.log(k)*suff[m0]-sufflog[m0]
                M += mu[k]/phi[k]*global_inner
    S=singular_series(N,primes)
    noncop=T_all-T_coprime
    mean_err=M+S*Cmu
    return dict(N=N,alpha=alpha,K=K,T_all=T_all,T_coprime=T_coprime,noncop=noncop,M=M,Cmu=Cmu,S=S,mean_err=mean_err,mean_err_over_N=mean_err/N)

for N in [10000,20000,50000,100000,200000]:
    r=check(N)
    print(' '.join(f'{k}={v:.12g}' if isinstance(v,float) else f'{k}={v}' for k,v in r.items()))
