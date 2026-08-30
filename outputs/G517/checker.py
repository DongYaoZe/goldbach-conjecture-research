from fractions import Fraction
from math import gcd, prod
from cmath import exp, pi


def mu_sqfree(n):
    # all n used here are squarefree; return Möbius sign
    k=0
    p=2
    x=n
    while p*p<=x:
        if x%p==0:
            k+=1; x//=p
            if x%p==0: raise ValueError('not squarefree')
        p += 1
    if x>1: k+=1
    return -1 if k%2 else 1


def phi(n):
    out=n
    x=n
    p=2
    while p*p<=x:
        if x%p==0:
            out=out//p*(p-1)
            while x%p==0: x//=p
        p+=1
    if x>1: out=out//x*(x-1)
    return out


def divisors(n):
    ds=[]
    for d in range(1,n+1):
        if n%d==0: ds.append(d)
    return ds


def inv(a,m):
    if m==1: return 0
    return pow(a,-1,m)


def efrac(fr):
    return exp(2j*pi*float(fr % 1))


def phase(modulus, num):
    if modulus==1:
        return 1+0j
    return efrac(Fraction(num % modulus, modulus))


def is_squarefree(n):
    p=2; x=n
    while p*p<=x:
        if x%(p*p)==0: return False
        p+=1
    return True


def lift_direct(q,a,b,Y=None, nonprim_only=False):
    """Reassembled conductor-lift sum using primitive K_r divisor formula.
    a is semiprime-side unit, b=Nh unit. Common physical weight suppressed.
    """
    z=0j
    for s in divisors(q):
        if nonprim_only and s==1: continue
        if Y is not None and s>Y: continue
        r=q//s
        # L_{q,s}=mu(r)/phi(s) * sum_{t|r} 1/phi(t) e_{r/t}(b * inv(s*a,r/t)*inv(t,r/t))
        for t in divisors(r):
            d=r//t
            if d==1:
                ph=1+0j
            else:
                ph=phase(d, b*inv((s*t*a)%d,d))
            z += Fraction(mu_sqfree(r), phi(s)*phi(t))*ph
    return z


def physical(q,a,b):
    return mu_sqfree(q)*phase(q,b*inv(a%q,q))


def proper(q,a,b):
    z=0j
    for m in divisors(q):
        if m==1: continue
        d=q//m
        ph=1+0j if d==1 else phase(d,b*inv((m*a)%d,d))
        z += Fraction(mu_sqfree(d)*mu_sqfree(m),phi(m))*ph
    return z


def M_Y(m,Y):
    return sum(mu_sqfree(s) for s in divisors(m) if s<=Y)


def truncated_selector(q,a,b,Y):
    # exact formula for lifts 1<s<=Y
    z=0j
    for m in divisors(q):
        if m==1: continue
        lam=1-M_Y(m,Y)
        if lam==0: continue
        d=q//m
        ph=1+0j if d==1 else phase(d,b*inv((m*a)%d,d))
        z += -Fraction(mu_sqfree(q)*lam,phi(m))*ph
    return z


def selector_reciprocity(q,a,b,Y):
    # Same truncated aggregate after factoring the physical q-phase.
    base=physical(q,a,b)
    inner=0j
    for m in divisors(q):
        if m==1: continue
        lam=1-M_Y(m,Y)
        if lam==0: continue
        d=q//m
        if m==1:
            sm=1+0j
        else:
            sm=phase(m,-b*inv(a%m,m)*inv(d%m,m))
        inner += Fraction(lam,phi(m))*sm
    return -base*inner

squarefree_q=[15,21,33,35,39,55,65,77,85,91,105,115,143]
checks=0
maxerr=0.0
for q in squarefree_q:
    assert is_squarefree(q)
    units=[x for x in range(1,q) if gcd(x,q)==1]
    for a in units[:8]:
        for b in units[-8:]:
            z=lift_direct(q,a,b)
            w=physical(q,a,b)
            err=abs(z-w); maxerr=max(maxerr,err); checks+=1
            assert err<2e-10, (q,a,b,z,w)
            zn=lift_direct(q,a,b,nonprim_only=True)
            wp=-proper(q,a,b)
            err=abs(zn-wp); maxerr=max(maxerr,err); checks+=1
            assert err<2e-10
            for Y in (3,5,7,11):
                zt=lift_direct(q,a,b,Y=Y,nonprim_only=True)
                wt=truncated_selector(q,a,b,Y)
                wr=selector_reciprocity(q,a,b,Y)
                for other in (wt,wr):
                    err=abs(zt-other); maxerr=max(maxerr,err); checks+=1
                    assert err<3e-10, (q,a,b,Y,zt,other)

# Exact combinatorial identities for selector coefficients.
comb=0
for m in range(2,300):
    if not is_squarefree(m): continue
    for Y in (3,5,7,11,17,31):
        lhs=sum(mu_sqfree(m//s) for s in divisors(m) if 1<s<=Y)
        rhs=mu_sqfree(m)*(M_Y(m,Y)-1)
        assert lhs==rhs
        if m<=Y:
            assert M_Y(m,Y)==0
            assert 1-M_Y(m,Y)==1
        if all(p>Y for p in divisors(m) if p>1 and all(p%d for d in range(2,int(p**0.5)+1))):
            pass
        comb+=1

# q=3p atom: for 3<Y<p only s=3 is retained and the kernel is not coefficient-small.
atom=[]
for p in (5,7,11,13,17,19,23,29,31,37,41,43):
    q=3*p
    if not is_squarefree(q): continue
    Y=3
    a=1
    b=1
    z=lift_direct(q,a,b,Y=Y,nonprim_only=True)
    expected=-Fraction(1,2)*phase(p,inv(3%p,p))-Fraction(1,2*(p-1))
    assert abs(z-expected)<2e-10
    # Triangle lower bound from dominant 1/2 phase plus the tiny d=1 term.
    lower=0.5-1/(2*(p-1))
    assert abs(z)+1e-12>=lower
    atom.append((p,lower,abs(z)))

print('ALL G517 EXACT CHECKS PASSED')
print('reassembly/selector complex checks:',checks)
print('selector combinatorial checks:',comb)
print('max complex error:',f'{maxerr:.3e}')
print('q=3p fixed-lift atom lower bounds:')
for row in atom[:6]: print(row)
