import math
MAXP=500000
MAXN=200000

def primes_upto(n):
    sieve=bytearray(b'\x01')*(n+1); sieve[:2]=b'\x00\x00'
    for p in range(2,int(n**0.5)+1):
        if sieve[p]: sieve[p*p:n+1:p]=b'\x00'*(((n-p*p)//p)+1)
    return [i for i in range(2,n+1) if sieve[i]]
ps=primes_upto(MAXP)
C2=1.0; Aall=1.0
for p in ps:
    if p==2: continue
    C2*=1.0-1.0/(p-1)**2
    Aall*=1.0-1.0/(p*(p-1))
spf=list(range(MAXN+1))
for p in range(2,int(MAXN**0.5)+1):
    if spf[p]==p:
        for j in range(p*p,MAXN+1,p):
            if spf[j]==j: spf[j]=p

def distinct_pf(n):
    out=[]
    while n>1:
        p=spf[n]; out.append(p)
        while n%p==0:n//=p
    return out

def approx_F(n):
    S=2*C2; A=Aall
    for p in distinct_pf(n):
        if p==2: continue
        S*=(p-1)/(p-2)
        A/=1.0-1.0/(p*(p-1))
    return S*(1-A)
mn=(1e9,None,None)
for n in range(4,MAXN+1,2):
    F=approx_F(n); v=F*math.log(n)
    if v<mn[0]: mn=(v,n,F)
print('truncated prime-product scan <=',MAXN,'tail cutoff',MAXP)
print('min F*logN =',mn)
print('selected:')
for n in [6,30,210,2310,30030,510510 if 510510<=MAXN else 180180, 100000, 180180,200000]:
    if n<=MAXN and n%2==0:
        F=approx_F(n); print(n,F,F*math.log(n),distinct_pf(n))
# ideal primorial divisor sets, with N represented only by its log size
S=2*C2; A=Aall; logN=math.log(2)
print('primorial path: p, logN, F, F*logN')
for p in ps:
    if p==2: continue
    S*=(p-1)/(p-2); A/=1.0-1.0/(p*(p-1)); logN+=math.log(p)
    if p in [3,5,7,11,19,31,53,97,193,389,997,1999,4999]:
        F=S*(1-A); print(p,logN,F,F*logN)
    if p>5000: break
