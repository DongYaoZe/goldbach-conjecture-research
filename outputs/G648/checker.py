from fractions import Fraction
from math import gcd, isclose
import cmath

# Diagnostic checks only. Analytic estimates are not proved by this script.

def mobius_squarefree(n):
    p=2; cnt=0; x=n
    while p*p<=x:
        if x%p==0:
            x//=p; cnt+=1
            if x%p==0: return 0
            while x%p==0: x//=p
        p += 1
    if x>1: cnt+=1
    return -1 if cnt%2 else 1

def legendre(a,p):
    a%=p
    if a==0: return 0
    return 1 if pow(a,(p-1)//2,p)==1 else -1

def tau_quadratic(modulus, char):
    return sum(char(x)*cmath.exp(2j*cmath.pi*x/modulus) for x in range(modulus))

# Exact scale identities and conductor-layer ratios.
for beta in [Fraction(4,7), Fraction(23,40), Fraction(7,12)]:
    h = 2*beta-1
    assert h > 0
    assert 2*beta == 1+h  # P^2=QH in Q-exponents.
    # BC relative savings: first branch beta/10; second 1/8.
    bc1 = beta/Fraction(10,1)
    bc2 = Fraction(1,8)
    need = h
    print('beta', beta, 'Hexp', h, 'BC1save', bc1, 'BC2save', bc2,
          'BC_remaining_first', need-bc1, 'BC_remaining_second', need-bc2)

# Finite diagnostic of induced Gauss formula for primitive quadratic psi mod prime r:
# tau_{rs}(chi) = mu(s) psi(s) tau_r(psi), with chi induced and zero on non-units mod rs.
checks=0
for r in [3,5,7,11,13,17,19]:
    psi=lambda x,r=r: legendre(x,r)
    tr=tau_quadratic(r,psi)
    for s in [2,3,5,6,7,10,11,13,14,15]:
        if gcd(r,s)!=1 or mobius_squarefree(s)==0: continue
        d=r*s
        def chi(x):
            if gcd(x,d)!=1: return 0
            return psi(x)
        td=tau_quadratic(d,chi)
        rhs=mobius_squarefree(s)*psi(s)*tr
        assert abs(td-rhs) < 1e-8*(1+abs(rhs)), (r,s,td,rhs)
        # Physical squarefree sign cancellation:
        lhs_signed=mobius_squarefree(d)*td
        rhs_signed=mobius_squarefree(r)*psi(s)*tr
        assert abs(lhs_signed-rhs_signed) < 1e-8*(1+abs(rhs_signed))
        checks += 1
print('induced_gauss_checks', checks)

# Exact character Fourier identity checked for small prime moduli using the full character group.
# We parameterize characters using a primitive root.
def primitive_root(p):
    phi=p-1
    fac=[]; x=phi; q=2
    while q*q<=x:
        if x%q==0:
            fac.append(q)
            while x%q==0: x//=q
        q+=1
    if x>1: fac.append(x)
    for g in range(2,p):
        if all(pow(g,phi//q,p)!=1 for q in fac): return g
    raise RuntimeError

char_checks=0
for p in [5,7,11,13]:
    g=primitive_root(p)
    log={1:0}; cur=1
    for j in range(1,p-1):
        cur=(cur*g)%p; log[cur]=j
    chars=[]
    for k in range(p-1):
        def ch(x,k=k):
            x%=p
            if x==0:return 0j
            return cmath.exp(2j*cmath.pi*k*log[x]/(p-1))
        chars.append(ch)
    taus=[sum(ch(x)*cmath.exp(2j*cmath.pi*x/p) for x in range(p)) for ch in chars]
    for a in range(1,p):
        for y in range(1,p):
            target=cmath.exp(2j*cmath.pi*(a*pow(y,-1,p)%p)/p)
            rhs=sum(taus[k]*chars[k](y)*chars[k](a).conjugate() for k in range(p-1))/(p-1)
            assert abs(target-rhs)<1e-8
            char_checks += 1
print('character_expansion_checks', char_checks)

# Conductor-layer power ledger relative to Q^2 H. Exponents use R=Q^rho.
# For rho>=beta: ratio=(R/Q)^(3/2).
# For h/2 <= rho <= beta: ratio=Q^{(rho+h)/2-1}.
# For rho<=h/2: ratio=Q^{h-1-rho/2}.
for beta in [Fraction(4,7), Fraction(23,40), Fraction(7,12)]:
    h=2*beta-1
    sample=[Fraction(0), h/2, beta, Fraction(1)]
    vals=[]
    for rho in sample:
        if rho>=beta:
            e=Fraction(3,2)*(rho-1)
        elif rho>=h/2:
            e=(rho+h)/2-1
        else:
            e=h-1-rho/2
        vals.append((rho,e))
    assert vals[-1][1]==0
    assert all(e<0 for rho,e in vals[:-1])
    print('conductor_ratio_exponents beta',beta,vals)

# Post-unblind source-level check of the stronger Bettin--Chandee proof-form bound.
# Norm product exponent is 2 beta.  The four source terms in (unconditional) give:
# E1=4 beta-1/8, E2=3 beta+3/8, E3=18 beta/5+3/20, E4=33 beta/10+3/10.
for beta in [Fraction(4,7), Fraction(23,40), Fraction(7,12)]:
    e1=4*beta-Fraction(1,8)
    e2=3*beta+Fraction(3,8)
    e3=Fraction(18,5)*beta+Fraction(3,20)
    e4=Fraction(33,10)*beta+Fraction(3,10)
    assert e3 >= e1 and e3 >= e2 and e3 >= e4
    saving=4*beta-e3
    need=2*beta-1
    deficit=need-saving
    assert saving==Fraction(2,5)*beta-Fraction(3,20)
    assert deficit==Fraction(8,5)*beta-Fraction(17,20)
    print('post_unblind_BC', beta, 'E', e1,e2,e3,e4,
          'saving',saving,'Hneed',need,'deficit',deficit)
assert (Fraction(2,5)*Fraction(4,7)-Fraction(3,20))/(Fraction(1,7)) == Fraction(11,20)
assert (Fraction(2,5)*Fraction(7,12)-Fraction(3,20))/(Fraction(1,6)) == Fraction(1,2)

# The conductor-large-sieve ratio has exact high-conductor form Q^{-3(1-rho)/2};
# hence every fixed polynomial conductor drop is power-small but rho=1 is critical.
for delta in [Fraction(1,100),Fraction(1,20),Fraction(1,10)]:
    rho=1-delta
    ratio=Fraction(3,2)*(rho-1)
    assert ratio==-Fraction(3,2)*delta < 0
print('near_primitive_conductor_gain_verified')

# Unit-mask inclusion-exclusion used after induced-character decomposition.
for s in range(1,80):
    for h0 in range(1,80):
        lhs=1 if gcd(s,h0)==1 else 0
        rhs=sum(mobius_squarefree(c) for c in range(1,gcd(s,h0)+1) if gcd(s,h0)%c==0)
        assert lhs==rhs
print('unit_mask_mobius_checks PASS')

print('G648 FINAL CHECK PASS')
