import math
from math import gcd
M=300
mu=[0]*(M+1); phi=[0]*(M+1); lp=[0]*(M+1); primes=[]; mu[1]=1; phi[1]=1
for i in range(2,M+1):
    if lp[i]==0:
        lp[i]=i; primes.append(i); mu[i]=-1; phi[i]=i-1
    for p in primes:
        if p>lp[i] or i*p>M: break
        lp[i*p]=p
        if i%p==0: mu[i*p]=0; phi[i*p]=phi[i]*p
        else: mu[i*p]=-mu[i]; phi[i*p]=phi[i]*(p-1)
def c(q,n):
    g=gcd(q,n); t=q//g
    return mu[t]*(phi[q]//phi[t]) if mu[t]!=0 else 0
for R in range(2,61):
    for n in range(1,201):
        v=sum(mu[q]*c(q,n)/phi[q] for q in range(1,R+1))
        if v < -1e-12:
            print('first negative magnitude-truncated Lambda_R:', 'R=',R,'n=',n,'value=',v)
            raise SystemExit
print('none found')
