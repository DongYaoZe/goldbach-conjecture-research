from math import gcd, pi
from cmath import exp
from fractions import Fraction


def factor_sf(n):
    ps=[]; m=n; p=2
    while p*p<=m:
        if m%p==0:
            e=0
            while m%p==0:
                m//=p; e+=1
            if e>1: return None
            ps.append(p)
        p+=1
    if m>1: ps.append(m)
    return ps


def mu(n):
    ps=factor_sf(n)
    if ps is None:return 0
    return -1 if len(ps)%2 else 1


def phi(n):
    if n==1:return 1
    ps=factor_sf(n)
    assert ps is not None
    a=n
    for p in ps:a=a//p*(p-1)
    return a


def divisors(n):
    ps=factor_sf(n); assert ps is not None
    ds=[1]
    for p in ps: ds += [x*p for x in list(ds)]
    return sorted(ds)


def inv(a,m):
    if m==1:return 0
    return pow(a,-1,m)


def e(a,m):
    if m==1:return 1+0j
    return exp(2j*pi*(a % m)/m)


def ramanujan(s,k):
    return sum(e(k*x,s) for x in range(s) if gcd(x,s)==1)


def test_phase_identification():
    cases=0; err=0.0
    for s,r in [(1,105),(3,35),(5,77),(7,55),(11,105)]:
        assert gcd(s,r)==1 and factor_sf(s) is not None and factor_sf(r) is not None
        for d in divisors(r):
            v=r//d
            for N in [2,8,26,38]:
                for h in [1,2,4,5,8,11]:
                    for p1,p2 in [(13,17),(19,23),(29,31)]:
                        if gcd(N*h*s*p1*p2,r)!=1: continue
                        u=(s*p1*p2*inv(N*h,r))%r
                        a1=(inv(v,d)*inv(u,d))%d if d>1 else 0
                        a2=(N*h*inv(s*p1*p2*v,d))%d if d>1 else 0
                        z1=e(a1,d); z2=e(a2,d)
                        err=max(err,abs(z1-z2)); cases+=1
    assert err<1e-12,(cases,err)
    print(f"PASS G790-divisor phase = G718 v-state phase cases={cases} maxerr={err:.3e}")


def test_masked_fourier():
    cases=0; err=0.0
    for d,s in [(5,3),(7,5),(11,3),(13,7),(35,3),(55,7)]:
        assert gcd(d,s)==1
        M=d*s
        for A in range(1,min(d,8)):
            for k in range(-2*M,2*M+1):
                lhs=sum(e(A*x,d)*e(-k*x,M) for x in range(M) if gcd(x,s)==1)
                rhs=(d*ramanujan(s,k)) if ((k-A*s)%d==0) else 0j
                err=max(err,abs(lhs-rhs)); cases+=1
    assert err<1e-9,(cases,err)
    print(f"PASS exact masked Fourier identity (718.3) cases={cases} maxerr={err:.3e}")


def test_incidence_and_scale():
    cases=0
    for s,r in [(1,105),(3,35),(5,77),(7,55)]:
        for v in divisors(r):
            d=r//v
            for u in [13*17,19*23,29*31]:
                for N in [2,8,26,38]:
                    if gcd(N*u*v,d)!=1: continue
                    A=(N*inv(s*u*v,d))%d if d>1 else 0
                    # k congruent A*s mod d; choose several lifts
                    base=(A*s)%d if d>1 else 0
                    for t in [-3,-1,0,2,5]:
                        k=base+t*d
                        if gcd(k,d)!=1 and d>1: continue
                        j=v*k; q=s*v*d
                        assert (N-j*u)%d==0 if d>1 else True
                        # exact localizer identity as rational coefficients of H
                        assert Fraction(k,d*s)==Fraction(j,q)
                        cases+=1
    print(f"PASS Poisson incidence d|(N-j u) and Hk/(ds)=Hj/q cases={cases}")


def test_state_weight():
    cases=0
    for s,r in [(1,105),(3,35),(5,77),(7,55),(11,105),(13,77)]:
        assert gcd(s,r)==1
        for v in divisors(r):
            d=r//v
            for k in range(1,5*s*d+2):
                if gcd(k,d)!=1: continue
                q=s*v*d; j=v*k
                G=gcd(q,j); R0=q//G
                gs=gcd(s,k); w=s//gs
                assert G==v*gs
                assert R0==w*d
                cs=round(ramanujan(s,k).real)
                assert abs(ramanujan(s,k).imag)<1e-9
                lhs=Fraction(mu(r)*cs, s*phi(s)*phi(v))
                rhs=Fraction(mu(R0),G)*Fraction(mu(v)*v, w*phi(v)*phi(w))
                assert lhs==rhs,(s,r,v,d,k,lhs,rhs)
                cases+=1
    print(f"PASS G790+h-Poisson state weight = G718 (718.18) cases={cases}")


def test_wright_fixed_factor_no_go():
    # Power exponents for Wright 2026 Theorem BCimprovement under
    # A=H=Q^(2beta-1), M=P^2=Q^(2beta), Nw=Q/R=Q^(1-rho), R=Q^rho.
    # Relative to the literal L1 size, the theorem's third bracket term has
    # exponent E3 = rho/4 + (beta-1)/10.  To recover the certified critical
    # scale one must also pay H, so the remaining deficit is
    # D3 = 2beta-1 + E3 = (21beta-11)/10 + rho/4.
    from fractions import Fraction
    b0=Fraction(4,7); b1=Fraction(7,12)
    for i in range(1001):
        beta=b0+(b1-b0)*Fraction(i,1000)
        # theorem condition M << Nw^2 permits rho <= 1-beta; sample it
        for j in range(101):
            rho=(1-beta)*Fraction(j,100)
            E3=rho/Fraction(4,1)+(beta-1)/10
            deficit=2*beta-1+E3
            assert deficit >= Fraction(1,10)
    print("PASS Wright fixed-factor direct architecture leaves >=Q^(1/10) critical deficit (third term alone)")


def test_wright_reciprocal_swap_no_go():
    # Reciprocity swaps the aggregate lengths: inverted variable d~Q (M=Q),
    # denominator semiprime p1p2~P^2=Q^(2beta) (Nw), A=H.
    # In Wright Theorem 2.1 with R=1, the fourth bracket term is exactly Q^-1/20:
    # Nw^(3/20)/(A^(3/20) M^(1/5)).
    # Hence even the better orientation leaves H*Q^-1/20 relative to critical.
    b0=Fraction(4,7); b1=Fraction(7,12)
    for i in range(1001):
        beta=b0+(b1-b0)*Fraction(i,1000)
        h=2*beta-1
        t1=-beta/Fraction(4,1)
        t2=beta/Fraction(4,1)-Fraction(1,4)
        t3=(3-8*beta)/20
        t4=Fraction(-1,20)
        t5=3*beta/Fraction(4,1)-Fraction(1,2)
        worst=max(t1,t2,t3,t4,t5)
        assert worst==t4,(beta,worst,t1,t2,t3,t4,t5)
        deficit=h+t4
        assert deficit>=Fraction(13,140)
    print("PASS Wright reciprocity-swapped orientation: best theorem saving=Q^-1/20, critical deficit >=Q^(13/140)")


def test_ramanujan_collapse():
    cases=0
    for s in [1,3,5,7,11,15,21,35]:
        for k in range(1,5*s+1):
            gs=gcd(s,k); w=s//gs
            cs=round(ramanujan(s,k).real)
            assert cs==mu(w)*phi(gs),(s,k,cs,mu(w)*phi(gs))
            assert Fraction(cs,phi(s))==Fraction(mu(w),phi(w))
            cases+=1
    print(f"PASS Ramanujan mask collapse c_s(k)/phi(s)=mu(w)/phi(w) cases={cases}")


if __name__=='__main__':
    test_phase_identification()
    test_masked_fourier()
    test_incidence_and_scale()
    test_state_weight()
    test_wright_fixed_factor_no_go()
    test_wright_reciprocal_swap_no_go()
    test_ramanujan_collapse()
    print('ALL_G795_DIAGNOSTICS_PASSED')
