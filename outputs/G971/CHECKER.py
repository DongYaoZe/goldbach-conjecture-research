from fractions import Fraction
from math import gcd

# G971 finite/exponent diagnostics only.  None of these checks replaces the proofs in RESULT.md.

lo = Fraction(9,16)
hi = Fraction(7,12)

# Relevant exponent functions on beta in [lo,hi].
def H(b): return b-Fraction(1,2)
def R(b): return 2*b-1
def G(b): return Fraction(3,2)-2*b
def D(b): return 3*b-Fraction(3,2)

def check_endpoint(b):
    assert H(b) > 0
    assert R(b) > 0
    assert G(b) > 0
    assert D(b) > 0
    assert H(b) < b and R(b) < b and G(b) < b and D(b) < b
    assert 2*R(b) > D(b)   # R^2 > D, difference beta-1/2
    assert G(b) > D(b)     # 3-5 beta >0 throughout this strip

check_endpoint(lo)
check_endpoint(hi)
assert 2*R(lo)-D(lo) == lo-Fraction(1,2)
assert 2*R(hi)-D(hi) == hi-Fraction(1,2)

# Finite exact checks for the two hard-n simplifications used in the audit.
# If n is prime and A,B<n, gcd(AB,cn)=1 iff gcd(AB,c)=1.
def primes_upto(n):
    out=[]
    for x in range(2,n+1):
        if all(x%p for p in range(2,int(x**0.5)+1)):
            out.append(x)
    return out

for n in [p for p in primes_upto(80) if p>17]:
    for A in range(1,n):
        for B in range(1,n):
            for c in range(1,8):
                assert (gcd(A*B,c*n)==1) == (gcd(A*B,c)==1)

# Low Ramanujan modes: for prime n>d, gcd(d,n)=1, hence c_d(cn)=c_d(c).
def mobius(m):
    x=m; cnt=0; p=2
    while p*p<=x:
        if x%p==0:
            x//=p; cnt+=1
            if x%p==0: return 0
            while x%p==0: x//=p
        p+=1
    if x>1: cnt+=1
    return -1 if cnt%2 else 1

def divisors(m):
    return [d for d in range(1,m+1) if m%d==0]

def ramanujan(q,a):
    # c_q(a)=sum_{d|(q,a)} d mu(q/d)
    return sum(d*mobius(q//d) for d in divisors(gcd(q,a)))

for n in [p for p in primes_upto(80) if p>17]:
    for d in range(1,n):
        for c in range(1,8):
            assert ramanujan(d,c*n)==ramanujan(d,c)

print('PASS scale ledger: H,R,G,D < P; R^2>D and G>D on endpoint closure')
print('PASS hard-prime gcd simplification: gcd(AB,cn)=gcd(AB,c) at unit level')
print('PASS low Ramanujan invariance: c_d(cn)=c_d(c) for prime n>d')
print('ALL_G971_DIAGNOSTICS_PASSED')
