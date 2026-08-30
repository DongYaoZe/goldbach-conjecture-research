from math import log
from statistics import mean
import json, time

X=200_000
C2=0.660161815846869573927812110014555778432623360284
isprime=bytearray(b'\x01')*(X+1); isprime[0:2]=b'\x00\x00'
for p in range(2,int(X**0.5)+1):
    if isprime[p]:
        s=p*p; isprime[s:X+1:p]=b'\x00'*(((X-s)//p)+1)
primes=[i for i in range(2,X+1) if isprime[i]]
def pack(pos):
    b=bytearray((X+8)//8)
    for k in pos: b[k>>3]|=1<<(k&7)
    return int.from_bytes(b,'little')
B=pack(primes); Brev=pack([X-p for p in primes])
spf=list(range(X+1))
for p in range(2,int(X**0.5)+1):
    if spf[p]==p:
        for m in range(p*p,X+1,p):
            if spf[m]==m: spf[m]=p
def fac(n):
    out=[]
    while n>1:
        p=spf[n]; out.append(p)
        while n%p==0:n//=p
    return [p for p in out if p>2]
def F(n):
    z=1.0
    for p in fac(n):z*=(p-1)/(p-2)
    return z

def density2(x): return 1.0/(log(x)**2)
I2=0.0
rows=[]
t0=time.time()
for n in range(4,X+1,2):
    # Composite Simpson on [2,n], exact grid step 1 grouped in pairs.
    I2 += (density2(n-2)+4*density2(n-1)+density2(n))/3.0
    r=(B & (Brev>>(X-n))).bit_count()
    f=F(n)
    hs=2*C2*f*n/(log(n)**2)
    hi=2*C2*f*I2
    rows.append((n,r,f,r/hs,r/hi,I2))

cutoffs=[100,1000,5000,10000,50000,100000,150000]
mins=[]
for c in cutoffs:
    vals=[x for x in rows if x[0]>=c]
    ms=min(vals,key=lambda x:x[3]); mi=min(vals,key=lambda x:x[4])
    mins.append({'cutoff':c,
                 'simple_min':{'n':ms[0],'R':ms[1],'F':ms[2],'ratio':ms[3],'odd_factors':fac(ms[0])},
                 'integral_min':{'n':mi[0],'R':mi[1],'F':mi[2],'ratio':mi[4],'odd_factors':fac(mi[0])}})
bins=[]
for lo in range(10_000,X,10_000):
    hi=min(X,lo+9999); vals=[x for x in rows if lo<=x[0]<=hi]
    m=min(vals,key=lambda x:x[4])
    bins.append({'lo':lo,'hi':hi,'min_n':m[0],'min_integral_ratio':m[4],
                 'mean_simple_ratio':mean(x[3] for x in vals),
                 'mean_integral_ratio':mean(x[4] for x in vals)})
selected=[]
for n in [1000,5000,10000,13892,50000,100000,144128,200000]:
    x=rows[(n-4)//2]
    selected.append({'n':n,'R':x[1],'F':x[2],'simple_ratio':x[3],'integral_ratio':x[4],
                     'I2_over_nlog2':x[5]/(n/(log(n)**2))})
out={'X':X,'method':'exact R(N) as in experiment_goldbach.py; finite-size predictor replaces N/log^2 N by I2(N)=integral_2^N dx/log^2 x, I2 computed by composite Simpson step 1','elapsed_seconds':time.time()-t0,'minima':mins,'bins':bins,'selected':selected}
with open('finite_correction.json','w',encoding='utf-8') as f: json.dump(out,f,indent=2)
print(json.dumps(out,indent=2))
