from __future__ import annotations
import math
from fractions import Fraction


def primes_upto(n: int):
    sieve=[True]*(n+1)
    sieve[:2]=[False,False]
    for p in range(2,int(n**0.5)+1):
        if sieve[p]:
            sieve[p*p:n+1:p]=[False]*(((n-p*p)//p)+1)
    return [i for i,v in enumerate(sieve) if v]


def mobius_table(n: int):
    mu=[1]*(n+1)
    isprime=[True]*(n+1)
    mu[0]=0
    # direct factorization for transparency at this finite scale
    for x in range(1,n+1):
        y=x
        s=1
        p=2
        while p*p<=y:
            if y%p==0:
                y//=p
                if y%p==0:
                    s=0
                    break
                s=-s
                while y%p==0:
                    y//=p
            p+=1
        if s and y>1:
            s=-s
        mu[x]=s
    return mu


def lambda_table(n: int):
    la=[0.0]*(n+1)
    for p in primes_upto(n):
        v=p
        while v<=n:
            la[v]=math.log(p)
            if v>n//p: break
            v*=p
    return la


def phi(n: int):
    r=n
    p=2
    y=n
    while p*p<=y:
        if y%p==0:
            r=r//p*(p-1)
            while y%p==0: y//=p
        p+=1
    if y>1: r=r//y*(y-1)
    return r


def check_one(N: int, alpha: float):
    mu=mobius_table(N)
    la=lambda_table(N)
    K=(N-1)/alpha

    # Original high-divisor definition.
    S2=0.0
    for n in range(1,N):
        m=N-n
        if mu[m]==0:  # mu^2(m)=0
            continue
        for d in range(1,m+1):
            if m%d==0 and d>alpha:
                S2 += la[n]*(mu[m]*mu[m])*mu[d]*math.log(1.0/d)

    # Exact triangular form before dropping noncoprime k.
    Tri=0.0
    for k in range(1,math.ceil(K)):
        if not (k<K):
            continue
        for n in range(1,N):
            if n < N-alpha*k and (N-n)%k==0:
                m=N-n
                Tri += mu[k]*la[n]*mu[m]*math.log(k/m)

    # Direct high-divisor form HD.
    HD=0.0
    for d in range(1,N):
        if not (d>alpha):
            continue
        for k in range(1,(N-1)//d+1):
            if d*k < N:
                HD += -mu[d]*math.log(d)*(mu[d*k]*mu[d*k])*la[N-d*k]

    # Coprime triangular piece and its exact mean+discrepancy split.
    Tri_c=0.0
    M=0.0
    E=0.0
    for k in range(1,math.ceil(K)):
        if not (k<K) or math.gcd(k,N)!=1:
            continue
        Y=N-alpha*k
        prog=0.0
        allsum=0.0
        for n in range(1,N):
            if n<Y:
                w=la[n]*mu[N-n]*math.log(k/(N-n))
                allsum += w
                if (N-n)%k==0:
                    prog += w
        D=prog-allsum/phi(k)
        Tri_c += mu[k]*prog
        M += mu[k]*allsum/phi(k)
        E += mu[k]*D

    # Swapped M via J_N(m).
    Mswap=0.0
    boundary_ok=True
    for m in range(1,N):
        if not (m>alpha):
            continue
        t=m/alpha
        x=math.ceil(t)-1
        ks=[k for k in range(1,x+1) if math.gcd(k,N)==1]
        # direct logical boundary test
        for k in range(1,max(x+3,3)):
            if (k<t)!=(k<=x):
                boundary_ok=False
        J=sum(mu[k]/phi(k)*math.log(k/m) for k in ks)
        Mswap += la[N-m]*mu[m]*J

    return {
        'N':N,'alpha':alpha,'K':K,
        'S2':S2,'Tri':Tri,'HD':HD,
        'Tri_c':Tri_c,'MplusE':M+E,'M':M,'E':E,'Mswap':Mswap,
        'd_S2_Tri':S2-Tri,'d_S2_HD':S2-HD,
        'd_Tri_c_ME':Tri_c-(M+E),'d_M_Mswap':M-Mswap,
        'boundary_ok':boundary_ok,
    }


def main():
    cases=[]
    # Mix irrational-looking and exact-boundary cutoffs. alpha=2.5 and 3.0 force many m/alpha integer cases.
    for N in [18,24,30,42,60,84]:
        for alpha in [2.5,3.0,math.sqrt(N)/1.7, math.sqrt(N)+0.125]:
            if 0<alpha<N-1:
                cases.append(check_one(N,alpha))
    worst={k:0.0 for k in ['d_S2_Tri','d_S2_HD','d_Tri_c_ME','d_M_Mswap']}
    all_boundary=True
    for r in cases:
        all_boundary &= r['boundary_ok']
        for k in worst:
            worst[k]=max(worst[k],abs(r[k]))
    print('cases',len(cases))
    print('all_boundary_ok',all_boundary)
    print('worst_abs_differences')
    for k,v in worst.items():
        print(k,repr(v))
    print('\nselected_cases')
    for r in cases[:8]:
        print({k:r[k] for k in ['N','alpha','K','d_S2_Tri','d_S2_HD','d_Tri_c_ME','d_M_Mswap','boundary_ok']})

if __name__=='__main__':
    main()
