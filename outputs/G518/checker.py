from fractions import Fraction
import cmath
import math

# G518 exact structural checker: scale ledger, centered character identity,
# separated-moment criticality, and full Fourier-array completion identity.


def prime_factors(n):
    out=[]
    d=2
    while d*d<=n:
        if n%d==0:
            out.append(d)
            while n%d==0:n//=d
        d+=1
    if n>1: out.append(n)
    return out


def primitive_root(p):
    fac=prime_factors(p-1)
    for g in range(2,p):
        if all(pow(g,(p-1)//r,p)!=1 for r in fac):
            return g
    raise RuntimeError


def char_table(p):
    g=primitive_root(p)
    log={1:0}
    x=1
    for j in range(p-1):
        log[x]=j
        x=(x*g)%p
    tabs=[]
    for k in range(p-1):
        tabs.append({x: cmath.exp(2j*math.pi*k*log[x]/(p-1)) for x in range(1,p)})
    return tabs


def centered_character_identity():
    # Small weighted boxes with products units mod q. We do not impose primality here:
    # the identity is purely finite-group algebra and applies to the legal prime boxes.
    maxerr=0.0
    for q in (17,19,23):
        H={2:1.0+0.2j, 3:-0.7+0.1j}
        P1={5:1.2-0.3j, 7:-0.4+0.5j}
        P2={4:0.8+0.1j, 6:-1.1+0.2j}
        # residue fiber sums rho(a)=sum h*p1*p2 == a
        rho={a:0j for a in range(1,q)}
        T=0j
        for h,ah in H.items():
            for p,bp in P1.items():
                for r,cr in P2.items():
                    w=ah*bp*cr
                    rho[(h*p*r)%q]+=w
                    T+=w
        mean=T/(q-1)
        E=sum(abs(rho[a]-mean)**2 for a in rho)
        tabs=char_table(q)
        rhs=0.0
        for chi in tabs[1:]:
            Hc=sum(a*chi[h%q] for h,a in H.items())
            P1c=sum(a*chi[p%q] for p,a in P1.items())
            P2c=sum(a*chi[p%q] for p,a in P2.items())
            rhs += abs(Hc*P1c*P2c)**2/(q-1)
        maxerr=max(maxerr,abs(E-rhs))
    assert maxerr<1e-9, maxerr
    print('PASS exact centered multiplicative-character identity; maxerr',maxerr)


def additive_completion_identity():
    # Exact completion of a rough coefficient gamma into a FULL q-frequency array:
    # sum_y gamma_y e(a/y q) = q^-1 sum_s gammahat(s) S(a,s;q).
    maxerr=0.0
    for q in (17,19):
        gamma={2:1.0+0.3j,5:-0.4+0.2j,7:0.8-0.1j}
        zeta=lambda t: cmath.exp(2j*math.pi*(t%q)/q)
        gh=[]
        for s in range(q):
            gh.append(sum(v*zeta(-s*y) for y,v in gamma.items()))
        parseval=sum(abs(v)**2 for v in gh)
        target=q*sum(abs(v)**2 for v in gamma.values())
        maxerr=max(maxerr,abs(parseval-target))
        for a in range(1,q):
            lhs=sum(v*zeta(a*pow(y,-1,q)) for y,v in gamma.items())
            rhs=0j
            for s in range(q):
                S=sum(zeta(a*pow(x,-1,q)+s*x) for x in range(1,q))
                rhs += gh[s]*S/q
            maxerr=max(maxerr,abs(lhs-rhs))
    assert maxerr<1e-9, maxerr
    print('PASS full-q Fourier/Kloosterman completion + Parseval; maxerr',maxerr)


def scale_checks():
    for beta in (Fraction(4,7),Fraction(23,40),Fraction(7,12)):
        # All exponents in Q-scale, Q=N^(1/2).
        h=2*beta-1
        p=beta
        R=h+p                    # hp_1 length
        X=R+p                    # hp_1p_2 length
        assert R==3*beta-1
        assert X==4*beta-1
        assert X-1==2*h          # X/Q = H^2
        assert X<2               # X<Q^2 => at most one Q-sized prime divisor of a nonzero difference
        # ACZ square-root box error for lengths (R,P,R,P) is R*P = X.
        assert R+p==X
        # Pair split by 4th moments: ideal diagonal moments q R^2 and q P^2.
        # 1/q * sqrt(q R^2 * q P^2) = R P, i.e. Q-exponent X.
        pair_exp=-1 + Fraction(1,2)*(1+2*R) + Fraction(1,2)*(1+2*p)
        assert pair_exp==X
        # Three-factor Hölder with sixth moments: each ideal diagonal moment q L^3.
        tri_exp=-1 + sum(Fraction(1,3)*(1+3*L) for L in (h,p,p))
        assert tri_exp==X
        # A few generalized Holder exponent triples 1/r1+1/r2+1/r3=1.
        for rs in ((3,3,3),(2,4,4),(2,3,6)):
            assert sum(Fraction(1,r) for r in rs)==1
            exp=-1+sum(Fraction(1,r)*(1+r*L) for r,L in zip(rs,(h,p,p)))
            assert exp==X
        print('beta',beta,'Q-exponents H,P,R,X,H^2 =',h,p,R,X,2*h)
    print('PASS scale ledger and separated-moment criticality')


def difference_prime_uniqueness():
    # Finite toy guardrail for the Q^2 > X mechanism: if |d|<Q^2,
    # d cannot have two distinct prime divisors both >=Q.
    primes=[101,103,107,109,113,127,131,137,139,149,151,157,163,167,173,179,181,191,193,197,199]
    Q=100
    X=9000  # < Q^2
    for d in range(1,X+1):
        hits=[p for p in primes if d%p==0]
        assert len(hits)<=1,(d,hits)
    print('PASS Q-sized prime-divisor uniqueness toy guardrail')


def large_prime_projector_identity():
    # Exact sum_q E_q = sum_d Corr(d)(omega_Q(d)-lambda_Q), for unit-supported c.
    qs=(17,19)
    c={2:1.0+0.1j, 5:-0.4+0.2j, 23:0.7-0.3j, 41:1.1+0.4j, 58:-0.2+0.5j}
    assert all(all(n%q for q in qs) for n in c)
    T=sum(c.values())
    lhs=0.0
    for q in qs:
        fibers={a:0j for a in range(1,q)}
        for n,v in c.items(): fibers[n%q]+=v
        mean=T/(q-1)
        lhs+=sum(abs(fibers[a]-mean)**2 for a in fibers)
    corr={}
    for n1,v1 in c.items():
        for n2,v2 in c.items():
            d=n1-n2
            corr[d]=corr.get(d,0j)+v1*v2.conjugate()
    lam=sum(1/(q-1) for q in qs)
    rhs=0j
    for d,v in corr.items():
        omega=sum(1 for q in qs if d%q==0)  # for d=0 this is #qs
        rhs += v*(omega-lam)
    assert abs(lhs-rhs)<1e-9,(lhs,rhs)
    # Nonzero differences are shorter than 17*19, hence at most one selected prime divisor.
    assert max(abs(d) for d in corr)<17*19
    assert all(sum(1 for q in qs if d%q==0)<=1 for d in corr if d)
    print('PASS exact summed-prime centered large-prime-factor projector identity')

if __name__=='__main__':
    centered_character_identity()
    additive_completion_identity()
    scale_checks()
    difference_prime_uniqueness()
    large_prime_projector_identity()
    print('ALL G518 CHECKS PASS')
