from __future__ import annotations

import math


def factor_squarefree(n: int) -> list[int]:
    fs=[]; x=n; p=2
    while p*p<=x:
        if x%p==0:
            x//=p; fs.append(p)
            assert x%p != 0
        p+=1
    if x>1: fs.append(x)
    return fs


def mobius(n: int) -> int:
    if n == 1: return 1
    x=n; cnt=0; p=2
    while p*p<=x:
        if x%p==0:
            x//=p; cnt+=1
            if x%p==0: return 0
        p+=1
    if x>1: cnt+=1
    return -1 if cnt%2 else 1


def phi(n: int) -> int:
    z=n; x=n; p=2
    while p*p<=x:
        if x%p==0:
            z=z//p*(p-1)
            while x%p==0: x//=p
        p+=1
    if x>1: z=z//x*(x-1)
    return z


def divisors(fs: list[int]):
    ans=[(1,1)]
    for p in fs:
        ans += [(d*p,-mu) for d,mu in list(ans)]
    return ans


def B_alpha(a: int, alpha: float) -> float:
    return sum(mu*math.log(d) for d,mu in divisors(factor_squarefree(a)) if d<=alpha)


def exact_J(N: int, m: int, alpha: float) -> tuple[int,float]:
    x=math.ceil(m/alpha)-1
    J=0.0
    for k in range(1,x+1):
        if math.gcd(k,N)==1:
            J += mobius(k)/phi(k)*math.log(k/m)
    return x,J


def exact_physical(N: int, m: int, alpha: float) -> float:
    fs=factor_squarefree(m)
    x=math.ceil(m/alpha)-1
    mum=mobius(m)
    return mum*sum(mu*math.log(k/m) for k,mu in divisors(fs) if k<=x and math.gcd(k,N)==1)


def main():
    N=20000
    alpha=N**(1/3)
    examples=[29*31, 3*29*31, 3*7*29*31, 3*29, 3*7*29, 3*11*29, 3*11, 3*11*13]
    print(f"N={N} alpha={alpha:.12f}")
    for m in examples:
        assert m<N and math.gcd(m,N)==1
        fs=factor_squarefree(m)
        lo=[p for p in fs if p<=alpha]
        hi=[p for p in fs if p>alpha]
        a=math.prod(lo); r=math.prod(hi); j=len(hi)
        B=B_alpha(a,alpha)
        P=exact_physical(N,m,alpha)
        x,J=exact_J(N,m,alpha)
        mum=mobius(m)
        C=P-mum*J
        branch=B-mobius(a)*mobius(r)*J
        assert abs(P-B)<1e-10, (m,P,B)
        assert abs(C-branch)<1e-10, (m,C,branch)
        if j==2: assert a<alpha
        print(f"m={m:5d} a={a:3d} r={r:4d} j={j} x={x:3d} B={B:+.9f} J={J:+.9f} C={C:+.9f}")
    print("ALL_CENTERED_PACKET_ASSERTIONS_PASS")

if __name__=='__main__':
    main()
