from fractions import Fraction as F
from math import isqrt, log


def mobius(n):
    if n == 1:
        return 1
    x=n; k=0; p=2
    while p*p<=x:
        if x%p==0:
            x//=p; k+=1
            if x%p==0:
                return 0
            while x%p==0:
                x//=p
        p += 1 if p==2 else 2
    if x>1: k+=1
    return -1 if k%2 else 1


def kappa(n):
    # exact Dirichlet convolution mu*mu
    s=0
    for d in range(1,isqrt(n)+1):
        if n%d==0:
            e=n//d
            s += mobius(d)*mobius(e)
            if d!=e:
                s += mobius(e)*mobius(d)
    return s


def factor(n):
    fs={}; x=n; p=2
    while p*p<=x:
        while x%p==0:
            fs[p]=fs.get(p,0)+1; x//=p
        p += 1 if p==2 else 2
    if x>1: fs[x]=fs.get(x,0)+1
    return fs


def cube_free_uv2(n):
    fs=factor(n)
    if any(e>=3 for e in fs.values()):
        return None
    u=v=1
    for p,e in fs.items():
        if e==1: u*=p
        elif e==2: v*=p
    return u,v

# 1. kappa support, unique u v^2 form, and coefficient formula.
for n in range(1,5001):
    kap=kappa(n); uv=cube_free_uv2(n)
    if uv is None:
        assert kap==0, (n,kap)
    else:
        u,v=uv
        assert n==u*v*v
        assert mobius(u)!=0 and mobius(v)!=0
        assert __import__('math').gcd(u,v)==1
        expected=(-2)**len(factor(u))
        assert kap==expected,(n,kap,expected,u,v)

# 2. Prime-only logarithmic identity checked coefficientwise exactly:
# for squarefree u>1, each kappa(u/p) is the same and sum log p = log u.
for u in range(2,5001):
    fs=factor(u)
    if any(e!=1 for e in fs.values()):
        continue
    lhs=kappa(u)
    vals=[kappa(u//p) for p in fs]
    assert len(set(vals))==1
    # Avoid floating equality for logs: identity reduces algebraically to
    # lhs == -2*kappa(u/p) because sum_p log p = log u.
    rhs=-2*vals[0]
    assert lhs==rhs,(u,lhs,rhs)

# 3. Exact exponent witness alpha=1/2, beta=8/15.
aw=F(1,2); bw=F(8,15)
def E1w(tau): return F(11,10)*aw+bw-tau/F(5,1)
def E2w(tau): return aw+bw-tau/F(12,1)
assert F(10,19)<bw<F(13,24)
assert E1w(aw)==F(59,60)
assert E2w(aw)==F(119,120)
assert max(E1w(aw),E2w(aw))<1
assert E1w(aw/2)==F(31,30)
assert E2w(aw/2)==F(81,80)
assert E1w(aw/2)>1 and E2w(aw/2)>1

# 4. Correct favorable threshold for the witness.
T1=F(11,2)*aw+5*bw-5
T2=12*(aw+bw-1)
assert T1==F(5,12)
assert T2==F(2,5)
assert max(T1,T2)==F(5,12)
assert max(T1,T2)/aw==F(5,6)

# 5. General lower-endpoint identity on an exact rational grid.
for aa in [F(1,2),F(11,20),F(3,5),F(2,3)]:
    for d in [F(0),F(1,20),F(1,10)]:
        if d>=aa: continue
        for bb in [F(1,2),F(8,15),F(3,5)]:
            for eta in [F(0),F(1,50)]:
                for nu in [F(0),F(1,40)]:
                    tau=(aa-d)/2
                    e1=F(11,10)*aa+bb-F(21,10)*d-eta-nu-tau/F(5,1)
                    e2=aa+bb-2*d-eta-nu-tau/F(12,1)
                    assert e1==aa+bb-2*d-eta-nu
                    assert e2==F(23,24)*aa+bb-F(47,24)*d-eta-nu
                    assert e1-e2==(aa-d)/24

print('G352 checker: PASS')
print('witness top exponents:', E1w(aw), E2w(aw))
print('witness lower exponents:', E1w(aw/2), E2w(aw/2))
print('witness favorable tau threshold:', max(T1,T2), '= Q^', max(T1,T2)/aw)
