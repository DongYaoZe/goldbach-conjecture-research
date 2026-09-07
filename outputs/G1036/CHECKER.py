from fractions import Fraction
from math import gcd, sqrt, pi
import cmath
import random

# ---------------- exponent ledgers ----------------

def beta_frontier(theta):
    return (Fraction(4,1)-theta)/(Fraction(7,1)-2*theta)

assert beta_frontier(Fraction(0,1)) == Fraction(4,7)
assert beta_frontier(Fraction(1,2)) == Fraction(7,12)

btop = Fraction(7,12)
# G1043 reorientation: Vaughan cutoff U0=H is legal whenever beta<=3/4.
assert btop < Fraction(3,4)
# Reoriented Type-I exponent beta+1/4 has top value 5/6.
assert btop + Fraction(1,4) == Fraction(5,6)

# Neutral Type-II norm identity: UV=P=Hq.
H = 12.0
q = 101.0
U = 17.0
P = H*q
V = P/U
assert abs(sqrt(H*U)*sqrt(q*V) - H*q) < 1e-10
assert abs((sqrt(q*H*U)*sqrt(V))/H - q) < 1e-10

# Any fixed incremental theta>0 gives a fixed N-power saving on a compact beta-cell.
theta = Fraction(1,100)
for beta in [Fraction(23,40), Fraction(29,50), Fraction(7,12)-Fraction(1,1000)]:
    assert beta > Fraction(1,2)
    c = theta*(beta-Fraction(1,2))
    assert c > 0

# ---------------- exact pre-Cauchy identities ----------------

def e_q(a, q):
    return cmath.exp(2j*pi*((a % q)/q))

def inv(a, q):
    return pow(a, -1, q)

def S(a, b, q):
    return sum(e_q(a*x + b*inv(x,q), q) for x in range(1,q) if gcd(x,q)==1)

rng = random.Random(1036)
for q0 in [5,7,11]:
    N = 2
    # Choose a literal finite material/factor packet on unit u,v.
    hs = [1,2]
    us = [u for u in range(1,q0) if gcd(u,q0)==1][:3]
    vs = [v for v in range(1,q0) if gcd(v,q0)==1][:4]
    Hnorm = len(hs)
    A = {(h,u): complex(rng.randint(-2,2), rng.randint(-2,2)) for h in hs for u in us}
    B = {v: complex(rng.randint(-2,2), rng.randint(-2,2)) for v in vs}

    # Original one-factor Type-II packet.
    direct = 0j
    for h in hs:
        for u in us:
            for v in vs:
                direct += A[h,u]*B[v]*e_q(N*h*inv((u*v) % q0, q0), q0)
    direct /= Hnorm

    # Complete only v; build Bhat and physical ratio vector Gamma.
    Bhat = {}
    for k in range(q0):
        Bhat[k] = sum(B[v]*e_q(-k*v, q0) for v in vs)

    Gamma = {z:0j for z in range(q0)}
    for h in hs:
        for u in us:
            z = (N*h*inv(u,q0)) % q0
            Gamma[z] += A[h,u]

    kl = 0j
    for z in range(q0):
        for k in range(q0):
            kl += Gamma[z]*Bhat[k]*S(z,k,q0)
    kl /= (Hnorm*q0)

    # Exact de-completion/unit-coordinate form.
    Ufield = {}
    for x in range(1,q0):
        if gcd(x,q0)==1:
            Ufield[x] = sum(Gamma[z]*e_q(z*x,q0) for z in range(q0))
    unit = 0j
    for x in Ufield:
        vinv = inv(x,q0)
        unit += Ufield[x]*B.get(vinv,0j)
    unit /= Hnorm

    assert abs(direct-kl) < 1e-8, (q0,direct,kl)
    assert abs(direct-unit) < 1e-8, (q0,direct,unit)

    # Parseval for the ratio Fourier field on the full residue group.
    Uall = [sum(Gamma[z]*e_q(z*x,q0) for z in range(q0)) for x in range(q0)]
    lhs = sum(abs(v)**2 for v in Uall)
    rhs = q0*sum(abs(Gamma[z])**2 for z in range(q0))
    assert abs(lhs-rhs) < 1e-8

print('G1036_DIAGNOSTICS=PASS')
print('legacy_total_theta_frontier: beta=(4-theta)/(7-2theta), theta=1/2 -> 7/12')
print('reoriented_typeI_top_exponent=5/6')
print('typeII_ratio_energy_plus_completion=neutral_q_per_modulus')
print('exact_unit_coordinate_decompletion=PASS')
print('remaining_incremental_theta: any fixed theta>0 on compact strict beta cells')
