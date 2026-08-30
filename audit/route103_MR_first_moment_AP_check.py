from math import gcd

def mobius(n):
    mu=[0]*(n+1); mu[1]=1; primes=[]; comp=[False]*(n+1)
    for i in range(2,n+1):
        if not comp[i]: primes.append(i); mu[i]=-1
        for p in primes:
            if i*p>n: break
            comp[i*p]=True
            if i%p==0: mu[i*p]=0; break
            mu[i*p]=-mu[i]
    return mu

def M(mu,R,m):
    return sum(mu[d] for d in range(1,min(R,m)+1) if m%d==0)

def check():
    MAX=500; mu=mobius(MAX)
    for R in [1,2,3,5,10,17,31,50]:
        A=sum(mu[d]/d for d in range(1,R+1))
        for X in [max(R,10),100,237,500]:
            if X<R: continue
            lhs=sum(M(mu,R,m) for m in range(1,X+1))
            floorform=sum(mu[d]*(X//d) for d in range(1,R+1))
            assert lhs==floorform
            assert abs(lhs-X*A)<=R+1e-9
        for q in [2,3,4,5,6,7,10,12,25]:
            for a in range(1,q+1):
                if gcd(a,q)!=1: continue
                X=500
                lhs=sum(M(mu,R,m) for m in range(1,X+1) if m%q==a%q)
                exact=0
                for d in range(1,R+1):
                    if gcd(d,q)!=1: continue
                    # count k<=X/d with d*k == a mod q directly
                    exact += mu[d]*sum(1 for k in range(1,X//d+1) if (d*k-a)%q==0)
                assert lhs==exact,(R,q,a,lhs,exact)
                Aq=sum(mu[d]/d for d in range(1,R+1) if gcd(d,q)==1)
                assert abs(lhs-X*Aq/q)<=R+1e-9,(R,q,a,lhs,X*Aq/q)
    print('route103 M_R first moment / reduced AP finite identities: PASS')
if __name__=='__main__': check()
