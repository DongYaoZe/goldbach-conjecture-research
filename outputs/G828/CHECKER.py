import cmath, math, random

def units(d):
    return [x for x in range(d) if math.gcd(x,d)==1]

def inv(x,d):
    return pow(x,-1,d)

def e(x):
    return cmath.exp(2j*math.pi*x)

def kl(m,n,d):
    return sum(e((m*inv(x,d)+n*x)/d) for x in units(d))

def ram(a,d):
    return sum(e(a*x/d) for x in units(d))

def close(a,b,eps=1e-8):
    return abs(a-b) <= eps*(1+abs(a)+abs(b))

checks=0
for d in [5,7,15,21,35]:
    us=units(d)
    for C in us[:min(4,len(us))]:
        for h in us[:min(4,len(us))]:
            for u in us[:min(5,len(us))]:
                lhs=e((C*h*inv(u,d))/d)
                rhs=sum(kl(C*h,a,d)*e((-a*u)/d) for a in range(d))/d
                assert close(lhs,rhs), (d,C,h,u,lhs,rhs)
                checks += 1
            for a in range(d):
                assert close(kl(C*h,a,d),kl(h,(C*a)%d,d)), (d,C,h,a)
                checks += 1

# Exact unit-baseline decomposition and centered Parseval.
rng=random.Random(828)
for d in [5,7,15,21]:
    us=units(d)
    F={r: complex(rng.randint(-3,5),rng.randint(-2,4)) for r in us}
    T=sum(F.values())
    phi=len(us)
    def B(a):
        return sum(F[r]*e((-a*r)/d) for r in us)
    def Bc(a):
        return sum((F[r]-T/phi)*e((-a*r)/d) for r in us)
    for a in range(d):
        assert close(B(a),(T/phi)*ram(-a,d)+Bc(a)), (d,a)
        checks += 1
    lhs=sum(abs(Bc(a))**2 for a in range(d))
    rhs=d*sum(abs(F[r]-T/phi)**2 for r in us)
    assert close(lhs,rhs), (d,lhs,rhs)
    assert close(Bc(0),0)
    checks += 2
    for C in us[:2]:
        for h in us[:2]:
            base=(T/phi)*sum(e((C*h*inv(r,d))/d) for r in us)
            assert close(base,(T/phi)*ram(C*h,d)), (d,C,h)
            checks += 1

print('ALL G828 FINITE IDENTITIES PASSED')
print('checks',checks)
# scale-only assertions; do not change the finite-identity check count above
for beta in [4/7, 0.575, 7/12]:
    h_exp=2*beta-1
    assert h_exp >= 1/7-1e-12 and h_exp <= 1/6+1e-12
    assert 2*beta-2 <= -5/6+1e-12
for d,H in [(1009,17),(3001,31),(10007,43)]:
    P2=d*H
    assert abs((d*H*P2)**0.5-P2) < 1e-8*P2
