from math import isqrt
LIMIT=1_000_000

def sieve(n):
    a=bytearray(b'\x01')*(n+1); a[:2]=b'\x00\x00'
    for p in range(2,isqrt(n)+1):
        if a[p]: a[p*p:n+1:p]=b'\x00'*(((n-p*p)//p)+1)
    return [i for i in range(n+1) if a[i]]
primes=sieve(LIMIT)

def mr64(n):
    if n<2:return False
    for p in [2,3,5,7,11,13,17,19,23,29,31,37]:
        if n%p==0:return n==p
    d=n-1;s=0
    while d%2==0:s+=1;d//=2
    for b in [2,325,9375,28178,450775,9780504,1795265022]:
        if b%n==0:continue
        x=pow(b,d,n)
        if x in (1,n-1):continue
        for _ in range(s-1):
            x=pow(x,2,n)
            if x==n-1:break
        else:return False
    return True

def crt(a,m,b,q):
    return a+m*(((b-a)*pow(m,-1,q))%q),m*q

def first_witness(N):
    for p in primes:
        if p>N//2: break
        if mr64(N-p): return p,N-p
    return None

a,m=68,210
used={3,5,7}
next_qs=[q for q in primes if q>7]
rows=[]
for step in range(13):
    if a>=2**64:
        rows.append(f'step={step} stop: N={a} exceeds deterministic 64-bit range')
        break
    w=first_witness(a)
    rows.append(f'step={step} M={m} N={a} witness={w}')
    if not w:
        rows.append(f'no witness found with p<={LIMIT}; not a counterexample claim')
        break
    p,r=w
    q=next(q for q in next_qs if q not in used)
    used.add(q)
    a,m=crt(a,m,p%q,q)
    if a<4:a+=m
    rows.append(f'  kill witness using q={q}: N≡{p%q} mod {q}; newN={a}; quotient={(a-p)//q}; exact_division={(a-p)%q==0}')
open('outputs/G32/experiment_hydra.txt','w',encoding='utf-8').write('\n'.join(rows)+'\n')
print('\n'.join(rows))
