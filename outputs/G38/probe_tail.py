import math, json
from math import gcd

MAXN=300000

def sieve(n):
    spf=list(range(n+1)); spf[0]=0
    if n>=1: spf[1]=1
    for p in range(2,int(n**0.5)+1):
        if spf[p]==p:
            for j in range(p*p,n+1,p):
                if spf[j]==j: spf[j]=p
    mu=[0]*(n+1); mu[1]=1
    Lam=[0.0]*(n+1)
    for x in range(2,n+1):
        p=spf[x]; y=x//p
        mu[x]=0 if y%p==0 else -mu[y]
        t=x
        while t%p==0: t//=p
        if t==1: Lam[x]=math.log(p)
    return mu,Lam

mu,Lam=sieve(MAXN)

def block_data(N,L):
    alpha=math.sqrt(N)/(math.log(N)**L)
    alpha=max(1.0,alpha)
    total=pos=neg=k1=0.0
    dy={}
    for d in range(max(2,math.floor(alpha)+1),N):
        md=mu[d]
        if md==0: continue
        inner=0.0
        kmax=(N-1)//d
        for k in range(1,kmax+1):
            if mu[d*k]!=0:
                inner += Lam[N-d*k]
        if inner==0: continue
        term=-md*math.log(d)*inner
        total+=term
        if term>=0: pos+=term
        else: neg+=term
        # k=1 slice, if present
        if Lam[N-d] and mu[d]!=0:
            k1 += -md*math.log(d)*Lam[N-d]
        j=int(math.floor(math.log(d/alpha,2))) if d>=alpha else -1
        a,b=dy.get(j,(0.0,0))
        dy[j]=(a+term,b+abs(term))
    return {
        'N':N,'L':L,'alpha':alpha,'S2_raw':total,'positive_mu_minus_contrib':pos,
        'negative_mu_plus_contrib':neg,'abs_parity_parts':pos-neg,
        'cancellation_ratio': total/(pos-neg) if pos-neg else None,
        'k1_slice':k1,
        'k1_over_N':k1/N,
        'S2_over_N':total/N,
        'negative_part_over_N':neg/N,
        'dyadic':[{'j':j,'D_lo':alpha*(2**j),'D_hi':alpha*(2**(j+1)),
                   'signed':dy[j][0],'absolute':dy[j][1],
                   'ratio':dy[j][0]/dy[j][1] if dy[j][1] else 0.0}
                  for j in sorted(dy)]
    }

rows=[]
for N in [100000,100002,131072,200000,262144,300000]:
    for L in [0,1,2]:
        rows.append(block_data(N,L))
print(json.dumps(rows,indent=2))
