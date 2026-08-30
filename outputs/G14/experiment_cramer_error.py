import math
from math import gcd
MAX=1000
# primes and Lambda
isprime=[True]*(MAX+1); isprime[0]=isprime[1]=False; ps=[]
for i in range(2,MAX+1):
    if isprime[i]:
        ps.append(i)
        for j in range(i*i,MAX+1,i): isprime[j]=False
Lam=[0.0]*(MAX+1)
for p in ps:
    x=p
    while x<=MAX:
        Lam[x]=math.log(p); x*=p

def choose_z(N):
    W=1; included=[]
    for p in ps:
        if W*p <= (N-1)//2:
            W*=p; included.append(p)
        else:
            break
    # z represented by primes included; return W/list
    return W,included

def calc(N):
    W,inc=choose_z(N)
    kappa=1.0
    for p in inc: kappa*=p/(p-1)
    def rp(n): return kappa if gcd(n,W)==1 else 0.0
    C=sum(rp(n)*rp(N-n) for n in range(1,N))
    R=sum(Lam[n]*Lam[N-n] for n in range(1,N))
    return W,inc[-1] if inc else None,C,R,R-C
pos=[]; neg=[]; zero=[]
for N in range(6,MAX+1,2):
    W,p,C,R,E=calc(N)
    (pos if E>1e-9 else neg if E<-1e-9 else zero).append((N,W,p,C,R,E))
print('tested',len(pos)+len(neg)+len(zero),'even N 6..',MAX)
print('Cramer exact error signs: +',len(pos),'-',len(neg),'0',len(zero))
print('first positive errors',pos[:5])
print('first negative errors',neg[:5])
print('largest negative relative C', sorted([(e/C,N,W,p,C,R,e) for N,W,p,C,R,e in neg], key=lambda x:x[0])[:8])
