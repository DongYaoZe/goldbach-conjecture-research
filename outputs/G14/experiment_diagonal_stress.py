import math
from math import gcd
MAXN=2500
mu=[0]*(MAXN+1); phi=[0]*(MAXN+1); lp=[0]*(MAXN+1); primes=[]
mu[1]=1; phi[1]=1
for i in range(2,MAXN+1):
    if lp[i]==0:
        lp[i]=i; primes.append(i); mu[i]=-1; phi[i]=i-1
    for p in primes:
        if p>lp[i] or i*p>MAXN: break
        lp[i*p]=p
        if i%p==0:
            mu[i*p]=0; phi[i*p]=phi[i]*p
        else:
            mu[i*p]=-mu[i]; phi[i*p]=phi[i]*(p-1)
Lam=[0.0]*(MAXN+1)
for p in primes:
    pk=p
    while pk<=MAXN:
        Lam[pk]=math.log(p); pk*=p

def c(q,n):
    g=gcd(q,n); t=q//g
    return mu[t]*(phi[q]//phi[t]) if mu[t]!=0 else 0

def coeffs(N):
    a=[0.0]*(N+1)
    for d in range(1,N+1):
        if mu[d]==0: continue
        v=-mu[d]*math.log(d)/d
        # add v to each divisor q of d
        q=1
        while q*q<=d:
            if d%q==0:
                a[q]+=v
                qq=d//q
                if qq!=q: a[qq]+=v
            q+=1
    return a

neg=[]; Epos=Eneg=0; maxrel=[]
for N in range(4,MAXN+1,2):
    a=coeffs(N)
    D=(N-1)*sum(a[q]*a[q]*c(q,N) for q in range(1,N+1))
    if D< -1e-9:
        neg.append((N,D)); print('NEG',N,D); break
    R=sum(Lam[n]*Lam[N-n] for n in range(1,N))
    E=R-D
    Epos += E>1e-9; Eneg += E<-1e-9
    maxrel.append((abs(E)/max(1.0,D),N,D,E,R))
print('range',MAXN,'first negative D',neg[:1])
print('E signs',Epos,Eneg)
print('largest |E|/D')
for row in sorted(maxrel,reverse=True)[:10]: print(row)
