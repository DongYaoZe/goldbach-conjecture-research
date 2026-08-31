from fractions import Fraction
from math import gcd

# Exact exponent identities for representative endpoints/interior.
for beta in [Fraction(9,16), Fraction(23,40), Fraction(7,12)]:
    h = beta - Fraction(1,2)
    lam = 2*beta - 1
    nu = Fraction(3,2) - 2*beta
    assert lam == 2*h
    # R=H^2, RG=Q0, P=H Q0, hence H R G=P.
    assert lam + nu == Fraction(1,2)
    assert h + lam + nu == beta
    # p-scale dominates h and even h*r at the compact-strip power level.
    print(f"beta={beta}: h={h}, lambda={lam}, nu={nu}, H*R exponent={h+lam}, G exponent={nu}, H*R*G exponent={h+lam+nu}")

# Fixed-r weighted h x p Cayley rigidity on a toy exact scale:
# if p_i > H, H*G < n, and h1/p1 == h2/p2 mod n, then cross multiplication is exact;
# primality and p_i>H force diagonal.
def check_rigidity(H, primes, n):
    assert H * max(primes) < n
    assert min(primes) > H
    for h1 in range(1, H+1):
        for h2 in range(1, H+1):
            for p1 in primes:
                for p2 in primes:
                    if gcd(p1,n)*gcd(p2,n) != 1:
                        continue
                    inv1 = pow(p1, -1, n)
                    inv2 = pow(p2, -1, n)
                    if (h1*inv1-h2*inv2) % n == 0:
                        assert h1 == h2 and p1 == p2
check_rigidity(5, [11,13,17,19], 101)

# Finite diagnostic for the signed proportional zero-shift ratio kernel.
# This is evidence only, not a proof: values stabilize near a nonzero constant.
def mobius_sieve(N):
    mu=[0]*(N+1); mu[1]=1; lp=[0]*(N+1); primes=[]
    for i in range(2,N+1):
        if lp[i]==0:
            lp[i]=i; primes.append(i); mu[i]=-1
        for p in primes:
            if p>lp[i] or i*p>N: break
            lp[i*p]=p
            mu[i*p]=0 if p==lp[i] else -mu[i]
    return mu

def ratio_kernel(H):
    mu=mobius_sieve(H)
    s=0.0
    for a in range(1,H+1):
        if mu[a]==0: continue
        for b in range(1,H+1):
            if mu[b] and gcd(a,b)==1:
                s += mu[a]*mu[b]/(max(a,b)**2)
    return s
for H in [100,300,1000]:
    print(f"ratio_kernel({H})={ratio_kernel(H):.12f}")

print("PASS: equality exponents and fixed-r hxp Cayley rigidity verified; ratio-kernel values are finite diagnostics only.")
