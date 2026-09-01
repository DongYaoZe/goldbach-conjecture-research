from fractions import Fraction as F
from math import prod

# --- G713 local rank / tensor guardrails, re-derived exactly ---
# Schur feature vectors at p^2 for two tempered GL2 local parameters.
u = (-1, 1)
v = (2, 1)

def dot(x, y):
    return sum(a*b for a,b in zip(x,y))

K = [[dot(u,u), dot(u,v)], [dot(v,u), dot(v,v)]]
assert K == [[2,-1],[-1,5]]
detK = K[0][0]*K[1][1]-K[0][1]*K[1][0]
assert detK == 9
rankK = 2
rank_product = rankK*rankK
assert rank_product == 4

# Product of two self-RS p^2 coefficients versus natural tensor-lift self-RS.
product_self = dot(u,u)*dot(v,v)
tensor_s2 = u[0]*v[0] + u[1]*v[1]
tensor_s11 = u[0]*v[1] + u[1]*v[0]
tensor_self = tensor_s2**2 + tensor_s11**2
assert (product_self, tensor_s2, tensor_s11, tensor_self) == (10,-1,1,2)
assert product_self > tensor_self

# --- Exact local width-weighted Gauss mass ---
# For p^r || v and a=v_p(S):
# r>=2: only primitive chars mod p^r have nonzero Gauss sum, hence mass=p^(r-a)_+.
# r=1: principal character also contributes; if a=0 mass=p-1/(p-1), else 1.
def local_mass(p, r, a):
    assert p % 2 == 1 and r >= 1 and a >= 0
    if r >= 2:
        return F(p ** max(r-a, 0), 1)
    if a >= 1:
        return F(1,1)
    return F(p,1) - F(1,p-1)

def local_uniform_width(p,r,a):
    return F(p ** max(r-a,0),1)

for p in (3,5,7,11):
    assert local_mass(p,1,0) == F(1+p*p*(p-2),(p-1)*(p-1))
    assert local_mass(p,1,1) == 1
    for r in range(2,6):
        for a in range(0,7):
            assert local_mass(p,r,a) == local_uniform_width(p,r,a)

# 2-adic analogue: for r>=2 only primitive characters survive and the same
# width formula holds; modulo 2 there is only the principal character.
def local_mass_two(r,a):
    assert r>=1 and a>=0
    if r==1:
        return F(1,1)
    return F(2**max(r-a,0),1)

assert local_mass_two(1,0)==1
assert local_mass_two(1,4)==1
for r in range(2,7):
    for a in range(0,8):
        assert local_mass_two(r,a)==2**max(r-a,0)

# Global factor formula for odd v:
# M(v,S)=v/(S,v) * prod_{p||v,p∤S}(1-1/[p(p-1)]).
def global_mass(factors, S_exponents):
    # factors={p:r}; S_exponents={p:a}, omitted -> 0
    ans=F(1,1)
    width=1
    corr=F(1,1)
    for p,r in factors.items():
        a=S_exponents.get(p,0)
        ans *= local_mass(p,r,a)
        width *= p**max(r-a,0)
        if r==1 and a==0:
            corr *= F(p*(p-1)-1,p*(p-1))
    assert ans == F(width,1)*corr
    return ans

assert global_mass({3:1,5:2},{3:0,5:1}) == local_mass(3,1,0)*local_mass(5,2,1)
assert global_mass({3:2,7:1},{3:1,7:1}) == 3

# --- Original p-adic cell classification ---
# e=v_p(q), M=v_p(S)=v_p(s)+v_p(c), residual r=e-M>0.
# For Gauss-supported primitive chars at r>=2, width exponent=max(e-2M,0).
# At r=1 and M>=1 all supported chars have width 1; at (e,M)=(1,0)
# the nonprincipal mass is the familiar prime-cell exception.
counts={'abl_zero_overlap':0,'width_one_overlap':0,'shallow_gap':0}
for e in range(1,13):
    for M in range(0,e):
        r=e-M
        wexp=max(e-2*M,0)
        if M==0:
            cls='abl_zero_overlap'
        elif 2*M>=e:
            cls='width_one_overlap'
            assert wexp==0
            # all possible conductor exponents t<=r satisfy t<=M
            assert r<=M
        else:
            cls='shallow_gap'
            assert wexp>0
            assert 0<M<e/2
        counts[cls]+=1

# On a shallow cell r>=2 automatically and primitive Gauss support pays p^(e-2M).
for e in range(3,13):
    for M in range(1,(e-1)//2+1):
        if 2*M < e:
            r=e-M
            assert r>=2
            mass = local_mass(3,r,M)
            assert mass == 3**(e-2*M)

# --- If cusp numerators are also separated positively ---
# G684 has u mod g_chi with a star; at prime powers this gives phi(g) labels
# (with one label by convention for g=1).  The joint coefficient-square mass
# is sum |A|^2 w * #u.  It is always p^(r+o(1)), essentially the whole
# residual conductor, even when width alone has become 1.
def phi_prime_power(p,j):
    if j==0:
        return 1
    return p**(j-1)*(p-1)

def local_joint_char_cusp_mass(p,r,a):
    assert p%2==1 and r>=1 and a>=0
    if r>=2:
        # only primitive chars survive; their |A|^2 masses sum to 1
        gexp=min(a,r)
        w=p**max(r-a,0)
        return F(w*phi_prime_power(p,gexp),1)
    # r=1: principal plus p-2 primitive nonprincipal chars
    den=(p-1)**2
    principal=F(1,den) # conductor 1, one cusp, w=1
    if a==0:
        nonprincipal_each=F(p,den)*p # one cusp, w=p
    else:
        nonprincipal_each=F(p,den)*(p-1) # w=1, phi(g)=p-1 cusps
    return principal+(p-2)*nonprincipal_each

for p in (3,5,7,11):
    for r in range(1,6):
        for a in range(0,7):
            j=local_joint_char_cusp_mass(p,r,a)
            # Same P-power as p^r; constants/Euler factors are harmless.
            assert j > F(p**r, p*p)
            assert j <= p**r

def local_joint_two(r,a):
    if r==1:
        return F(1,1)
    gexp=min(a,r)
    w=2**max(r-a,0)
    return F(w*phi_prime_power(2,gexp),1)

for r in range(1,7):
    for a in range(0,8):
        j=local_joint_two(r,a)
        assert F(2**r,2) <= j <= 2**r

# A pair of repaired sides can pay at most v_+ v_- <= q^2 in a crude
# character+cusp Cauchy normalization envelope; q<=P^(1/2+o(1)) -> at most
# P^(1+o(1)). This is only a guardrail, not an asserted physical energy exponent.

print('G717 CHECKER PASS')
print('K=',K,'det=',detK,'pair-rank=',rank_product)
print('tensor comparison product/tensor=',product_self,tensor_self)
print('prime weighted masses:', {p:str(local_mass(p,1,0)) for p in (3,5,7,11)})
print('cell counts:', counts)
