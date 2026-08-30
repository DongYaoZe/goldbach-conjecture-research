from math import log
import json,time
X=500_000
C2=0.660161815846869573927812110014555778432623360284
isprime=bytearray(b'\x01')*(X+1); isprime[0:2]=b'\x00\x00'
for p in range(2,int(X**0.5)+1):
    if isprime[p]:
        s=p*p; isprime[s:X+1:p]=b'\x00'*(((X-s)//p)+1)
primes=[i for i in range(2,X+1) if isprime[i]]
def pack(pos):
    b=bytearray((X+8)//8)
    for k in pos:b[k>>3]|=1<<(k&7)
    return int.from_bytes(b,'little')
B=pack(primes); Br=pack([X-p for p in primes])
spf=list(range(X+1))
for p in range(2,int(X**0.5)+1):
    if spf[p]==p:
        for m in range(p*p,X+1,p):
            if spf[m]==m:spf[m]=p
def factors(n):
    out=[]
    while n>1:
        p=spf[n]
        if p>2:out.append(p)
        while n%p==0:n//=p
    return out
def factorF(n):
    z=1.0
    for p in factors(n):z*=(p-1)/(p-2)
    return z
cutoffs=[10_000,50_000,100_000,200_000,300_000,400_000]
best={c:(1e9,None) for c in cutoffs}
first_below={1.08:None,1.10:None,1.11:None}
binbest={}
t0=time.time()
for n in range(4,X+1,2):
    r=(B & (Br>>(X-n))).bit_count()
    f=factorF(n)
    rho=r/(2*C2*f*n/(log(n)**2))
    for c in cutoffs:
        if n>=c and rho<best[c][0]:best[c]=(rho,(n,r,f,factors(n)))
    if n>=10_000:
        for threshold in first_below:
            if first_below[threshold] is None and rho<threshold:
                first_below[threshold]=(n,r,rho,f,factors(n))
        lo=(n//10_000)*10_000
        cur=binbest.get(lo)
        if cur is None or rho<cur[0]:binbest[lo]=(rho,n,r,f,factors(n))
# direct cross-check selected points
def direct(n):return sum(1 for p in range(2,n+1) if isprime[p] and isprime[n-p])
checks=[]
for n in [200000,250000,333332,400000,499998,500000]:
    r=(B & (Br>>(X-n))).bit_count(); d=direct(n); checks.append((n,r,d,r==d)); assert r==d
out={'X':X,'prime_count':len(primes),'elapsed_seconds':time.time()-t0,'minima':{},'first_below':first_below,'checks':checks,'binbest_after_200k':[]}
for c,(rho,data) in best.items():
    n,r,f,fs=data; out['minima'][str(c)]={'n':n,'R':r,'F':f,'ratio':rho,'odd_factors':fs}
for lo in sorted(binbest):
    if lo>=200_000:
        rho,n,r,f,fs=binbest[lo]; out['binbest_after_200k'].append({'lo':lo,'hi':min(X,lo+9999),'n':n,'R':r,'F':f,'ratio':rho,'odd_factors':fs})
with open('scan_500k.json','w',encoding='utf-8') as f:json.dump(out,f,indent=2)
print(json.dumps(out,indent=2))
