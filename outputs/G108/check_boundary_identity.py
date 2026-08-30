from math import prod


def primes_of(n):
    ps=[]
    x=n
    p=2
    while p*p<=x:
        if x%p==0:
            ps.append(p)
            while x%p==0:
                x//=p
        p += 1 if p==2 else 2
    if x>1: ps.append(x)
    return ps


def squarefree(n):
    x=n
    p=2
    while p*p<=x:
        if x%(p*p)==0: return False
        p += 1 if p==2 else 2
    return True


def divisors_squarefree(n):
    ps=primes_of(n)
    ds=[1]
    for p in ps:
        ds += [d*p for d in list(ds)]
    return sorted(ds)


def mu_sf(n):
    assert squarefree(n)
    return -1 if len(primes_of(n))%2 else 1


def add(v,w,scale=1):
    out=dict(v)
    for q,c in w.items():
        out[q]=out.get(q,0)+scale*c
        if out[q]==0: del out[q]
    return out


def logvec(n,scale=1):
    return {q:scale for q in primes_of(n)}


def H_direct(m,a):
    v={}
    for d in divisors_squarefree(m):
        if d>a:
            v=add(v,logvec(d),scale=-mu_sf(d))
    return v


def H21(m,a,p):
    assert p in primes_of(m)
    r=m//p
    v={}
    tail=sum(mu_sf(e) for e in divisors_squarefree(r) if e*p>a)  # e>a/p exactly
    if tail:
        v[p]=tail
    for e in divisors_squarefree(r):
        if e<=a and e*p>a:   # a/p < e <= a exactly
            v=add(v,logvec(e),scale=mu_sf(e))
    return {q:c for q,c in v.items() if c}


def H22(m,a,p):
    r=m//p
    v={}
    low=sum(mu_sf(e) for e in divisors_squarefree(r) if e*p<=a) # e<=a/p
    if low:
        v[p]=-low
    for e in divisors_squarefree(r):
        if e<=a and e*p>a:
            v=add(v,logvec(e),scale=mu_sf(e))
    return {q:c for q,c in v.items() if c}


checks=0
endpoint_checks=0
for m in range(6,5001):
    if not squarefree(m) or len(primes_of(m))<2:
        continue
    for a in range(2,31):
        direct=H_direct(m,a)
        for p in primes_of(m):
            if p>a:
                continue
            r=m//p
            assert r>1
            h21=H21(m,a,p)
            h22=H22(m,a,p)
            assert h21==direct,(m,a,p,direct,h21)
            assert h22==direct,(m,a,p,direct,h22)
            checks += 1
            for e in divisors_squarefree(r):
                h=r//e
                # d=e orientation has complementary modulus p*h.
                assert (e>a) == (m > a*(p*h))
                # d=p*e orientation has complementary modulus h.
                assert (p*e>a) == (m > a*h)
                boundary=(e<=a and p*e>a)
                assert boundary == (p*e>a and p*e<=p*a)
                if boundary:
                    assert a < p*e <= p*a
                endpoint_checks += 1

# Demonstrate non-uniqueness / multiplicity if one sums the complete identity over all small p.
examples=[]
for m,a in [(15,10),(30,10),(210,20)]:
    small=[p for p in primes_of(m) if p<=a]
    direct=H_direct(m,a)
    reps=[(p,H21(m,a,p)) for p in small]
    summed={}
    for _,v in reps:
        summed=add(summed,v)
    multiplied={q:len(small)*c for q,c in direct.items()}
    assert summed==multiplied
    # Count boundary representations of each high divisor d=pe.
    bmult={}
    for p in small:
        r=m//p
        for e in divisors_squarefree(r):
            if e<=a and p*e>a:
                d=p*e
                bmult[d]=bmult.get(d,0)+1
    examples.append((m,a,small,direct,summed,bmult))

print(f"exact identity checks: {checks}")
print(f"endpoint equivalence checks: {endpoint_checks}")
print("all exhaustive checks passed")
for ex in examples:
    print("example",ex)
