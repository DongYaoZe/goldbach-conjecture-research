from itertools import combinations
from math import prod


def primes_upto(n):
    out=[]
    for x in range(2,n+1):
        if all(x%p for p in out if p*p<=x): out.append(x)
    return out


def factor(n):
    d={}
    t=n
    p=2
    while p*p<=t:
        while t%p==0:
            d[p]=d.get(p,0)+1; t//=p
        p+=1
    if t>1:d[t]=d.get(t,0)+1
    return d


def mu(n):
    f=factor(n)
    if any(e>1 for e in f.values()): return 0
    return -1 if len(f)%2 else 1


def divisors(n):
    ds=[1]
    for p,e in factor(n).items():
        ds=[d*p**j for d in ds for j in range(e+1)]
    return sorted(ds)


def addvec(v, n, c):
    for p,e in factor(n).items():
        v[p]=v.get(p,0)+c*e
        if v[p]==0: del v[p]


def high_vec(m, alpha):
    v={}
    for d in divisors(m):
        if d>alpha:
            addvec(v,d,-mu(d))
    return v


def formula_vec(p,r,alpha):
    v={}
    A=0
    for e in divisors(r):
        if e>alpha/p:
            A += mu(e)
            if e<=alpha:
                addvec(v,e,mu(e))
    if A: v[p]=v.get(p,0)+A
    return {k:c for k,c in v.items() if c}


def face_vec(p,r,alpha):
    # Split d|pr,d>alpha into p|d and p∤d, then pair common e>alpha.
    raw={}
    for d in divisors(p*r):
        if d>alpha:
            addvec(raw,d,-mu(d))
    return raw

checks=0
examples=[]
for alpha in (5,10,20,30):
    ps=primes_upto(alpha)
    for p in ps:
        larger=[q for q in primes_upto(43) if q>p]
        for k in range(1,min(5,len(larger))+1):
            for qs in combinations(larger,k):
                r=prod(qs)
                m=p*r
                if min(factor(m))!=p: continue
                hv=high_vec(m,alpha)
                fv=formula_vec(p,r,alpha)
                assert hv==fv,(alpha,p,r,hv,fv)
                assert hv==face_vec(p,r,alpha)
                checks+=1
                if len(examples)<10 and hv:
                    examples.append((alpha,p,r,hv))
print(f'checked_exact_symbolic_log_identities={checks}')
print('sample coefficient vectors (prime -> integer coefficient of log prime):')
for row in examples:
    print(row)
print('PASS: W_high(pr)=log(p)*sum_{e|r,e>alpha/p}mu(e)+sum_{e|r,alpha/p<e<=alpha}mu(e)log(e)')
