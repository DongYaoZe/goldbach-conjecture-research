from fractions import Fraction as F
from math import log

# Exact ledger checks.
C0 = F(1,2)+1+1+2+1-1
assert C0 == F(9,2)

def prescribed(J):
    return F(1,2)+1+2+1-1-J
assert prescribed(4) == F(-1,2)
assert prescribed(5) == F(-3,2)
assert prescribed(5) < -1

# Route117 -> G598 central-share transfer: for L>4, 1/(4 L^7) > 1/L^8.
for L in [5,10,100,1000]:
    assert 1/(4*L**7) > 1/L**8

# Finite diagnostic of the grouped Vaughan identity.
def mobius(n):
    x=n; p=2; sign=1
    while p*p<=x:
        if x%p==0:
            x//=p; sign=-sign
            if x%p==0:
                return 0
            while x%p==0:
                x//=p
        p+=1
    if x>1: sign=-sign
    return sign

def von_mangoldt(n):
    # exact enough for integer prime powers: log(p); compare floating sums with tolerance
    x=n
    for p in range(2,int(n**0.5)+2):
        if x%p==0:
            t=x
            while t%p==0: t//=p
            if t==1:
                return log(p)
            return 0.0
    return log(n) if n>=2 else 0.0

def divisors(n):
    return [d for d in range(1,n+1) if n%d==0]

def M(r,U):
    return sum(mobius(d) for d in divisors(r) if d<=U)

for n in range(2,501):
    U=max(1,int(n**0.4))
    V=max(1,int(n**0.625))
    left=0.0
    for d in divisors(n):
        if d>U: continue
        for ell in divisors(n//d):
            if ell>V: continue
            k=n//(d*ell)
            if d*ell*k==n:
                left += mobius(d)*von_mangoldt(ell)
    right=sum(von_mangoldt(ell)*M(n//ell,U) for ell in divisors(n) if ell<=V)
    assert abs(left-right)<1e-9, (n,left,right)

print('G603 exact/finite diagnostics: PASS')
print('C0=', C0, 'J5 exponent=', prescribed(5))
