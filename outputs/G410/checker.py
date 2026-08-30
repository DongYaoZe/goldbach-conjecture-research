from __future__ import annotations

import itertools
import math
from fractions import Fraction


def primes_upto(n: int):
    ps=[]
    for x in range(2,n+1):
        if all(x%p for p in ps if p*p<=x):
            ps.append(x)
    return ps


def mobius_squarefree_from_primes(num_primes: int) -> int:
    return -1 if num_primes % 2 else 1


def W_group(cprimes, ell_primes):
    total=0.0
    for perm in itertools.permutations(cprimes):
        rem=list(perm)+list(ell_primes)
        prod=1.0
        for q in perm:
            denom=sum(math.log(r) for r in rem)
            prod*=math.log(q)/denom
            rem.remove(q)
        total+=prod
    return total


def A_group(cprimes, yprimes):
    if not cprimes:
        return 1.0
    ell=[p for p in yprimes if p not in cprimes]
    return W_group(cprimes,ell)


def grouped_full_decomp(yprimes,R,k):
    low=[p for p in yprimes if p<=R]
    high=[p for p in yprimes if p>R]
    high_total=0.0
    for j in range(k):
        if j>len(low):
            break
        for subset in itertools.combinations(low,j):
            cset=set(subset)
            Aj=A_group(subset,list(yprimes))
            z=[p for p in yprimes if p not in cset]
            den=sum(math.log(p) for p in z)
            for s in high:
                if s not in z:
                    continue
                rem=[p for p in z if p!=s]
                mu_rem=mobius_squarefree_from_primes(len(rem))
                high_total += ((-1)**(j+1))*Aj*(math.log(s)/den)*mu_rem
    low_total=0.0
    if len(low)>=k:
        for subset in itertools.combinations(low,k):
            cset=set(subset)
            Aj=A_group(subset,list(yprimes))
            rem=[p for p in yprimes if p not in cset]
            low_total += ((-1)**k)*Aj*mobius_squarefree_from_primes(len(rem))
    return high_total+low_total


def grouped_terminal_total(yprimes, R, k):
    low=[p for p in yprimes if p<=R]
    if len(low)<k:
        return 0.0
    s=0.0
    for subset in itertools.combinations(low,k):
        ell=[p for p in yprimes if p not in subset]
        s+=W_group(subset,ell)
    return s


def recursive_all_low_mass(yprimes,R,k):
    # Direct ordered process probability that first k choices are all low.
    def rec(rem,depth):
        if depth==k:
            return 1.0
        den=sum(math.log(p) for p in rem)
        ans=0.0
        for p in rem:
            if p<=R:
                nxt=list(rem); nxt.remove(p)
                ans+=math.log(p)/den*rec(nxt,depth+1)
        return ans
    if len(yprimes)<k:
        return 0.0
    return rec(list(yprimes),0)


def mu2(n):
    x=n
    p=2
    while p*p<=x:
        if x%(p*p)==0:
            return 0
        p+=1
    return 1


def D_direct(c,R):
    return sum(Fraction(mu2(d)*math.gcd(c,d),d) for d in range(1,R+1))


def divisors(n):
    return [d for d in range(1,n+1) if n%d==0]


def D_group(c,R):
    ans=Fraction(0,1)
    for g in divisors(c):
        if g>R: continue
        for e in range(1,R//g+1):
            if math.gcd(e,c)==1 and mu2(e):
                ans+=Fraction(1,e)
    return ans


def congr_count_brute(N,c,d):
    X=(N-1)//c
    return sum(1 for ell in range(1,X+1) if (c*ell-N)%d==0)


def congr_count_formula(N,c,d):
    g=math.gcd(c,d)
    if N%g:
        return 0
    q=d//g
    a=c//g
    rhs=N//g
    inv=pow(a,-1,q) if q>1 else 0
    r=(rhs*inv)%q if q>1 else 0
    r=q if r==0 else r
    X=(N-1)//c
    if r>X:
        return 0
    return 1+(X-r)//q


def main():
    # Exact grouped recursion, grouped branch probability, and no-factorial restoration.
    checks=0; exact=0
    ps=primes_upto(19)
    for m in range(2,7):
        for ypr in itertools.combinations(ps,m):
            y=math.prod(ypr)
            for R in (3,5,7,11):
                for k in range(1,min(4,m)+1):
                    a=grouped_terminal_total(list(ypr),R,k)
                    b=recursive_all_low_mass(list(ypr),R,k)
                    assert abs(a-b)<1e-12, (ypr,R,k,a,b)
                    assert -1e-12 <= a <= 1+1e-12
                    checks+=1
                    if y>R**k:
                        got=grouped_full_decomp(list(ypr),R,k)
                        want=mobius_squarefree_from_primes(m)
                        assert abs(got-want)<1e-11,(ypr,R,k,got,want)
                        exact+=1
    print('exact grouped recursion checks:',exact)
    print('grouped probability checks:',checks)

    # Exact congruence count and floor/+1 bound.
    cc=0
    for N in range(10,90):
        for c in range(1,20):
            for d in range(1,16):
                b=congr_count_brute(N,c,d)
                f=congr_count_formula(N,c,d)
                assert b==f,(N,c,d,b,f)
                g=math.gcd(c,d)
                assert b <= (N*g)//(c*d)+1
                cc+=1
    print('congruence checks:',cc)

    # Exact gcd decomposition and 2^k(1+log R) bound for squarefree c.
    dc=0
    for R in range(2,32):
        low=primes_upto(R)
        for k in range(0,min(4,len(low))+1):
            combos=list(itertools.combinations(low,k))
            if len(combos)>40:
                step=max(1,len(combos)//40)
                combos=combos[::step][:40]
            for subset in combos:
                c=math.prod(subset) if subset else 1
                a=D_direct(c,R); b=D_group(c,R)
                assert a==b,(c,R,a,b)
                assert float(a) <= (2**k)*(1+math.log(R))+1e-12
                dc+=1
    print('gcd-harmonic checks:',dc)

    # Elementary symmetric inequalities for weighted c sums.
    ec=0
    for R in (20,50,100,200):
        low=primes_upto(R)
        for weights in ([math.log(p)/p for p in low],[math.log(p) for p in low]):
            S=sum(weights)
            for k in range(1,min(5,len(low))+1):
                e=sum(math.prod(t) for t in itertools.combinations(weights,k))
                assert e <= S**k/math.factorial(k)+1e-9*max(1,e)
                ec+=1
    print('elementary-symmetric checks:',ec)
    print('all checks: OK')

if __name__=='__main__':
    main()
