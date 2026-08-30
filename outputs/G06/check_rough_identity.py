from math import isqrt

def factor_omega(n):
    if n == 1: return 0, 10**18
    x=n; om=0; lpf=None; d=2
    while d*d<=x:
        while x%d==0:
            if lpf is None: lpf=d
            om+=1; x//=d
        d += 1 if d==2 else 2
    if x>1:
        if lpf is None: lpf=x
        om+=1
    return om,lpf

def isprime(n):
    if n<2:return False
    if n%2==0:return n==2
    d=3
    while d*d<=n:
        if n%d==0:return False
        d+=2
    return True

def lam(n): return -1 if factor_omega(n)[0]%2 else 1

# Test the pointwise identities for all m<N, N<=500, with integer z chosen strictly above thresholds.
for N in range(4,501):
    z3=int(N**(1/3))+1
    while z3**3<=N: z3+=1
    z4=int(N**0.25)+1
    while z4**4<=N: z4+=1
    for m in range(1,N):
        om,lpf=factor_omega(m); rough3=lpf>z3; rough4=lpf>z4
        lhs=int(isprime(m) and rough3)
        rhs=rough3*(1-lam(m))//2
        assert lhs==rhs,(N,z3,m,om,lpf,lhs,rhs)
        lhs4=int(isprime(m) and rough4)
        rhs4=rough4*(1-lam(m))//2-int(rough4 and om==3)
        assert lhs4==rhs4,(N,z4,m,om,lpf,lhs4,rhs4)
print('PASS: R1 and R3 pointwise identities for every 4<=N<=500 and 1<=m<N.')

# Check the induced Goldbach weighted identity with unit prime weights for every even N<=500.
for N in range(4,501,2):
    z=int(N**(1/3))+1
    while z**3<=N:z+=1
    A=B=R=0
    for p in range(2,N):
        if not isprime(p): continue
        m=N-p; om,lpf=factor_omega(m)
        if lpf>z:
            A+=1; B+=lam(m); R+=int(isprime(m))
    assert 2*R==A-B,(N,z,A,B,R)
print('PASS: 2R=A-B for all even 4<=N<=500.')
