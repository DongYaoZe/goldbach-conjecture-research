MAXN=2000

def mobius_and_primes(n):
    mu=[0]*(n+1);mu[1]=1;pr=[];comp=[False]*(n+1)
    for i in range(2,n+1):
        if not comp[i]:pr.append(i);mu[i]=-1
        for p in pr:
            if i*p>n:break
            comp[i*p]=True
            if i%p==0:mu[i*p]=0;break
            mu[i*p]=-mu[i]
    return mu,pr
MU,PR=mobius_and_primes(MAXN)

def divisors(n):
    return [d for d in range(1,n+1) if n%d==0]

def smallrad(n,R):
    s=1
    for p in PR:
        if p>R:break
        if n%p==0:s*=p
    return s

def rough(n,R):
    if n==1:return True
    for p in PR:
        if p>R:break
        if n%p==0:return False
    return True

def main():
    checks=0
    for R in [2,3,5,7,10,17,30,50,100,200]:
        for n in range(1,MAXN+1):
            lhs=MU[n] if smallrad(n,R)<=R else 0
            rhs=sum(MU[s]*MU[n//s] for s in divisors(n) if s<=R and rough(n//s,R))
            assert lhs==rhs,(R,n,lhs,rhs,smallrad(n,R))
            # on squarefree n with admitted support there is exactly one nonzero summand
            nz=[s for s in divisors(n) if s<=R and MU[s] and MU[n//s] and rough(n//s,R)]
            if MU[n]!=0 and smallrad(n,R)<=R:
                assert nz==[smallrad(n,R)],(R,n,nz,smallrad(n,R))
            elif lhs==0:
                assert sum(MU[s]*MU[n//s] for s in nz)==0
            checks+=1
    print(f'route109 selector factorization checks: PASS ({checks} coefficients)')
if __name__=='__main__':main()
