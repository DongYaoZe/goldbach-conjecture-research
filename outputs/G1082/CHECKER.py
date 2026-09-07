from math import gcd
import random

def liouville(n):
    n=abs(n); parity=0; p=2
    if n==0: raise ValueError
    while p*p<=n:
        while n%p==0:
            parity^=1; n//=p
        p+=1
    if n>1: parity^=1
    return -1 if parity else 1

def mobius(n):
    n=abs(n); mu=1; p=2
    if n==0: return 0
    while p*p<=n:
        if n%p==0:
            n//=p; mu=-mu
            if n%p==0: return 0
            while n%p==0: n//=p
        p+=1
    if n>1: mu=-mu
    return mu

def divisors(n):
    n=abs(n); ds=[]; d=1
    while d*d<=n:
        if n%d==0:
            ds.append(d)
            if d*d!=n: ds.append(n//d)
        d+=1
    return ds

rng=random.Random(1082)
liouville_cases=0
for _ in range(5000):
    while True:
        q1=rng.randint(2,300)
        if mobius(q1)!=0: break
    while True:
        q2=rng.randint(2,300)
        if mobius(q2)!=0: break
    b1=rng.randint(1,500); b2=rng.randint(1,500)
    g1=rng.randint(-9,9); g2=rng.randint(-9,9)
    x1=q2*b1; x2=q1*b2
    lhs=mobius(q1)*mobius(q2)*g1*g2
    rhs=liouville(x1)*liouville(x2)*(liouville(b1)*g1)*(liouville(b2)*g2)
    assert lhs==rhs
    liouville_cases+=1

gcd_cases=0
for _ in range(6000):
    while True:
        a=rng.randint(1,80); r=rng.randint(1,100)
        if gcd(a,r)==1: break
    q0=rng.randint(1,120); b0=rng.randint(1,180)
    N0=a*b0-q0*r
    if N0==0: continue
    j=rng.randint(0,30); D=rng.randint(1,25)
    qj=q0+a*j; bj=b0+r*j
    q2=qj+a*D; b2=bj+r*D
    assert a*bj-qj*r==N0
    assert q2*bj-qj*b2==N0*D
    dr=gcd(abs(r),abs(N0))
    assert gcd(abs(bj),abs(r))==dr
    assert gcd(abs(bj),abs(b2))==dr*gcd(abs(bj//dr),D)
    gcd_cases+=1

delta_cases=0
for _ in range(800):
    B=rng.randint(2,2000); J=rng.randint(10,100); H=rng.randint(2,max(2,J//2))
    bad=sum(1 for D in range(1,J+1) if gcd(B,D)>H)
    bound=sum(J//s for s in divisors(B) if s>H)
    assert bad<=bound
    delta_cases+=1

k_cases=0
for _ in range(800):
    while True:
        a=rng.randint(1,70); c=rng.randint(1,70)
        if gcd(a,c)==1: break
    N0=rng.randint(2,3000); K=rng.randint(10,100); H=rng.randint(2,max(2,K//2))
    bad=sum(1 for k in range(K) if gcd(c+a*k,N0)>H)
    ub=0
    for d in divisors(N0):
        if d>H and gcd(d,a)==1:
            ub+=sum(1 for k in range(K) if (c+a*k)%d==0)
    assert bad<=ub
    k_cases+=1


# 5. Own-gcd identity on primitive unit-root rows and crossed-product gcd product bound.
own_cases=0
cross_gcd_cases=0
for _ in range(5000):
    while True:
        a=rng.randint(1,80); r=rng.randint(1,100); q0=rng.randint(1,120)
        if gcd(a,r)==1 and gcd(a,q0)==1: break
    b0=rng.randint(1,180)
    N0=a*b0-q0*r
    if N0==0: continue
    j=rng.randint(0,30)
    q=q0+a*j; b=b0+r*j
    assert gcd(a,q)==1
    assert gcd(abs(q),abs(b))==gcd(abs(q),abs(N0))
    own_cases+=1

    # General product-gcd inequality for x1=q2*b1, x2=q1*b2.
    q1=rng.randint(1,300); q2=rng.randint(1,300); b1=rng.randint(1,500); b2=rng.randint(1,500)
    lhs=gcd(q2*b1,q1*b2)
    rhs=gcd(q1,q2)*gcd(q1,b1)*gcd(q2,b2)*gcd(b1,b2)
    assert lhs<=rhs and rhs%lhs==0
    cross_gcd_cases+=1


print('G1082_CHECKER_PASS')
print('liouville_cross_product_cases',liouville_cases)
print('affine_gcd_cases',gcd_cases)
print('delta_divisor_union_cases',delta_cases)
print('target_gcd_k_cases',k_cases)
print('own_gcd_cases',own_cases)
print('cross_product_gcd_bound_cases',cross_gcd_cases)
