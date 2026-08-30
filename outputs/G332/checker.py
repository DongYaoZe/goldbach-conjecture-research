from __future__ import annotations
import math
import random
from fractions import Fraction


def factor(n: int):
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


def mobius(n:int)->int:
    if n==1: return 1
    s=1
    for p,e in factor(n):
        if e>1: return 0
        s=-s
    return s


def Lambda(n:int)->float:
    if n<2: return 0.0
    f=factor(n)
    if len(f)==1:
        return math.log(f[0][0])
    return 0.0


def sR(n:int,R:int)->int:
    z=1
    for p,e in factor(n):
        if p<=R:
            z*=p
    return z


def nu(n:int,R:int)->int:
    return mobius(n) if sR(n,R)<=R else 0


def C_y(N:int,h:int,R:int)->float:
    return sum(nu(y,R)*nu(y+h,R)*Lambda(N-y)*Lambda(N-y-h)
               for y in range(1,N-h))


def C_n(N:int,h:int,R:int)->float:
    return sum(Lambda(n)*Lambda(n+h)*nu(N-n-h,R)*nu(N-n,R)
               for n in range(1,N-h))


def lambda_expand(n:int)->float:
    # Lambda(n) = sum_{d k=n} mu(d) log k
    return sum(mobius(d)*math.log(n//d) for d in range(1,n+1) if n%d==0)


def C_expanded(N:int,h:int,R:int)->float:
    total=0.0
    for y in range(1,N-h):
        sy=nu(y,R)*nu(y+h,R)
        if not sy: continue
        a=sum(mobius(d)*math.log(k) for d in range(1,N-y+1)
              if (N-y)%d==0 for k in [(N-y)//d])
        b=sum(mobius(e)*math.log(l) for e in range(1,N-y-h+1)
              if (N-y-h)%e==0 for l in [(N-y-h)//e])
        total += sy*a*b
    return total


def k2_wedge_direct(N:int,h:int,R:int)->float:
    total=0.0
    # select d,e in (N/3,N/2), k=l=2 in the double Lambda convolution
    for d in range(1,N):
        if not (N/3 < d < N/2): continue
        y=N-2*d
        if not (1 <= y < N-h): continue
        e=(N-y-h)//2
        if 2*e != N-y-h or not (N/3 < e < N/2): continue
        total += (math.log(2)**2)*mobius(d)*mobius(e)*nu(y,R)*nu(y+h,R)
    return total


def k2_wedge_formula(N:int,h:int,R:int)->float:
    if h%2: return 0.0
    t=h//2
    total=0.0
    # e=d-t
    for d in range(1,N):
        e=d-t
        if N/3 < d < N/2 and N/3 < e < N/2:
            y=N-2*d
            if y>=1 and y+h<N:
                total += (math.log(2)**2)*mobius(d)*mobius(e)*nu(y,R)*nu(y+h,R)
    return total


def fejer_rhs(a:list[complex],H:int):
    N=len(a)
    D=sum(abs(x)**2 for x in a)
    corr=[]
    for h in range(1,H):
        c=sum(a[j+h]*a[j].conjugate() for j in range(N-h))
        corr.append(c)
    rhs=(N+H)/H*(D+2*sum((1-(h+1)/H)*abs(corr[h]) for h in range(H-1)))
    return abs(sum(a))**2,rhs


def main():
    for N,R in [(120,5),(200,7),(300,11)]:
        for h in range(1,16):
            a=C_y(N,h,R); b=C_n(N,h,R); c=C_expanded(N,h,R)
            assert abs(a-b)<1e-9
            assert abs(a-c)<1e-8
            if h%2==0:
                assert abs(k2_wedge_direct(N,h,R)-k2_wedge_formula(N,h,R))<1e-10
        # odd h: at most two choices for which member is an even prime power, times O(log_2 N)
        for h in range(1,16,2):
            count=sum(1 for n in range(1,N-h) if Lambda(n) and Lambda(n+h))
            assert count <= 2*(int(math.log(N,2))+1)
        # diagonal D <= log N * psi(N) termwise because Lambda(n)^2 <= log(N) Lambda(n)
        D=sum((nu(y,R)*Lambda(N-y))**2 for y in range(1,N))
        psi=sum(Lambda(n) for n in range(1,N))
        assert D <= math.log(N)*psi + 1e-9
        a=[complex(nu(y,R)*Lambda(N-y)) for y in range(1,N)]
        lhs,rhs=fejer_rhs(a,min(12,len(a)))
        assert lhs <= rhs + 1e-8
        print(f'N={N} R={R}: identities/parity/k=2/Fejer/diagonal PASS; D={D:.3f}, logN*psi={math.log(N)*psi:.3f}')

    # theorem-interface atom budget: proposed S131 total budget / near-trivial per-shift NL
    # ratio = H/L^(3+2delta). At minimal K=4+2delta this is exactly L.
    for delta in [Fraction(1,4),Fraction(1,2),Fraction(1,1)]:
        K=4+2*delta
        exponent=K-3-2*delta
        assert exponent==1
        print(f'delta={delta}: minimal K={K}; near-trivial NL atoms permitted by S131 budget scale as L^{exponent}=L')

    # Robust autocorrelation atom toy model: pair-copy blocks create a large prescribed h0
    # while generic other short shifts cancel. This checks that positive-definiteness of an
    # autocorrelation does not itself force singleton control from an l1_h average.
    rng=random.Random(332)
    Ntoy=120000; h0=2; Htoy=120
    f=[0]*Ntoy
    block=2*h0
    for b in range(0,Ntoy-block+1,block):
        eps=[1 if rng.getrandbits(1) else -1 for _ in range(h0)]
        for r,e in enumerate(eps):
            f[b+r]=e; f[b+h0+r]=e
    cor=[]
    for h in range(1,Htoy):
        cor.append(sum(f[n]*f[n+h] for n in range(Ntoy-h)))
    print(f'toy autocorrelation: C_h0={cor[h0-1]}, N={Ntoy}, sum_abs_short={sum(abs(x) for x in cor)}')
    assert cor[h0-1] > Ntoy/3
    assert sum(abs(x) for x in cor) < Ntoy*20

    print('ALL CHECKS PASS')

if __name__=='__main__':
    main()
