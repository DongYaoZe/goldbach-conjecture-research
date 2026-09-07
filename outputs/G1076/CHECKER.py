import cmath
import math
from fractions import Fraction


def e(a,q):
    return cmath.exp(2j*math.pi*(a%q)/q)


def units(q):
    return [r for r in range(q) if math.gcd(r,q)==1]


def phi(q):
    return len(units(q))


def legendre(a,p):
    a%=p
    if a==0:
        return 0
    x=pow(a,(p-1)//2,p)
    return 1 if x==1 else -1


def chi_C(a,primes):
    z=1
    for p in primes:
        z*=legendre(a,p)
    return z


def norm2(v):
    return sum(abs(x)**2 for x in v)


def dot(u,v):
    return sum(complex(a).conjugate()*b for a,b in zip(u,v))


def gram_schmidt(vs):
    out=[]
    for v in vs:
        w=[complex(x) for x in v]
        for u in out:
            c=dot(u,w)
            w=[x-c*y for x,y in zip(w,u)]
        n=math.sqrt(norm2(w))
        if n>1e-12:
            out.append([x/n for x in w])
    return out


def main():
    # Exact q-frame Parseval diagnostic for principal unit-supported channel.
    max_q_err=0.0
    q_family_mass=[]
    for q in range(3,31):
        U=units(q)
        R=[]
        for d in range(q):
            R.append(sum(e(-r*d,q) for r in U)/q)
        lhs=sum(abs(x)**2 for x in R)
        rhs=phi(q)/q
        max_q_err=max(max_q_err,abs(lhs-rhs))
        assert abs(lhs-rhs)<1e-10
    for Q in (20,40,80,160):
        mass=sum(phi(q)/(q*q) for q in range(Q,2*Q))
        q_family_mass.append((Q,mass))
        assert 0.15 < mass < 1.5

    # Complete-discriminant weighted Bessel/fiber inequality on C=5*7.
    primes=(5,7)
    C=35
    hs=list(range(1,8))
    Vraw=[
        [1 if j<4 else 0 for j in range(len(hs))],
        [0,1,-1,1,0,-1,0],
    ]
    V=gram_schmidt(Vraw)
    Rdim=len(V)
    assert Rdim==2
    vec_delta={}
    proj_sq={}
    for D in range(C):
        v=[chi_C(h*h-D,primes) for h in hs]
        vec_delta[D]=v
        proj_sq[D]=sum(abs(dot(u,v))**2 for u in V)
    trace_proj=sum(proj_sq.values())

    # State-dependent coefficient vectors, all inside the same 2D space.
    states=[
        (3,Fraction(5,3),[1,0]),
        (3,Fraction(7,5),[1,1]),
        (8,Fraction(4,3),[0,1]),
        (11,Fraction(3,2),[2,-1]),
        (11,Fraction(2,5),[1,-2]),
        (17,Fraction(6,5),[1,1]),
    ]
    W=sum(w for D,w,c in states)
    fib={}
    lhs=0.0
    B2=1.0
    for D,w,coord in states:
        b=[sum(coord[i]*V[i][j] for i in range(Rdim)) for j in range(len(hs))]
        nb=math.sqrt(norm2(b))
        if nb>1:
            b=[x/nb for x in b]
        amp=dot(b,vec_delta[D])
        lhs+=float(w)*abs(amp)**2
        fib[D]=fib.get(D,Fraction(0,1))+w
    Omega=max(fib.values())
    rhs=float(Omega)*trace_proj*B2
    assert lhs <= rhs+1e-9
    D_eff=float(W/Omega)
    occupied=len(fib)
    assert D_eff <= occupied+1e-12

    # Duplicating nuisance q/cusp labels inside one Delta fiber cannot create effective support.
    base=[(1,Fraction(1,1)),(2,Fraction(1,1)),(3,Fraction(1,1))]
    dup=[]
    for D,w in base:
        copies=7 if D==1 else 1
        for _ in range(copies):
            dup.append((D,w/Fraction(copies,1)))
    W0=sum(w for D,w in base); Om0=max(sum(w for d,w in base if d==D) for D,_ in base)
    W1=sum(w for D,w in dup); ds=sorted(set(D for D,w in dup)); Om1=max(sum(w for d,w in dup if d==D) for D in ds)
    assert W0==W1 and Om0==Om1 and W0/Om0==W1/Om1

    # Exact exponent tradeoff ledger.
    delta=Fraction(1,5)  # representative maintained delta<1/4
    eps=Fraction(1,100)
    def fixed_C_threshold(kappa):
        # C/H=P, Q=P^(1/2), R=P^eps.
        return Fraction(1,1)+Fraction(1-kappa,2)+2*delta+eps
    f0=fixed_C_threshold(0)
    f1=fixed_C_threshold(1)
    assert f0>1 and f1>1  # d-only fixed-C support has exponent <=1.
    assert f0<2           # a genuinely 2D moving family is dimensionally capable for delta<1/4, with small epsilon.
    cross_L0=Fraction(3,1)+Fraction(1,2)+2*delta+eps
    cross_L1=Fraction(3,1)+2*delta+eps
    assert cross_L0>2 and cross_L1>2

    # Direct one-shot fiber restriction coefficient equivalence.
    # If Omega/Wraw <= H/(C R)*Q^-1*P^-2delta, weighted Bessel CR*Omega
    # is <= Q^-1 P^-2delta times raw pointwise H*Wraw.
    P=10**6
    dd=0.1
    Q=P**0.5; Cn=P**2; H=P; Rn=P**0.01
    Wraw=1.0
    omega_bound=(H/(Cn*Rn))*(Q**-1)*(P**(-2*dd))*Wraw
    final_bound=Cn*Rn*omega_bound
    target=(Q**-1)*(P**(-2*dd))*H*Wraw
    assert abs(final_bound-target) <= 1e-10*(1+target)

    print('q_parseval_max_error=',max_q_err)
    print('dyadic_q_family_masses=',q_family_mass)
    print('weighted_low_rank_lhs=',lhs,' fiber_bessel_rhs=',rhs)
    print('D_eff=',D_eff,' occupied_discriminants=',occupied,' trace_projection=',trace_proj)
    print('nuisance_label_duplication_preserves_D_eff=',float(W0/Om0))
    print('fixed_C_threshold_exponents kappa=0,1 =',float(f0),float(f1))
    print('cross_L_threshold_exponents kappa=0,1 =',float(cross_L0),float(cross_L1))
    print('direct_one_shot_operator_ledger=PASS')
    print('G1076_ONE_ENERGY_CHECK_PASS')


if __name__=='__main__':
    main()
