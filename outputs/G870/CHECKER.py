from math import gcd, isclose, sqrt
from cmath import exp, pi


def e(x):
    return exp(2j*pi*x)


def inv(a,m):
    return pow(a,-1,m)


def kloosterman(m,n,d):
    return sum(e((m*inv(x,d)+n*x)/d) for x in range(1,d) if gcd(x,d)==1)


def ramanujan(n,d):
    return sum(e(n*x/d) for x in range(1,d+1) if gcd(x,d)==1)


def mobius_squarefree(d):
    p=0
    n=d
    q=2
    while q*q<=n:
        if n%q==0:
            n//=q; p+=1
            if n%q==0: return 0
        q+=1
    if n>1: p+=1
    return -1 if p%2 else 1


def divisors(n):
    return [d for d in range(1,n+1) if n%d==0]

checks=0

# 1. Exact finite Kloosterman completion and scaling, including composite squarefree levels.
for d in [5,7,11,15,21,33,35]:
    for u in range(1,d):
        if gcd(u,d)!=1: continue
        for m in range(1,min(d,8)):
            lhs=e((m*inv(u,d))/d)
            rhs=sum(kloosterman(m,a,d)*e(-a*u/d) for a in range(d))/d
            assert abs(lhs-rhs)<1e-9
            checks+=1
            for C in range(1,d):
                if gcd(C,d)!=1: continue
                a=(2*m+1)%d
                assert abs(kloosterman(C*m,a,d)-kloosterman(m,(C*a)%d,d))<1e-9
                checks+=1

# 2. Ramanujan baseline requires h to be a unit mod d.
unit_baseline=0
nonunit_guard=0
for d in [15,21,33,35,55]:
    mu=mobius_squarefree(d)
    for C in range(1,d):
        if gcd(C,d)!=1: continue
        for h in range(1,d):
            val=ramanujan(C*h,d)
            if gcd(h,d)==1:
                assert abs(val-mu)<1e-9
                unit_baseline+=1
            else:
                if abs(val-mu)>1e-9:
                    nonunit_guard+=1
assert nonunit_guard>0

# 3. Centered additive Parseval on the unit group.
for d in [5,7,11,15,21]:
    units=[r for r in range(d) if gcd(r,d)==1]
    # deterministic complex test data on units
    F={r: complex((3*r+1)%7-3,(5*r+2)%9-4) for r in units}
    T=sum(F.values())
    mean=T/len(units)
    Fc={r:F[r]-mean for r in units}
    B=[]
    for a in range(d):
        B.append(sum(Fc[r]*e(-a*r/d) for r in units))
    lhs=sum(abs(z)**2 for z in B)
    rhs=d*sum(abs(Fc[r])**2 for r in units)
    assert isclose(lhs,rhs,rel_tol=1e-10,abs_tol=1e-8)
    assert abs(B[0])<1e-9
    checks+=1

# 4. Cell isolation geometry: ratio 3/2 in b and h gives x-range ratio 3/2 < 2,
# so the c=d interval and every c=kd, k>=2 interval are disjoint.
for b0 in [1,3,10,100]:
    for h0 in [1,4,20]:
        b1=1.5*b0; h1=1.5*h0
        xlo=sqrt(b0*h0)
        xhi=sqrt(b1*h1)
        assert xhi/xlo < 2
        assert xhi/2 < xlo
        checks+=1

# 5. Repaired aggregate baseline divisor ledger: sum_d 1/phi(r/d) * P^2 H/d
# equals P^2 H/r * sum_{v|r} v/phi(v). Check exact algebra numerically.
def phi(n):
    return sum(1 for a in range(1,n+1) if gcd(a,n)==1)
for r in [15,21,35,105]:
    P2=123.0; H=17.0
    lhs=sum((P2*H/d)/phi(r//d) for d in divisors(r))
    rhs=(P2*H/r)*sum(v/phi(v) for v in divisors(r))
    assert isclose(lhs,rhs,rel_tol=1e-12,abs_tol=1e-12)
    checks+=1

print('G870_CHECK=PASS')
print('finite_identity_checks=',checks)
print('unit_ramanujan_checks=',unit_baseline)
print('nonunit_counterexamples_to_mu_baseline=',nonunit_guard)
print('diagnostic_only=True')
