from math import log


def mobius_sieve(n):
    mu=[0]*(n+1); mu[1]=1; primes=[]; iscomp=[False]*(n+1)
    for i in range(2,n+1):
        if not iscomp[i]: primes.append(i); mu[i]=-1
        for p in primes:
            if i*p>n: break
            iscomp[i*p]=True
            if i%p==0:
                mu[i*p]=0; break
            mu[i*p]=-mu[i]
    return mu


def von_mangoldt(n):
    if n<=1: return 0.0
    x=n; p=None
    d=2
    while d*d<=x:
        if x%d==0:
            p=d
            while x%d==0: x//=d
            return log(d) if x==1 else 0.0
        d+=1
    return log(n)  # prime


def divisors(n):
    return [d for d in range(1,n+1) if n%d==0]


def M(mu,R,n):
    return sum(mu[d] for d in divisors(n) if d<=R)


def Q_direct(mu,R,n):
    return sum(mu[a]*log(n/a) for a in divisors(n) if a>R)


def Q_boundary(mu,R,n):
    return -sum(M(mu,R,m)*von_mangoldt(n//m)
                for m in divisors(n) if m>1)


def H_direct(mu,R,N,S=None):
    total=0.0
    for a in range(R+1,N+1):
        if mu[a]==0: continue
        for b in range(1,N//a+1):
            x=a*b
            if x>=N: break
            for c in range(R+1,(N-x)+1):
                if mu[c]==0: continue
                rem=N-x
                if rem%c: continue
                d=rem//c
                if d<1: continue
                g=(S if (S is not None and d==1) else log(d))
                total += mu[a]*mu[c]*log(b)*g
    return total


def H_grouped(mu,R,N,S=None):
    q=[0.0]*(N+1)
    for n in range(1,N+1): q[n]=Q_direct(mu,R,n)
    total=0.0
    for x in range(1,N):
        y=N-x
        qg=q[y]
        if S is not None and y>R:
            qg += S*mu[y]
        total += q[x]*qg
    return total


def prime_list(n):
    out=[]
    for x in range(2,n+1):
        if von_mangoldt(x)==log(x): out.append(x)
    return out


def check():
    MAX=180
    mu=mobius_sieve(MAX)
    tol=2e-10
    for R in [1,2,3,5,7,11,17]:
        for n in range(1,MAX+1):
            q1=Q_direct(mu,R,n)
            q2=von_mangoldt(n)-sum(M(mu,R,m)*von_mangoldt(n//m) for m in divisors(n))
            q3=Q_boundary(mu,R,n)
            assert abs(q1-q2)<tol,(R,n,q1,q2)
            assert abs(q1-q3)<tol,(R,n,q1,q3)
            if 1<n<=R:
                assert M(mu,R,n)==0,(R,n,M(mu,R,n))
        # giant-prime collar
        for p in prime_list(MAX):
            if p<=R: continue
            for m in range(2,R+1):
                if p*m>MAX or m%p==0: continue
                assert abs(Q_direct(mu,R,p*m)+von_mangoldt(m))<tol,(R,p,m,Q_direct(mu,R,p*m),von_mangoldt(m))
            k=2
            while p**k<=MAX:
                assert abs(Q_direct(mu,R,p**k)+(k-1)*log(p))<tol,(R,p,k,Q_direct(mu,R,p**k))
                k+=1
    for R in [1,2,3,5]:
        for N in [24,30,36,42,50,60,72]:
            h0=H_direct(mu,R,N,S=None)
            hg=H_grouped(mu,R,N,S=None)
            assert abs(h0-hg)<1e-9*max(1,abs(h0),abs(hg)),(R,N,h0,hg)
            S=2.375
            h1=H_direct(mu,R,N,S=S)
            h2=H_grouped(mu,R,N,S=S)
            assert abs(h1-h2)<1e-9*max(1,abs(h1),abs(h2)),(R,N,h1,h2)
    print('route102 truncated mu-log / high-high identities: PASS')

if __name__=='__main__':
    check()
