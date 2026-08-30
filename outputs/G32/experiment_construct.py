# Reconstruct greedy CRT targets for Z<=29 and deterministically test 64-bit Goldbach witnesses.
from math import isqrt

X=50_000

def sieve(n):
    a=bytearray(b'\x01')*(n+1); a[:2]=b'\x00\x00'
    for p in range(2,isqrt(n)+1):
        if a[p]: a[p*p:n+1:p]=b'\x00'*(((n-p*p)//p)+1)
    return [i for i in range(n+1) if a[i]], a
primes, isp=sieve(X)
odd=[p for p in primes if p>2]

def crt_pair(a,m,b,q):
    return a+m*(((b-a)*pow(m,-1,q))%q),m*q

def mr64(n):
    if n<2:return False
    small=[2,3,5,7,11,13,17,19,23,29,31,37]
    for p in small:
        if n%p==0:return n==p
    d=n-1;s=0
    while d%2==0:s+=1;d//=2
    # deterministic for <2^64
    for a in [2,325,9375,28178,450775,9780504,1795265022]:
        if a%n==0:continue
        x=pow(a,d,n)
        if x in (1,n-1):continue
        for _ in range(s-1):
            x=pow(x,2,n)
            if x==n-1:break
        else:return False
    return True

out=[]
for Z in [7,13,29]:
    uncovered=set(odd); chosen=[]
    for q in [p for p in primes if 2<p<=Z]:
        counts={a:0 for a in range(q)}
        for p in uncovered:counts[p%q]+=1
        a=max(counts,key=lambda r:(counts[r],-r))
        hit={p for p in uncovered if p%q==a}; uncovered-=hit
        chosen.append((q,a))
    n0,m=0,2
    for q,a in chosen:n0,m=crt_pair(n0,m,a,q)
    if n0<4:n0+=m
    if n0%2:n0+=m
    witness=None
    for p in primes:
        if p>n0//2:break
        if mr64(n0-p):
            witness=(p,n0-p);break
    out.append(f'Z={Z} M={m} N0={n0} chosen={chosen}')
    out.append(f'Goldbach witness={witness} deterministic64={n0 < 2**64}')
    if witness:
        p,q2=witness
        escapes=[q for q,a in chosen if p%q!=a]
        out.append(f'witness smaller prime p={p} avoids all selected residue classes={len(escapes)==len(chosen)}; escaped_moduli={escapes}')
open('outputs/G32/experiment_construct.txt','w',encoding='utf-8').write('\n'.join(out)+'\n')
print('\n'.join(out))
