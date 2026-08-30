from __future__ import annotations
import math
from math import gcd, isqrt


def mobius(n: int) -> int:
    x=n; mu=1; p=2
    while p*p<=x:
        if x%p==0:
            x//=p; mu=-mu
            if x%p==0: return 0
            while x%p==0: x//=p
        p += 1 if p==2 else 2
    if x>1: mu=-mu
    return mu


def kappa(n: int) -> int:
    return sum(mobius(d)*mobius(n//d) for d in range(1,n+1) if n%d==0)


def phi(n: int) -> int:
    x=n; out=n; p=2
    while p*p<=x:
        if x%p==0:
            while x%p==0: x//=p
            out -= out//p
        p += 1 if p==2 else 2
    if x>1: out -= out//x
    return out


def primes_upto(n: int):
    s=bytearray(b'\x01')*(n+1)
    if n>=0: s[0]=0
    if n>=1: s[1]=0
    for p in range(2,isqrt(n)+1):
        if s[p]:
            s[p*p:n+1:p]=b'\x00'*(((n-p*p)//p)+1)
    return [i for i in range(2,n+1) if s[i]]

# Algebraic checks: convolution, repeated prime powers, and no hidden (u,v)=1 condition.
for n in range(1,300):
    conv=sum(mobius(u)*mobius(v) for u in range(1,n+1) for v in [n//u] if n%u==0)
    assert conv==kappa(n)
assert (kappa(2),kappa(4),kappa(8),kappa(9)) == (-2,1,0,1)
assert kappa(4) == mobius(2)*mobius(2) == 1

# Coprimality factors exactly, without squarefreeness of a.
for a in range(1,50):
    for m in range(1,35):
        for f in range(1,35):
            assert (gcd(m*f,a)==1) == (gcd(m,a)==1 and gcd(f,a)==1)

# Hard hyperbola split covers every convolution pair once and keeps the p^2 diagonal.
for n in range(1,200):
    left=right=0
    for u in range(1,n+1):
        if n%u: continue
        v=n//u
        term=mobius(u)*mobius(v)
        if u<=v: left += term
        else: right += term
    assert left+right==kappa(n)

# Concrete fixed-small-M principal counterexample to the literal universal Route142 wording.
# Use a refined dyadic M~2 cell whose smooth m-weight isolates m=3 (kappa(3)=-2).
# Put f in [N/9,N/8], so mf is macroscopic and N-mf is also macroscopic.
# For prime reduced moduli a~sqrt(N), the raw log-lift principal has one sign and
# magnitude sum log(b)*log(f)/log(3f)/phi(a), with b=(N-3f)/a.
for N in (20000, 80000):
    A=isqrt(N)
    ps=[p for p in primes_upto(2*A+10) if A<=p<=2*A and N%p and p!=3]
    total=0.0
    for a in ps:
        subtotal=0.0
        for f in range(N//9, N//8+1):
            if gcd(3*f,a)==1:
                b=(N-3*f)/a
                assert b>1
                subtotal += abs(kappa(3))*math.log(b)*math.log(f)/math.log(3*f)
        total += subtotal/(a-1)
    print(f'N={N} A={A} reduced-prime-moduli={len(ps)} small-M-principal={total:.6f} principal/N={total/N:.6g} principal/(N/log^3 N)={total/(N/math.log(N)**3):.3f}')
    assert total > N/(math.log(N)**2), (N,total)

print('kappa/coprimality/hyperbola checks PASS')
print('literal universal-small-M claim FAILS by fixed m=3 central/macroscopic principal model')
