#!/usr/bin/env python3
"""Finite diagnostics for G1062 exact algebra.  Not an infinite proof."""
from math import gcd


def liouville(n: int) -> int:
    assert n >= 1
    x=n
    parity=0
    p=2
    while p*p<=x:
        while x%p==0:
            parity ^= 1
            x//=p
        p += 1 if p==2 else 2
    if x>1:
        parity ^= 1
    return -1 if parity else 1


def mobius(n: int) -> int:
    assert n >= 1
    x=n
    cnt=0
    p=2
    while p*p<=x:
        if x%p==0:
            x//=p
            cnt += 1
            if x%p==0:
                return 0
            while x%p==0:
                x//=p
        p += 1 if p==2 else 2
    if x>1:
        cnt += 1
    return -1 if cnt%2 else 1


def invmod(a,k):
    return pow(a,-1,k)

states=0
pairs=0
for a in range(1,10):
    for k in range(2,35):
        if gcd(a,k)!=1:
            continue
        for c in range(20,240):
            if gcd(a,c)!=1 or gcd(k,c)!=1:
                continue
            r=(c*invmod(a,k))%k
            assert gcd(r,k)==1
            vals=[]
            for n in range(1,c//a+1):
                if n%k != r:
                    continue
                rem=c-a*n
                if rem<=0 or rem%k:
                    continue
                E=rem//k
                if gcd(E,c)!=1 or gcd(n,c)!=1:
                    continue
                muE,mn=mobius(E),mobius(n)
                if muE==0 or mn==0:
                    continue
                F=liouville(n)*liouville(c-a*n)
                R=liouville(2*a*n)*liouville(2*c-2*a*n)
                assert muE*mn == liouville(k)*F
                assert R == liouville(a)*F
                assert muE*mn == liouville(a*k)*R
                assert gcd(n,k)==1
                vals.append((n,E))
                states += 1
            for i in range(len(vals)):
                for j in range(i+1,min(len(vals),i+8)):
                    n,E=vals[i]
                    np,Ep=vals[j]
                    diff=np-n
                    assert diff%k==0
                    rr=diff//k
                    assert Ep==E-a*rr
                    assert Ep*n-E*np == -c*rr
                    pairs += 1

# Find a concrete nonmultiplicativity witness for F_{a,c} on its positive domain.
witness=None
for a in range(1,6):
    for c in range(30,250):
        for u in range(2,20):
            for v in range(2,20):
                if gcd(u,v)!=1 or a*u*v>=c:
                    continue
                Fu=liouville(u)*liouville(c-a*u)
                Fv=liouville(v)*liouville(c-a*v)
                Fuv=liouville(u*v)*liouville(c-a*u*v)
                if Fuv != Fu*Fv:
                    witness=(a,c,u,v,Fuv,Fu*Fv)
                    break
            if witness: break
        if witness: break
    if witness: break
assert witness is not None

# Constant-sequence one-residue mean-square is at natural Y^2/K scale.
ratios=[]
for Y in (2000,5000,12000):
    K=int(Y**0.45)
    total=0
    used=0
    a=1
    c=2*Y+1
    for k in range(K,2*K+1):
        if gcd(k,c)!=1:
            continue
        r=c%k
        cnt=sum(1 for n in range(Y+1,2*Y+1) if n%k==r)
        total += cnt*cnt
        used += 1
    ratio=total/(Y*Y/K)
    ratios.append((Y,K,used,ratio))
    assert 0.05 < ratio < 4.0

print(f"PASS one-residue q=1 identities states={states}")
print(f"PASS Gram/dispersion determinant pairs={pairs}")
print("PASS nonmultiplicativity witness a,c,u,v,F(uv),F(u)F(v)=", witness)
for row in ratios:
    print("constant-sequence saturation Y,K,moduli,ratio=", row)
print("G1062_CHECKER=PASS")
