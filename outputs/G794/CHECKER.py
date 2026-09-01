from fractions import Fraction
from math import gcd, prod, sqrt, pi, cos, sin
from cmath import exp


def factor_squarefree(n):
    ps=[]
    d=2
    m=n
    while d*d<=m:
        if m%d==0:
            e=0
            while m%d==0:
                m//=d; e+=1
            if e>1: return None
            ps.append(d)
        d+=1
    if m>1: ps.append(m)
    return ps


def mu_sf(n):
    ps=factor_squarefree(n)
    if ps is None: return 0
    return -1 if len(ps)%2 else 1


def phi(n):
    if n==1:return 1
    ans=n
    for p in factor_squarefree(n) or []:
        ans=ans//p*(p-1)
    return ans


def inv(a,m):
    if m==1:return 0
    return pow(a,-1,m)


def divisors_sf(ps):
    ds=[1]
    for p in ps:
        ds += [d*p for d in list(ds)]
    return sorted(ds)


def primitive_projector(r,z,ps):
    # sum over primitive chars for squarefree r, expressed locally.
    v=1
    for p in ps:
        v *= (p-2) if z%p==1 else -1
    return v


def lhs_kernel(r,u,ps):
    # mu(r)/phi(r) * sum_x^* e_r(x) * sum_chi^* chi(ux)
    s=0j
    for x in range(1,r+1):
        if gcd(x,r)==1:
            s += exp(2j*pi*x/r)*primitive_projector(r,(u*x)%r,ps)
    return mu_sf(r)/phi(r)*s


def rhs_kernel(r,u,ps):
    s=0j
    for d in divisors_sf(ps):
        if d==1:
            phase=1.0+0j
        else:
            e=r//d
            a=(inv(e,d)*inv(u,d))%d
            phase=exp(2j*pi*a/d)
        s += phase/phi(r//d)
    return mu_sf(r)*s


def test_kernel():
    cases=0; err=0.0
    for r in [3,5,7,15,21,33,35,55,77,105,1155]:
        ps=factor_squarefree(r)
        assert ps is not None and 2 not in ps
        for u in range(1,min(r,80)):
            if gcd(u,r)!=1: continue
            a=lhs_kernel(r,u,ps); b=rhs_kernel(r,u,ps)
            err=max(err,abs(a-b)); cases+=1
    assert err < 2e-10, (cases,err)
    print(f"PASS independent coherent kernel identity cases={cases} maxerr={err:.3e}")


def test_l1():
    for r in [3,5,15,21,35,105,1155]:
        ps=factor_squarefree(r)
        lhs=sum(Fraction(1,phi(r//d)) for d in divisors_sf(ps))
        rhs=Fraction(r,phi(r))
        assert lhs==rhs,(r,lhs,rhs)
    print("PASS exact divisor coefficient l1 mass r/phi(r)")


def branch_margin(theta, alpha, delta):
    beta0=(4077+95*sqrt(33))/7116
    if theta <= beta0:
        return alpha*(theta-0.5)-delta
    if theta <= 21/26:
        return Fraction(4,19)*(theta-Fraction(5,8))-delta
    if theta <= Fraction(9,10):
        return Fraction(1,8)*(theta-Fraction(1,2))-delta
    if theta <= Fraction(12,13):
        return Fraction(1,3)*(theta-Fraction(3,4))-delta
    return theta/Fraction(16,1)-delta


def test_kc_margins():
    alpha=(29-5*sqrt(33))/8
    delta=alpha/60
    kappa=alpha/20
    theta0=17/30
    # dense grid plus all branch endpoints
    points=[theta0,(4077+95*sqrt(33))/7116,21/26,9/10,12/13,1.5]
    points += [theta0+(1.5-theta0)*i/20000 for i in range(20001)]
    m=min(float(branch_margin(t,alpha,delta)) for t in points)
    assert m+1e-12 >= kappa
    assert Fraction(4,7)-Fraction(17,30)==Fraction(1,210)
    print(f"PASS KC uniform exponent: min={m:.12f}, kappa={kappa:.12f}, beta-gap=1/210")


def test_split_exponents():
    alpha=(29-5*sqrt(33))/8
    kappa=alpha/20
    # Large d: D=P^(3/4), P>=Q^(4/7)
    qsave=(4/7)*(3/4)*kappa
    claimed=alpha/1000
    assert qsave>claimed
    # small d: D/r <= Q^(7/16-1+o(1))
    small=Fraction(7,16)-1
    assert small==Fraction(-9,16)
    # upper theorem range: d>=P^(3/4) gives d^(3/2)>=P^(9/8)
    assert Fraction(3,4)*Fraction(3,2)==Fraction(9,8)
    print(f"PASS split margins: large-Q-saving={qsave:.9f} > claimed={claimed:.9f}; small exponent={small}")


def test_restoration_ledger():
    alpha=(29-5*sqrt(33))/8
    c0=alpha/1000
    c_large=(4/7)*(3/4)*(alpha/20)  # G790's stronger pre-conservative worst large-d Q exponent
    hmin=Fraction(1,7)               # 2*(4/7)-1
    assert float(hmin)-c0 > 0.14
    assert float(hmin)-c_large > 0.14
    # Q^{-c} absorbs every fixed log, but NOT the physical H=Q^{2 beta-1} restoration.
    for C in [1,5,20,100]:
        t=max(10.0, (100*C/c0)**2)
        val=-c0*t + C*__import__('math').log(t)
        assert val<0
    print(f"PASS restoration diagnosis: H exponent >= {float(hmin):.9f}; claimed c0={c0:.9f}; stronger G790 margin={c_large:.9f}")
    gap=float(hmin)-c_large
    print(f"PASS positive restoration remains power-large by >= Q^({gap:.9f}+o(1)) before logs")


if __name__=='__main__':
    test_kernel()
    test_l1()
    test_kc_margins()
    test_split_exponents()
    test_restoration_ledger()
    print("ALL_G794_DIAGNOSTICS_PASSED")
