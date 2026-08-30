from math import prod, isclose, log


def primes_upto(n):
    ps=[]
    for x in range(2,n+1):
        if all(x%p for p in ps if p*p<=x):
            ps.append(x)
    return ps


def mobius(n):
    m=n
    s=0
    p=2
    while p*p<=m:
        if m%p==0:
            m//=p; s+=1
            if m%p==0:
                return 0
            while m%p==0:
                m//=p
        p+=1
    if m>1: s+=1
    return -1 if s%2 else 1


def high_kernel(n,R):
    if mobius(n)==0:
        return None
    h=1
    m=n
    p=2
    while p*p<=m:
        if m%p==0:
            if p>R: h*=p
            while m%p==0: m//=p
        p+=1
    if m>1 and m>R: h*=m
    return h


def h_prime_power(p,k,u,R):
    if p>R:
        return 0.0
    if k==0:
        return 1.0
    return -(1-p**(-u))*p**(-u*(k-1))


def factor(n):
    out=[]
    m=n
    p=2
    while p*p<=m:
        if m%p==0:
            k=0
            while m%p==0:
                m//=p; k+=1
            out.append((p,k))
        p+=1
    if m>1: out.append((m,1))
    return out


def hcoef(n,u,R):
    z=1.0
    for p,k in factor(n):
        z*=h_prime_power(p,k,u,R)
        if z==0: return 0.0
    return z


def divisors(n):
    ds=[1]
    for p,k in factor(n):
        cur=[]
        pk=1
        for j in range(k+1):
            cur += [d*pk for d in ds]
            pk*=p
        ds=cur
    return ds


def b_direct(n,u,R):
    mu=mobius(n)
    if mu==0: return 0.0
    H=high_kernel(n,R)
    return mu*(H**(-u))


def b_conv(n,u,R):
    return sum(mobius(n//d)*(n//d)**(-u)*hcoef(d,u,R) for d in divisors(n))


def semigroup_mu_identity(k,m):
    # For squarefree k: mu(km)/mu(k) = sum_{d|m, P(d)|k} mu(m/d).
    assert mobius(k)!=0
    rhs=0
    kps={p for p,_ in factor(k)}
    for d in divisors(m):
        if all(p in kps for p,_ in factor(d)):
            rhs += mobius(m//d)
    return mobius(k*m)/mobius(k), rhs


def tau_prime_power(k):
    return k+1


def local_tau_formula(p,u,K=10000):
    lhs=0.0
    for k in range(1,100):
        lhs += tau_prime_power(k)*abs(h_prime_power(p,k,u,p))*p**(k*(u-1))
    rhs=(p**u-1)*(2*p-1)/(p-1)**2
    return lhs,rhs

if __name__=='__main__':
    R=7
    us=[0.0,0.03,0.4,1.0,3.0]
    worst=0.0
    for u in us:
        for n in range(1,501):
            a=b_direct(n,u,R)
            b=b_conv(n,u,R)
            worst=max(worst,abs(a-b))
            assert isclose(a,b,rel_tol=1e-10,abs_tol=1e-10),(n,u,a,b)
    print('max exact-convolution numerical error:',worst)

    for k in [1,2,6,10,30,42]:
        if mobius(k)==0: continue
        for m in range(1,120):
            a,b=semigroup_mu_identity(k,m)
            assert a==b,(k,m,a,b)
    print('nonreduced semigroup identity: passed')

    for p in [2,3,5,11]:
        for u in [0.01,0.2,0.8,2.0]:
            a,b=local_tau_formula(p,u)
            assert isclose(a,b,rel_tol=1e-10,abs_tol=1e-10),(p,u,a,b)
    print('tau-weight Euler local identity: passed')

    # The elementary bound |h_u(p^k)| <= 1.
    for p in primes_upto(50):
        for u in us:
            for k in range(1,8):
                assert abs(h_prime_power(p,k,u,R if p<=R else R)) <= 1+1e-12
    print('|h_u| <= 1 local bound: passed')
