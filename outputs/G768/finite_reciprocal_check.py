import math
from math import gcd, log, pi, cos, sin


def mobius_sieve(n):
    mu=[1]*(n+1); prime=[True]*(n+1); mu[0]=0
    primes=[]; is_comp=[False]*(n+1); mu[1]=1
    for i in range(2,n+1):
        if not is_comp[i]:
            primes.append(i); mu[i]=-1
        for p in primes:
            if i*p>n: break
            is_comp[i*p]=True
            if i%p==0:
                mu[i*p]=0; break
            mu[i*p]=-mu[i]
    return mu

def von_mangoldt(m):
    if m<2: return 0.0
    x=m; p=None
    d=2
    while d*d<=x:
        if x%d==0:
            p=d
            while x%d==0: x//=d
            break
        d+=1
    if p is None:
        return log(m)
    if x!=1:
        return 0.0
    return log(p)

def incidence(N,d,e):
    return sum(1 for n in range(1,N) if n%d==0 and (N-n)%e==0)

def invmod(a,m):
    return pow(a,-1,m)

def phase(theta):
    return complex(cos(2*pi*theta), sin(2*pi*theta))

for N in [30,60,100,120]:
    mu=mobius_sieve(N)
    R=sum(von_mangoldt(n)*von_mangoldt(N-n) for n in range(1,N))
    Z=0.0; D=0.0; descent=0.0
    for d in range(1,N):
        if mu[d]==0: continue
        for e in range(1,N):
            if mu[e]==0: continue
            g=gcd(d,e)
            if N%g: continue
            w=mu[d]*mu[e]*log(d)*log(e)
            q=d//g*e
            c=incidence(N,d,e)
            Z += w*N/q
            D += w*(c-N/q)
            a=d//g; b=e//g; M=N//g
            if gcd(a,b)!=1 or gcd(a*b,g)!=1:
                raise AssertionError('bad descent support')
            descent += mu[a]*mu[b]*log(g*a)*log(g*b)*sum(1 for x in range(1,M) if x%a==0 and (M-x)%b==0)
    print(f'N={N} R={R:.12f} Z={Z:.12f} D={D:.12f} Z+D={Z+D:.12f} descent={descent:.12f} err={abs(R-Z-D):.3e}')
    if abs(R-(Z+D))>1e-8 or abs(R-descent)>1e-8:
        raise AssertionError('exact identity failed numerically')


# Exact differential-operator identity behind the truncation lemma, checked at X=Y=N-1/2.
for N in [30,60,100,120]:
    mu=mobius_sieve(N)
    X=N-0.5; u=log(X); v=u
    K=Ku=Kv=Kuv=Q=0.0
    for d in range(1,N):
        if mu[d]==0: continue
        for e in range(1,N):
            if mu[e]==0 or N%gcd(d,e): continue
            c=mu[d]*mu[e]/(d*e//gcd(d,e))
            ld=u-log(d); le=v-log(e)
            K += c*ld*le
            Ku += c*le
            Kv += c*ld
            Kuv += c
            Q += c*log(d)*log(e)
    op=u*v*Kuv-u*Ku-v*Kv+K
    if abs(op-Q)>1e-9:
        raise AssertionError(('kernel operator',N,op,Q))
    print(f'N={N} KERNEL_OPERATOR_ERR={abs(op-Q):.3e}')
# Reciprocity audit over many finite tuples.
checks=0
for M in [17,30,61,100]:
    for a in range(2,16):
        for b in range(2,17):
            if gcd(a,b)!=1: continue
            ia=invmod(a,b); ib=invmod(b,a)
            for h in range(1,min(b,7)):
                lhs=phase(-h*M*ia/b)
                rhs=phase(h*M*ib/a - h*M/(a*b))
                if abs(lhs-rhs)>1e-9:
                    raise AssertionError((M,a,b,h,lhs,rhs))
                checks+=1
print(f'RECIPROCITY_CHECKS={checks} PASS')
print('G768_FINITE_DIAGNOSTIC=PASS')

