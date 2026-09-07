from fractions import Fraction
from math import log, isqrt
from collections import Counter
import cmath

B0=Fraction(4,7)
B1=Fraction(7,12)

# Exact scale checks.
assert 7*B0-4 == 0
assert 7*B1-4 == Fraction(1,12)
assert Fraction(7,2)*B0-2 == 0
assert Fraction(7,2)*B1-2 == Fraction(1,24)
assert Fraction(10,3)*B0-2 == Fraction(-2,21)
assert Fraction(10,3)*B1-2 == Fraction(-1,18)
assert 10*B0-6 == Fraction(-2,7)
assert 10*B1-6 == Fraction(-1,6)

# General minimal Schatten moment criterion: (3+1/r) beta < 2.
def exponent_r(beta,r):
    return (Fraction(3,1)+Fraction(1,r))*beta-2
assert exponent_r(B0,2)==0
assert exponent_r(B1,2)==Fraction(1,24)
assert exponent_r(B0,3)==Fraction(-2,21)
assert exponent_r(B1,3)==Fraction(-1,18)

# Universal difference-energy floor for a set of size M in Z/dZ.
def energy_floor(M,d):
    return Fraction((M*M-M)**2,d-1)
for d,M in [(101,17),(1009,53),(10007,99)]:
    assert energy_floor(M,d) >= 0

# Small exact modular diagnostics: inverse-prime set and U={h p^{-1}}.
def isprime(n):
    if n < 2: return False
    if n % 2 == 0: return n == 2
    q=3
    while q*q <= n:
        if n%q==0: return False
        q += 2
    return True

def primes_between(a,b):
    return [n for n in range(max(2,a),b+1) if isprime(n)]

def diff_energy(A,d):
    r=Counter((x-y)%d for x in A for y in A)
    total=sum(v*v for v in r.values())
    off=total-r[0]*r[0]
    return total,off,r

cases=[]
for d,P,H in [(1009,53,2),(10007,199,3)]:
    ps=primes_between(P,2*P)
    S=[pow(p,-1,d) for p in ps]
    U=[(h*pow(p,-1,d))%d for h in range(H,2*H) for p in ps]
    assert len(U)==len(set(U))
    ES,offS,rS=diff_energy(S,d)
    EU,offU,rU=diff_energy(U,d)
    n=len(S); m=len(U)
    assert Fraction(offS,1) >= energy_floor(n,d)
    assert Fraction(offU,1) >= energy_floor(m,d)
    cases.append((d,P,H,n,m,offS,offU,max(v for k,v in rU.items() if k)))

# Fourier/Parseval check for centered inverse-prime measure on a tiny case.
d,P,H=101,17,1
ps=primes_between(P,2*P)
S=[pow(p,-1,d) for p in ps]
n=len(S)
mu=[(1 if x in set(S) else 0)-n/d for x in range(d)]
hat=[]
for k in range(d):
    z=sum(mu[x]*cmath.exp(2j*cmath.pi*k*x/d) for x in range(d))
    hat.append(z)
l2=sum(abs(z)**2 for z in hat[1:])
assert abs(l2-(d*n-n*n)) < 1e-8
# fourth moment identity d E_+(S)-n^4
ES,_,_=diff_energy(S,d)
l4=sum(abs(z)**4 for z in hat[1:])
assert abs(l4-(d*ES-n**4)) < 1e-7
# L4 lower floor from Cauchy on nonzero Fourier modes.
assert l4 + 1e-7 >= (d*n-n*n)**2/(d-1)

# Tiny partial-Fourier matrix moment floor check.
# Rows S, columns U, R=K K^*.  Exact convexity floors are tr R^2 >= n m^2 and tr R^3 >= n m^3.
d,P,H=101,17,1
ps=primes_between(P,2*P)
S=[pow(p,-1,d) for p in ps]
U=[(h*pow(p,-1,d))%d for h in range(H,2*H) for p in ps]
n=len(S); m=len(U)
def F(delta):
    return sum(cmath.exp(2j*cmath.pi*(u*delta%d)/d) for u in U)
R=[[F((S[i]-S[j])%d) for j in range(n)] for i in range(n)]
tr2=sum(abs(R[i][j])**2 for i in range(n) for j in range(n)).real
tr3=sum((R[i][j]*R[j][k]*R[k][i]).real for i in range(n) for j in range(n) for k in range(n))
assert tr2 + 1e-8 >= n*m*m
assert tr3 + 1e-8 >= n*m*m*m

print('G994_CHECKER_PASS')
print('energy-floor exponent endpoints:', 7*B0-4, 7*B1-4)
print('Schatten-r=2 operator exponent endpoints:', exponent_r(B0,2), exponent_r(B1,2))
print('Schatten-r=3 operator exponent endpoints:', exponent_r(B0,3), exponent_r(B1,3))
print('r=3 singular-tail count exponent endpoints:', 10*B0-6, 10*B1-6)
for c in cases:
    print('finite',c)
print('centered inverse-prime Parseval/L4 identities: PASS')
