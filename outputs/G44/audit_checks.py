from math import gcd, ceil


def mobius(n):
    m=n; p=2; s=0
    while p*p<=m:
        if m%p==0:
            m//=p; s+=1
            if m%p==0: return 0
            while m%p==0: m//=p
        p += 1 if p==2 else 2
    if m>1: s+=1
    return -1 if s%2 else 1

def phi(n):
    r=n; m=n; p=2
    while p*p<=m:
        if m%p==0:
            r-=r//p
            while m%p==0: m//=p
        p += 1 if p==2 else 2
    if m>1: r-=r//m
    return r

def divisors(n):
    return [d for d in range(1,n+1) if n%d==0]

def is_squarefree(n):
    return mobius(n)!=0

# 1. mu(k)mu(kd)=mu^2(kd)mu(d)
for k in range(1,120):
    for d in range(1,120):
        assert mobius(k)*mobius(k*d) == (mobius(k*d)**2)*mobius(d)

# 2. squarefree expansion and b=gc factorization equivalence
for d in range(1,100):
    if not is_squarefree(d):
        continue
    for k in range(1,150):
        lhs = mobius(d*k)**2
        rhs = sum(mobius(b) for b in range(1,80) if (d*k)%(b*b)==0)
        # b^2|dk implies b<=sqrt(dk), so 80 is enough in this range only when dk<6400
        if d*k < 6400:
            assert lhs == rhs
        for b in range(1,80):
            if mobius(b)==0:
                continue
            g=gcd(b,d); c=b//g
            assert gcd(c,d)==1
            assert ((d*k)%(b*b)==0) == (k%(g*c*c)==0)
            if (d*k)%(b*b)==0:
                q=d*g*c*c
                # q is lcm(d,b^2)
                l=d*(b*b)//gcd(d,b*b)
                assert q==l

# 3. phi identity and g-collapse
for d in range(1,120):
    if not is_squarefree(d): continue
    for c in range(1,50):
        if not is_squarefree(c) or gcd(c,d)!=1: continue
        s=0.0
        for g in divisors(d):
            s += mobius(g)/phi(d*g*c*c)
            assert phi(d*g*c*c)==phi(d)*g*c*phi(c)
        target=1/(d*c*phi(c))
        assert abs(s-target)<1e-12

# 4. exact H-block endpoint equivalence, including nonintegral H
for N in range(50,130):
    for d in range(1,N):
        for g in divisors(d):
            if not is_squarefree(d) or not is_squarefree(g): continue
            for c in range(1,8):
                if not is_squarefree(c) or gcd(c,d)!=1: continue
                q=d*g*c*c
                for H in (3,4,5.5,8.25,13):
                    ell_direct=[]
                    for ell in range(1,N+1):
                        k=g*c*c*ell
                        if H<=k<2*H and d*k<N:
                            ell_direct.append(ell)
                    L=max(0,N-2*d*H); U=N-d*H
                    ell_ap=[]
                    for n in range(1,N):
                        if L < n <= U and (n-N)%q==0:
                            ell=(N-n)//q
                            if ell>=1:
                                ell_ap.append(ell)
                    assert sorted(ell_direct)==sorted(ell_ap), (N,d,g,c,H,ell_direct,ell_ap)

# 5. representation multiplicity of q <= tau_3(q) (brute bounded triples)
def tau3(n):
    count=0
    for a in divisors(n):
        m=n//a
        count += len(divisors(m))
    return count

for q in range(1,400):
    reps=[]
    for d in range(1,q+1):
        if not is_squarefree(d): continue
        for g in divisors(d):
            if not is_squarefree(g): continue
            for c in range(1,int(q**0.5)+2):
                if not is_squarefree(c) or gcd(c,d)!=1: continue
                if d*g*c*c==q:
                    reps.append((d,g,c))
    assert len(reps)<=tau3(q), (q,len(reps),tau3(q),reps)

print('all finite audit checks passed')
