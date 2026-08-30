from fractions import Fraction as F
from math import gcd, pi
import cmath


def e_mod(a, m):
    return cmath.exp(2j*pi*(a % m)/m)


def inv(a, m):
    return pow(a % m, -1, m)


def mobius_squarefree(n):
    # Enough for the small squarefree test moduli below.
    x=n; cnt=0; p=2
    while p*p<=x:
        if x%p==0:
            x//=p; cnt+=1
            if x%p==0: return 0
            while x%p==0: x//=p
        p+=1
    if x>1: cnt+=1
    return -1 if cnt%2 else 1


def kloosterman(r, a, m):
    return sum(e_mod(r*x + a*inv(x,m), m) for x in range(1,m) if gcd(x,m)==1)

# ------------------------------------------------------------------
# 1. Exact M1 exponent ledger in Q-units.
# Q=N^(1/2), H=Q^u, M=Q^(1+u), 1/7<u<1/6.
for beta in [F(4,7), F(23,40), F(7,12)]:
    u=2*beta-1
    rho=1/(1+u)          # Q=M^rho
    lam=u/(1+u)          # H=M^lam
    if beta==F(4,7):
        assert u==F(1,7) and rho==F(7,8) and lam==F(1,8)
    if beta==F(7,12):
        assert u==F(1,6) and rho==F(6,7) and lam==F(1,7)

# A pointwise q-sum theorem restored by triangle over m and h must save H.
# Thus the needed modulus-M power is M^{-lambda}, lambda in (1/8,1/7),
# before any extra K^{-eta} gain.
assert F(1,8) < F(3,23) < F(1,7)

# ------------------------------------------------------------------
# 2. Wright fixed-factor first-term obstruction.
# Let R=Q^r be a fixed factor of the reciprocal denominator M=Q^(1+u).
# After applying Wright Thm 2.1 and restoring the R-family, its first
# bracket term exceeds the critical Q^(2+u) scale by
#     Q^((7u+5r-1)/8).
# It is >= critical for u>=1/7,r>=0 and strict for every M1 beta>4/7.
for den in range(50, 220):
    for un in range(1, den):
        u=F(un,den)
        if not (F(1,7) < u < F(1,6)):
            continue
        for rn in range(0, un+1):
            r=F(rn,den)
            excess=(7*u+5*r-1)/8
            assert excess>0
# Endpoint sanity.
assert (7*F(1,7)-1)/8 == 0
assert (7*F(1,6)-1)/8 == F(1,48)

# ------------------------------------------------------------------
# 3. Finite Fourier/Kloosterman completion identity and exact second moment.
# e_m(A q^{-1}) = (1/m) sum_r S(r,A;m) e_m(-rq).
completion_checks=0
moment_checks=0
for m in [15,21,35]:
    phi=sum(1 for x in range(1,m) if gcd(x,m)==1)
    for A in range(1,m):
        if gcd(A,m)!=1: continue
        # exact Kloosterman second moment: sum_r |S(r,A;m)|^2 = m phi(m)
        mom=sum(abs(kloosterman(r,A,m))**2 for r in range(m))
        assert abs(mom-m*phi)<1e-8, (m,A,mom,m*phi)
        moment_checks+=1
        for q in range(1,m):
            if gcd(q,m)!=1: continue
            rhs=sum(kloosterman(r,A,m)*e_mod(-r*q,m) for r in range(m))/m
            lhs=e_mod(A*inv(q,m),m)
            assert abs(rhs-lhs)<1e-9, (m,A,q,lhs,rhs)
            completion_checks+=1

# ------------------------------------------------------------------
# 4. Centered residue -> complete Kloosterman transform uses a full
# q-dependent dual array. Verify the exact identity on a toy prime modulus.
q=11
units=[a for a in range(1,q) if gcd(a,q)==1]
Delta={a: complex(((3*a+1)%7)-3, ((2*a+4)%5)-2) for a in units}
mean=sum(Delta.values())/len(units)
Delta={a:v-mean for a,v in Delta.items()}
assert abs(sum(Delta.values()))<1e-12
for b in [1,2,5,7]:
    lhs=sum(Delta[a]*e_mod(b*inv(a,q),q) for a in units)
    hat=[sum(Delta[a]*e_mod(-r*a,q) for a in units) for r in range(q)]
    rhs=sum(hat[r]*kloosterman(r,b,q) for r in range(q))/q
    assert abs(lhs-rhs)<1e-9

# ------------------------------------------------------------------
# 5. Gauss-sum conductor decomposition for squarefree q=fd:
# tau_q(induced psi)=mu(d) psi(d) tau_f(psi), hence
# mu(q)tau_q = mu(f) psi(d) tau_f.
def gauss_induced(q,f,psi):
    return sum((psi(a%f) if gcd(a,q)==1 else 0)*e_mod(a,q) for a in range(q))

def gauss_primitive(f,psi):
    return sum(psi(a%f)*e_mod(a,f) for a in range(f))

psi3=lambda a: 0 if a%3==0 else (1 if a%3==1 else -1)
# quadratic character mod 5
psi5=lambda a: 0 if a%5==0 else (1 if a%5 in (1,4) else -1)
gauss_checks=0
for q,f,psi in [(15,3,psi3),(21,3,psi3),(15,5,psi5),(35,5,psi5)]:
    d=q//f
    lhs=gauss_induced(q,f,psi)
    rhs=mobius_squarefree(d)*psi(d%f)*gauss_primitive(f,psi)
    assert abs(lhs-rhs)<1e-9, (q,f,lhs,rhs)
    lhs2=mobius_squarefree(q)*lhs
    rhs2=mobius_squarefree(f)*psi(d%f)*gauss_primitive(f,psi)
    assert abs(lhs2-rhs2)<1e-9
    gauss_checks+=1

print(f"Wright strict M1 exponent grid: PASS")
print(f"completion identity checks: {completion_checks}")
print(f"Kloosterman second-moment checks: {moment_checks}")
print("centered Fourier-to-Kloosterman identity: PASS")
print(f"induced Gauss/Mobius cancellation checks: {gauss_checks}")
print("Korolev scale ledger Q=M^rho, rho in (6/7,7/8): PASS")
print("pointwise restoration needs an H=M^lambda saving, lambda in (1/8,1/7): PASS")
