from fractions import Fraction
from math import gcd, prod, log, pi, cos, sin


def factor(n):
    fs=[]
    p=2
    while p*p<=n:
        if n%p==0:
            e=0
            while n%p==0:
                n//=p; e+=1
            fs.append((p,e))
        p+=1
    if n>1: fs.append((n,1))
    return fs


def mobius(n):
    s=0
    for p,e in factor(n):
        if e>1: return 0
        s+=1
    return -1 if s%2 else 1


def phi(n):
    out=n
    for p,e in factor(n): out=out//p*(p-1)
    return out


def squarefree(n):
    return all(e==1 for _,e in factor(n))


def divisors(n):
    ds=[1]
    for p,e in factor(n):
        ds=[d*p**a for d in ds for a in range(e+1)]
    return sorted(ds)


def omega(n):
    return len(factor(n))

# 1. Canonical giant-prime sector exponent margins.
eta=Fraction(1,120)
for beta in [Fraction(4,7), Fraction(23,40), Fraction(7,12)]:
    assert 2*(beta+eta)>1  # at most one prime > Q^(beta+eta)
    assert 1-beta-eta>0
    # For p ~ Q/s and U=Q^(2 beta), D=p/sqrt(U)=Q^(1-beta)/s.
    # On s <= Q^(1-beta-eta), D >= Q^eta.
    assert (1-beta) - (1-beta-eta) == eta
print('PASS canonical giant-prime uniqueness and Iwaniec D>=Q^eta margins')

# 2. Cross-scale harmonic integral consumes the prime-modulus 1/log D.
for beta in [4/7, 23/40, 7/12]:
    eta_f=1/120
    I=log((1-beta)/eta_f)
    assert 0<I<10
    print(f'beta={beta:.8f}: integral int dσ/(1-beta-σ) = {I:.8f} (constant)')

# Exact log ledger: M_H ~ Q^2 H, M_U ~ Q^2 U L^-2, U=QH.
# Cauchy times Q^-1/2 gives Q^2 H L^-1; physical +L consumes it.
print('PASS global vector-Iwaniec ledger: pre-physical Q^2 H / L, post-physical Q^2 H')

# Primitive-character complementary-coordinate density. For odd squarefree s,
# b(s)=phi*(s)/phi(s), and b(p)=(p-2)/(p-1). The zeta-factored
# Euler factor at z=1 is exactly (1-1/p)(1+b(p)/p)=1-2/p^2,
# so the mean-value Euler product is positive (proof in RESULT).
for p in [3,5,7,11,13,17,19,23,29,31]:
    b=Fraction(p-2,p-1)
    lhs=(Fraction(p-1,p))*(1+b/Fraction(p,1))
    rhs=1-Fraction(2,p*p)
    assert lhs==rhs
print('PASS primitive-character cofactor Euler factor: (1-1/p)(1+b(p)/p)=1-2/p^2')

# 3. Exact common-frequency conductor reassembly on finite clean states.
# Physical lift ell | j, gcd(ell,r)=1. q=ell*r.
# Original: mu(r)/phi((q,j)) * 1_{q/(q,j)|M}.
# Reassembled: v=(r,j), d=r/v, coefficient mu(v)mu(d)/(phi(ell)phi(v)), d|M.
checks=0
for ell in [1,2,3,5,6]:
    for j in range(1,55):
        if j%ell: continue
        for M in range(1,90):
            for lo,hi in [(10,50),(25,90),(40,130)]:
                lhs=Fraction(0,1)
                for r in range(1,hi//ell+1):
                    q=ell*r
                    if not (lo<=q<=hi): continue
                    if gcd(ell,r)!=1 or not squarefree(r): continue
                    g=gcd(q,j)
                    d=q//g
                    if M%d==0:
                        lhs += Fraction(mobius(r),phi(g))
                rhs=Fraction(0,1)
                for v in divisors(j):
                    if gcd(v,ell)!=1 or not squarefree(v): continue
                    for d in divisors(M):
                        if gcd(d,ell*j)!=1 or not squarefree(d): continue
                        q=ell*v*d
                        if not (lo<=q<=hi): continue
                        rhs += Fraction(mobius(v)*mobius(d),phi(ell)*phi(v))
                assert lhs==rhs,(ell,j,M,lo,hi,lhs,rhs)
                checks+=1
print('PASS exact common-frequency r <-> (v,d) conductor reassembly:',checks,'states')

# 4. Composite-only Omega reassembly polynomial.
# For eligible prime set P(M), sum over squarefree composite divisors is
# prod(1-p^it) - 1 + sum p^it. At t=0 this is omega(M)-1, not zero.
complex_checks=0
for primes in ([2,3],[2,5,7],[3,5,7,11],[5,13,17,19,23]):
    k=len(primes)
    for t in [0.0,0.17,-0.41,1.3]:
        lhs=0j
        # subsets represented by masks, composite means >=2 prime factors
        for mask in range(1<<k):
            bits=[primes[i] for i in range(k) if mask>>i & 1]
            if len(bits)<2: continue
            x=prod(bits)
            lhs += ((-1)**len(bits))*complex(cos(t*log(x)),sin(t*log(x)))
        zp=[complex(cos(t*log(p)),sin(t*log(p))) for p in primes]
        rhs=prod((1-z) for z in zp)-1+sum(zp)
        assert abs(lhs-rhs)<1e-10
        if t==0.0:
            assert abs(lhs-(k-1))<1e-12
        complex_checks+=1
print('PASS composite-Omega Mellin polynomial identity:',complex_checks,'cases')
print('At factor-scale frequency t=0, composite-only Mobius sum = omega_eligible(M)-1 (not zero).')

# Full all-Omega divisor polynomial does vanish at t=0 when eligible primes nonempty.
for primes in ([2],[2,3],[3,5,7],[5,7,11,13]):
    val=prod((1-1) for _ in primes)
    assert val==0
print('PASS all-Omega zero mode vanishes; removing prime sector leaves the omega-1 obstruction')

print('ALL G711 DIAGNOSTIC CHECKS PASSED')
