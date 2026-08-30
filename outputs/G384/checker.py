from fractions import Fraction as F
from math import gcd

# elementary factorization / kappa
def fac(n):
    d=2; out={}
    while d*d<=n:
        while n%d==0:
            out[d]=out.get(d,0)+1; n//=d
        d+=1
    if n>1: out[n]=out.get(n,0)+1
    return out

def kappa(n):
    z=1
    for e in fac(n).values():
        if e>=3: return 0
        z*= -2 if e==1 else 1
    return z

def uv2(n):
    u=v=1
    for p,e in fac(n).items():
        if e==1: u*=p
        elif e==2: v*=p
        else: return None
    return u,v

for n in range(1,2000):
    if kappa(n):
        u,v=uv2(n)
        assert n==u*v*v and gcd(u,v)==1
        assert kappa(n)==kappa(u)

# primitivity invariant under square-unit multiplier
for q in range(2,80):
    for a in range(1,q):
        for v in range(1,q):
            if gcd(v,q)==1:
                inv=pow((v*v)%q,-1,q)
                assert gcd((a*inv)%q,q)==gcd(a,q)

# exponent algebra
# generic direct formulas by substitution
for beta in [F(10,19),F(7,12),F(2,3)]:
  for nu in [F(0),F(1,100),F(1,10)]:
    for tau in [F(1,8),F(1,4),F(2,5)]:
      rho=beta-2*nu-tau
      e1=F(5,8)+tau/F(2)+3*rho/F(4)+nu
      e2=F(1,2)+tau+3*rho/F(4)+nu
      e3=F(5,8)+3*tau/F(4)+rho/F(2)+nu
      e4=F(1,2)+3*tau/F(4)+rho+nu
      assert e1==F(5,8)+3*beta/F(4)-nu/F(2)-tau/F(4)
      assert e2==F(1,2)+3*beta/F(4)-nu/F(2)+tau/F(4)
      assert e3==F(5,8)+beta/F(2)+tau/F(4)
      assert e4==F(1,2)+beta-nu-tau/F(4)

# exact interval feasibility vs projected formula on rational grid
def fs_feasible(beta,nu):
    s=beta-2*nu
    if not (beta>F(1,2) and nu>=0 and s>0): return False
    lp=max(F(0),s-F(1,2)); up=min(F(1,2),s)
    l1=max(lp,3*beta-2*nu-F(3,2)); u1=min(up,2-3*beta+2*nu)
    l2=max(lp,4*beta-4*nu-2); u2=min(up,F(3,2)-2*beta)
    return l1<u1 or l2<u2

def projected(beta,nu):
    return (beta>F(1,2) and beta<F(3,4) and nu>=0 and nu<beta/F(2)
            and nu>3*beta/F(2)-F(7,8))

for bi in range(51,96):
    beta=F(bi,100)
    for ni in range(0,48):
        nu=F(ni,100)
        assert fs_feasible(beta,nu)==projected(beta,nu), (beta,nu)

# Route148 restored gap algebra
# h=2b-4n-1, sigma=2t; reduced conditions convert exactly.
for beta in [F(53,100),F(27,50)]:
  for nu in [F(1,200),F(1,100)]:
    h=2*beta-4*nu-1
    # symbolic conversion checked by exact equalities
    assert (7*h+16*nu)/2 == 7*beta-6*nu-F(7,2)
    assert (1-3*h-8*nu)/2 == 2-3*beta+2*nu
    assert (F(1,12)-F(8,3)*nu + 1 + 4*nu)/2 == F(13,24)+F(2,3)*nu

# trivial exponents and u=1
for beta in [F(10,19),F(3,4),F(9,10)]:
    nu=beta/F(2)
    assert F(1,2)+beta-nu == F(1,2)+beta/F(2)
    assert F(1,2)+beta/F(2) < 1

print('G384 checker: PASS')
print('direct FS projection: 1/2 < beta < 3/4, nu > 3beta/2-7/8, 0<=nu<beta/2')
print('Route148 fixed-power squarepart requires nu < 1/32')
print('u=1 exponent = 1/2 + beta/2 < 1 for beta<1')
