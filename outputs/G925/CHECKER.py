from math import isqrt, sqrt


def factor(n):
    out=[]
    p=2
    while p*p<=n:
        if n%p==0:
            e=0
            while n%p==0:
                n//=p; e+=1
            out.append((p,e))
        p += 1 if p==2 else 2
    if n>1: out.append((n,1))
    return out


def phi(n):
    r=n
    for p,_ in factor(n):
        r=r//p*(p-1)
    return r


def tau(n):
    r=1
    for _,e in factor(n): r*=e+1
    return r


def squarefree(n):
    return all(e==1 for _,e in factor(n))

# Elementary phi lower bound used in G925.
for v in range(1,2001):
    if squarefree(v):
        assert phi(v) + 1e-12 >= sqrt(v/2)

# Inclusion-exclusion discrepancy bound |count-X phi(v)/v| <= tau(v).
for v in range(1,301):
    for X in (1,2,3,7,11,37,100,257):
        cnt=sum(1 for n in range(1,X+1) if __import__('math').gcd(n,v)==1)
        assert abs(cnt-X*phi(v)/v) <= tau(v)+1e-12

# Dyadic weighted count has the stated scale with a generous absolute constant.
for v in range(1,101):
    for X in (4,10,30,100,300):
        lhs=sum(sqrt(d) for d in range(X,2*X+1) if __import__('math').gcd(d,v)==1)
        rhs=X**1.5*phi(v)/v + X**0.5*tau(v)
        assert lhs <= 5*rhs

# Exponent identity P/sqrt(H)=sqrt(Q): beta-(2beta-1)/2 = 1/2.
for beta in (4/7,0.575,7/12):
    assert abs(beta-(2*beta-1)/2-0.5) < 1e-12

print('G925 diagnostics PASS')
print('checked squarefree phi bound through 2000')
print('checked inclusion-exclusion discrepancy and dyadic weighted-count samples')
print('checked Parseval prefactor exponent identity')
print('finite checks are diagnostic only')
