from math import isqrt, log
N=1_000_000
M=N
spf=list(range(M+1))
for i in range(2,isqrt(M)+1):
    if spf[i]==i:
        for j in range(i*i,M+1,i):
            if spf[j]==j: spf[j]=i
primes=[i for i in range(2,N) if spf[i]==i]

def fac_stats(n):
    Om=0; least=n
    x=n
    while x>1:
        p=spf[x]
        least=min(least,p)
        while x%p==0:
            x//=p; Om+=1
    return Om,least
rows=[]
for a in [0.0,0.10,0.20,0.25,0.27,0.30,1/3]:
    z=N**a
    G=H=Sq=0
    for p in primes:
        q=N-p
        if q<=1: continue
        Om,least=fac_stats(q)
        if Om<=2 and least>z:
            if Om==1:G+=1
            elif Om==2:
                H+=1
                r=isqrt(q)
                if r*r==q and spf[r]==r: Sq+=1
    T=G+H; L=H-G
    rows.append((a,int(z),G,H,Sq,T,(L/T if T else None),(H/G if G else None)))
print('N=',N)
print('alpha z G(prime q) H(semiprime q) squares T L/T H/G')
for r in rows: print(r)
print('heuristic rough H/G ratio log((1-a)/a) where applicable:')
for a in [0.25,0.27,0.30,1/3]: print(a,log((1-a)/a))
