from __future__ import annotations
import math


def mobius(n: int) -> int:
    y=n; s=1; p=2
    while p*p<=y:
        if y%p==0:
            y//=p
            if y%p==0:
                return 0
            s=-s
            while y%p==0:
                y//=p
        p+=1
    if y>1:
        s=-s
    return s


def is_prime(n: int) -> bool:
    if n<2: return False
    if n%2==0: return n==2
    q=3
    while q*q<=n:
        if n%q==0: return False
        q+=2
    return True


def von_mangoldt(n: int) -> float:
    if n<2: return 0.0
    if is_prime(n): return math.log(n)
    p=2
    while p*p<=n:
        if is_prime(p):
            v=p*p
            while v<n:
                v*=p
            if v==n:
                return math.log(p)
        p+=1
    return 0.0


def compare(N: int, alpha: float):
    K=(N-1)/alpha
    tri=0.0
    rect=0.0
    wedge=[]
    for k in range(1, math.ceil(K)):
        if not (k<K):
            continue
        for n in range(1,N):
            if (N-n)%k:
                continue
            w=mobius(k)*von_mangoldt(n)*mobius(N-n)*math.log(k/(N-n))
            rect += w
            if n < N-alpha*k:
                tri += w
            elif abs(w)>1e-15:
                wedge.append((k,n,w))
    return tri,rect,rect-tri,wedge


def main():
    cases=[(18,2.5),(24,3.0),(30,2.5),(42,2.5),(60,3.0)]
    for N,alpha in cases:
        tri,rect,diff,wedge=compare(N,alpha)
        print(f'N={N} alpha={alpha} tri={tri:.15g} rect={rect:.15g} wedge={diff:.15g}')
        print('  nonzero omitted-wedge terms:', wedge[:8])

if __name__=='__main__':
    main()
