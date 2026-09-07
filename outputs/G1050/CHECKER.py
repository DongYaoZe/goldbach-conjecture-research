from fractions import Fraction
from collections import Counter
import cmath, math

B0=Fraction(4,7)
B1=Fraction(7,12)

# General moment/excess power exponent for operator ratio.
def op_exp(beta,r,theta=Fraction(0,1)):
    return (Fraction(3,1)+Fraction(1,r))*beta-Fraction(2,1)+theta/Fraction(r,1)

assert op_exp(B0,2)==0
assert op_exp(B1,2)==Fraction(1,24)
assert op_exp(B0,3)==Fraction(-2,21)
assert op_exp(B1,3)==Fraction(-1,18)

# Maximum admissible theta for r=3.
def theta_max(beta): return 6-10*beta
assert theta_max(B0)==Fraction(2,7)
assert theta_max(B1)==Fraction(1,6)
# A uniform 1/6-eps excess works at every strict beta<7/12.
assert op_exp(B1,3,Fraction(1,6))==0

# Other failed-method exponents.
assert 7*B0-4==0
assert 7*B1-4==Fraction(1,12)
assert 4*B0-2==Fraction(2,7)
assert 4*B1-2==Fraction(1,3)


def isprime(n):
    if n<2: return False
    if n%2==0: return n==2
    q=3
    while q*q<=n:
        if n%q==0: return False
        q+=2
    return True


def primes(a,b): return [x for x in range(a,b+1) if isprime(x)]


def make_case(d,P,H):
    ps=[p for p in primes(P,2*P) if math.gcd(p,d)==1]
    S=[pow(p,-1,d) for p in ps]
    U=[(h*pow(p,-1,d))%d for h in range(H,2*H) for p in ps]
    assert len(U)==len(set(U))
    U=list(U)
    n,m=len(S),len(U)
    diffs={(a-b)%d for a in S for b in S}
    F={t:sum(cmath.exp(2j*math.pi*((u*t)%d)/d) for u in U) for t in diffs}
    # R=K K*, direct trace^3.
    R=[[F[(S[i]-S[j])%d] for j in range(n)] for i in range(n)]
    tr2=sum(abs(R[i][j])**2 for i in range(n) for j in range(n)).real
    tr3=sum((R[i][j]*R[j][k]*R[k][i]).real for i in range(n) for j in range(n) for k in range(n))
    # Row-coincidence decomposition.
    e2=sum(abs(F[(s-t)%d])**2 for s in S for t in S if s!=t)
    diag=n*m**3
    semi=3*m*e2
    dist=0.0
    for a in S:
        for b in S:
            if b==a: continue
            for c in S:
                if c==a or c==b: continue
                dist+=(F[(a-b)%d]*F[(b-c)%d]*F[(c-a)%d]).real
    assert abs(tr3-(diag+semi+dist))<1e-6*max(1,abs(tr3))
    # Complete Parseval for all residues, independent check.
    allF=[]
    for t in range(d):
        z=sum(cmath.exp(2j*math.pi*((u*t)%d)/d) for u in U)
        allF.append(z)
    parseval=sum(abs(z)**2 for z in allF)
    assert abs(parseval-d*m)<1e-7*d*m
    assert tr2+1e-7>=n*m*m
    assert tr3+1e-6>=n*m*m*m
    return d,P,H,n,m,tr2/(n*m*m),tr3/(n*m**3),semi/(n*m**3),dist/(n*m**3)

cases=[make_case(1009,53,2),make_case(10007,199,3)]
print('G1050_CHECKER_PASS')
print('theta allowance endpoints:',theta_max(B0),theta_max(B1))
for c in cases: print('finite',c)
