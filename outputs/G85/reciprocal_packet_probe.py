import itertools, math, random

def divisors_with_mu(primes):
    ans=[]
    r=len(primes)
    for mask in range(1<<r):
        d=1; bits=0
        for i,p in enumerate(primes):
            if mask>>i & 1:
                d*=p; bits+=1
        ans.append((d, -1 if bits%2 else 1))
    return ans

def check(primes, alpha):
    m=math.prod(primes)
    assert m>alpha*alpha, 'master boundary formula requires m>alpha^2'
    mu_m=-1 if len(primes)%2 else 1
    divs=divisors_with_mu(primes)
    low=[(a,mu) for a,mu in divs if a<=alpha]
    A=sum(mu for a,mu in low)
    B=sum(mu*math.log(a) for a,mu in low)
    H=-sum(mu*math.log(d) for d,mu in divs if d>alpha)
    O=0.0
    M=0.0
    pair_direct=0.0
    for d,mu_d in divs:
        if d<=alpha: continue
        k=m//d
        if k<=alpha:
            O += -mu_d*math.log(d)
        else:
            M += -mu_d*math.log(d)
    # unordered reciprocal pairs in mutual-high region
    seen=set()
    for d,mu_d in divs:
        k=m//d
        if d<=alpha or k<=alpha: continue
        key=tuple(sorted((d,k)))
        if key in seen: continue
        seen.add(key)
        mu_k=next(mu for x,mu in divs if x==k)
        pair_direct += -mu_d*math.log(d)-mu_k*math.log(k)
        if mu_m==-1:
            rhs=mu_d*math.log(k/d)
        else:
            rhs=-mu_d*math.log(m)
        assert abs((-mu_d*math.log(d)-mu_k*math.log(k))-rhs)<1e-10
    assert abs(H-B)<1e-10, (primes,alpha,H,B)
    assert abs(O-mu_m*(B-math.log(m)*A))<1e-10
    assert abs(M-((1-mu_m)*B+mu_m*math.log(m)*A))<1e-10
    assert abs(M-pair_direct)<1e-10
    return dict(primes=primes,alpha=alpha,m=m,mu_m=mu_m,A=A,B=B,H=H,O=O,M=M)

if __name__=='__main__':
    examples=[([5,7,23],20),([5,7,23,29],20),([3,29,31],20),([3,29,31,37],20)]
    for primes,a in examples:
        r=check(primes,a)
        print(r)
    pool=[3,5,7,11,13,17,19,23,29,31]
    n=0
    for r in range(2,7):
        for primes in itertools.combinations(pool,r):
            m=math.prod(primes)
            for alpha in [4,10,20,40,80,150]:
                if m<=alpha*alpha: continue
                check(list(primes),alpha); n+=1
    print('checked cases:',n)
    print('ALL IDENTITIES PASS')
