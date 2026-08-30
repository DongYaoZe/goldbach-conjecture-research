import math
LIMIT=30_000
spf=list(range(LIMIT+1))
for i in range(2,int(LIMIT**0.5)+1):
    if spf[i]==i:
        for j in range(i*i,LIMIT+1,i):
            if spf[j]==j: spf[j]=i
isprime=[False,False]+[spf[n]==n for n in range(2,LIMIT+1)]
primes=[n for n in range(2,LIMIT+1) if isprime[n]]
lam=[1]*(LIMIT+1)
lam[0]=0
for n in range(2,LIMIT+1):
    x=n; omega=0
    while x>1:
        p=spf[x]; omega+=1; x//=p
    lam[n]=-1 if omega%2 else 1
worst=None
min_margin=None
samples=[]
for N in range(1000,LIMIT+1,2):
    z=N**(1/3)
    A=L=G=0
    for p in primes:
        if p>=N: break
        m=N-p
        if m<=1: continue
        if spf[m]>z:
            A+=1; L+=lam[m]
            if isprime[m] and m>z: G+=1
    if A:
        margin=(A-L)/2
        assert margin==G
        ratio=L/A
        if worst is None or ratio>worst[0]: worst=(ratio,N,A,L,G,z)
        if min_margin is None or G<min_margin[0]: min_margin=(G,N,A,L,z)
        if N in (1000,10_000,20_000,30_000): samples.append((N,A,L,G,ratio))
print('worst_L_over_A',worst)
print('min_Gbig',min_margin)
print('samples',samples)

