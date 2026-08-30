from fractions import Fraction
from math import isqrt


def mobius(n):
    x=n; p=2; s=0
    while p*p<=x:
        if x%p==0:
            x//=p; s+=1
            if x%p==0: return 0
            while x%p==0: x//=p
        p += 1 if p==2 else 2
    if x>1: s+=1
    return -1 if s%2 else 1


def divisors(n):
    return [d for d in range(1,n+1) if n%d==0]


def arbitrary_weight(n):
    # Integer-valued non-special test weight; identities should not depend on Lambda.
    return ((17*n*n + 11*n + 5) % 97) - 40


def check(N, alpha):
    K=Fraction(N-1,1)/alpha
    # Coefficients of -log(d) in Rect - Tri, reconstructed from (n,k).
    lhs={}
    for n in range(1,N):
        m=N-n
        F=arbitrary_weight(n)
        for k in divisors(m):
            if Fraction(k,1) < K and not (Fraction(k,1) < Fraction(m,1)/alpha):
                d=m//k
                coeff=mobius(m)*mobius(k)*F
                lhs[d]=lhs.get(d,0)+coeff
    # W1 coefficients.
    w1={}
    for d in range(1, int(alpha)+1):
        if Fraction(d,1)>alpha: continue
        c=0
        k=1
        while Fraction(k,1)<K:
            n=N-d*k
            if n>=1:
                c += (mobius(d*k)**2)*arbitrary_weight(n)
            k+=1
        w1[d]=mobius(d)*c
    lhs={d:c for d,c in lhs.items() if c}
    w1={d:c for d,c in w1.items() if c}
    assert lhs==w1, (N,alpha,'W1',lhs,w1)

    # W2 square-divisor expansion coefficient-by-coefficient.
    w2={}
    for d in range(1, int(alpha)+1):
        if Fraction(d,1)>alpha: continue
        c=0
        for b in range(1,isqrt(N-1)+1):
            if b*b>=N: break
            mb=mobius(b)
            if not mb: continue
            q=(b*b*d)//__import__('math').gcd(b*b,d)
            inner=0
            for n in range(1,N):
                if not (Fraction(N,1)-Fraction(d,1)*K < n < N):
                    continue
                if (N-n)%q==0:
                    inner += arbitrary_weight(n)
            c += mb*inner
        w2[d]=mobius(d)*c
    w2={d:c for d,c in w2.items() if c}
    assert w1==w2, (N,alpha,'W2',w1,w2)

cases=[]
for N in range(8,81,2):
    for alpha in [Fraction(3,2),Fraction(7,3),Fraction(11,4),Fraction(5,1),Fraction(17,3)]:
        if alpha < N:
            check(N,alpha); cases.append((N,alpha))
print(f'PASS exact combinatorial sanity checks: {len(cases)} (N, alpha) cases')
print('Used exact Fraction inequalities and arbitrary integer test weights; no floating endpoints.')
