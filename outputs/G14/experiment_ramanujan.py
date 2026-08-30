import math
from math import gcd, log


def sieve_mu_phi(n):
    mu=[1]*(n+1); phi=list(range(n+1)); isprime=[True]*(n+1)
    mu=[0]*(n+1); mu[1]=1
    primes=[]; lp=[0]*(n+1)
    phi[1]=1
    for i in range(2,n+1):
        if lp[i]==0:
            lp[i]=i; primes.append(i); mu[i]=-1; phi[i]=i-1
        for p in primes:
            if p>lp[i] or i*p>n: break
            lp[i*p]=p
            if i%p==0:
                mu[i*p]=0; phi[i*p]=phi[i]*p
            else:
                mu[i*p]=-mu[i]; phi[i*p]=phi[i]*(p-1)
    return mu,phi,primes

MAXN=1000
mu,phi,primes=sieve_mu_phi(MAXN)

def ramanujan_c(q,n):
    g=gcd(q,n)
    s=0
    for d in range(1,g+1):
        if g%d==0 and q%d<=MAXN:
            s += d*mu[q//d]
    return s

def lambda_v(n):
    # exact from divisor identity
    return -sum(mu[d]*math.log(d) for d in range(1,n+1) if n%d==0)

def coeffs_A(N):
    a=[0.0]*(N+1)
    for q in range(1,N+1):
        s=0.0
        for d in range(q,N+1,q):
            s += mu[d]*math.log(d)/d
        a[q]=-s
    return a

def weighted_r2(N):
    return sum(lambda_v(n)*lambda_v(N-n) for n in range(1,N))

def diagonal_D(N,a):
    return (N-1)*sum(a[q]*a[q]*ramanujan_c(q,N) for q in range(1,N+1))

def singular_series_product(N):
    if N%2: return 0.0
    C=1.0
    for p in primes:
        if p<3: continue
        C*=1.0-1.0/((p-1)*(p-1))
    # finite prime approximation enough for comparisons up to MAXN
    S=2*C
    x=N
    for p in primes:
        if p>MAXN: break
        if p>2 and N%p==0:
            S*= (p-1)/(p-2)
    return S

rows=[]
negD=[]; signs={'Epos':0,'Eneg':0,'Ezero':0}
worst=[]
for N in range(4,301,2):
    a=coeffs_A(N)
    R=weighted_r2(N)
    D=diagonal_D(N,a)
    E=R-D
    if D<0: negD.append((N,D,R,E))
    if E>1e-9: signs['Epos']+=1
    elif E<-1e-9: signs['Eneg']+=1
    else: signs['Ezero']+=1
    ratio=abs(E)/(N*singular_series_product(N)) if singular_series_product(N)>0 else float('inf')
    worst.append((ratio,N,R,D,E))

print('tested even N=4..300')
print('negative diagonal count',len(negD),'first',negD[:10])
print('offdiagonal signs',signs)
for x in sorted(worst,reverse=True)[:12]:
    print('ratio|E|/(N*Sapprox)=%.4g N=%d R=%.6g D=%.6g E=%.6g'%x)

# truncated classical singular series partial q sums S_Q(N): search for negatives
neg=[]
for N in range(4,501,2):
    s=0.0
    for q in range(1,501):
        if mu[q]!=0:
            s += (mu[q]*mu[q])*ramanujan_c(q,N)/(phi[q]*phi[q])
        if q in (2,3,4,5,10,20,50,100,200,500) and s<0:
            neg.append((N,q,s))
print('negative ordinary q-partial samples',len(neg),'first',neg[:20])
