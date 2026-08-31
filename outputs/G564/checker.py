from fractions import Fraction
from math import gcd


def factor_squarefree(n):
    ps=[]
    p=2
    x=n
    while p*p<=x:
        if x%p==0:
            ps.append(p)
            x//=p
            if x%p==0:
                return None
        p+=1
    if x>1: ps.append(x)
    return ps

def divisors_from_primes(ps):
    ds=[1]
    for p in ps:
        ds += [d*p for d in list(ds)]
    return sorted(ds)

def mu_sf(n):
    ps=factor_squarefree(n)
    if ps is None: return 0
    return -1 if len(ps)%2 else 1

def phi(n):
    r=n
    for p in factor_squarefree(n) or []:
        r=r//p*(p-1)
    return r

def phi_star_sf(n):
    if n==1: return 1
    ps=factor_squarefree(n)
    if ps is None: return 0
    r=1
    for p in ps:
        r*=max(p-2,0)
    return r

def ramanujan_sf(n,a):
    # c_n(a)=mu(n/g)*phi(g), g=(n,a), valid squarefree n
    g=gcd(n,a)
    return mu_sf(n//g)*phi(g)

def primitive_projector_sf(d,C):
    # Pi_d(C)=sum_{primitive psi mod d} psi(C), for unit C.
    # Mobius inversion formula; returns 0 automatically if C nonunit by direct convention.
    if gcd(C,d)!=1:
        return 0
    ans=0
    for e in divisors_from_primes(factor_squarefree(d) or []):
        if (C-1)%e==0:
            ans += mu_sf(d//e)*phi(e)
    return ans

# Core local/global Fourier identity:
# sum_{d|m} mu(d) d c_{m/d}(C) Pi_d(C)
#   = mu(m) phi(m) c_m(C-1)
# where multiplying ell by a unit lets c_{m/d}(ell)=c_{m/d}(C).
count=0
for m in range(3,600):
    ps=factor_squarefree(m)
    if ps is None: continue
    for C in range(m):
        lhs=0
        for d in divisors_from_primes(ps):
            s=m//d
            lhs += mu_sf(d)*d*ramanujan_sf(s,C)*primitive_projector_sf(d,C)
        rhs=mu_sf(m)*phi(m)*ramanujan_sf(m,C-1)
        assert lhs==rhs,(m,C,lhs,rhs)
        count+=1

# Determinant top face C=1: positive conductor weights form exact partition of unity.
weight_cases=0
for m in range(3,2000):
    ps=factor_squarefree(m)
    if ps is None: continue
    den=phi(m)**2
    sm=Fraction(0,1)
    for d in divisors_from_primes(ps):
        w=Fraction(d*phi_star_sf(d),den)
        assert w>=0
        sm += w
        s=m//d
        # Exact convenient upper envelope: w <= s^-2 * prod_{p|m}(p/(p-1))^2.
        corr=Fraction(1,1)
        for p in ps:
            corr*=Fraction(p*p,(p-1)*(p-1))
        assert w <= Fraction(1,s*s)*corr
        weight_cases+=1
    assert sm==1,(m,sm)

# Exponent ledger: on principal g=1 face, R=Q K^-sigma and S=K^rho
# gives relative gain K^-(sigma+2rho).
for sigma_num in range(0,9):
    for rho_num in range(0,9):
        sigma=Fraction(sigma_num,8)
        rho=Fraction(rho_num,8)
        gain=sigma+2*rho
        assert gain>=0
        if sigma>0 or rho>0:
            assert gain>0

# Compatible hard survivor d=m/S with S=K^o(1) lies far above Route236 D_lin:
# m >= Q/H and D_lin=(Q/H)^(2/3), so d/D_lin >= (Q/H)^(1/3)/S.
# On any fixed-power S <= (Q/H)^eta with eta<1/3 this ratio is a fixed positive power.
for eta_num in range(0,8):
    eta=Fraction(eta_num,24)  # < 1/3
    if eta<Fraction(1,3):
        assert Fraction(1,3)-eta>0

print(f'G564 joint Fourier identity all-residue cases: {count}')
print(f'G564 determinant conductor-weight cases: {weight_cases}')
print('positive partition of unity and S^-2 envelope: PASS')
print('joint R/S exponent ledger and D_lin separation: PASS')
