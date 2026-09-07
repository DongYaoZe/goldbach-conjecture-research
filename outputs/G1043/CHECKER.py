from fractions import Fraction
from math import gcd, log, sqrt, pi
import cmath


def theta_req(beta):
    # Original G924 material exponent required to beat the legacy Type-I excess.
    return (7*beta - 4) / (2*beta - 1)

b0 = Fraction(4,7)
b1 = Fraction(7,12)
assert theta_req(b0) == 0
assert theta_req(b1) == Fraction(1,2)
# derivative is 1/(2 beta - 1)^2 > 0
for b in [Fraction(23,40), Fraction(29,50), Fraction(7,12)]:
    assert 2*b-1 > 0

# With Vaughan cutoff U0=H=P/Q, source admissibility is exact: P/H=Q,
# and H<=P^(1/3) is equivalent to beta<=3/4.
assert b1 < Fraction(3,4)
# Type-I exponent Q^(3/2) H is beta+1/4 and is <=5/6 at top.
assert b1 + Fraction(1,4) == Fraction(5,6)
# Bad target-gcd family exponent beta+3/8 is <=23/24 at top.
assert b1 + Fraction(3,8) == Fraction(23,24)
# Ratio collision range H*sqrt(P) has exponent 3 beta/2 - 1/2,
# equal to 3/8 only at the excluded top endpoint.
assert Fraction(3,2)*b1 - Fraction(1,2) == Fraction(3,8)

# Exact norm algebra in a Type-II cell: UV=P=Hq.
# sqrt(HU)*sqrt(qV)=sqrt(H*q*UV)=Hq, so neutral Kloosterman
# operator q and prefactor 1/(Hq) leave q per modulus.
H, q, U = 12.0, 101.0, 17.0
P = H*q
V = P/U
lhs = sqrt(H*U)*sqrt(q*V)
assert abs(lhs-H*q) < 1e-9
neutral = q*lhs/(H*q)
assert abs(neutral-q) < 1e-9

# q^{-delta} = H^{-theta} when H=q^(2 beta -1):
# delta = theta(2 beta -1).  Any theta>0 gives a fixed N power
# on a compact strict beta-cell.
theta = Fraction(1,100)
for b in [Fraction(23,40), Fraction(29,50)]:
    delta = theta*(2*b-1)
    assert delta > 0

# Diagnostic: full Kloosterman matrix has operator norm at least q.
# Choose a normalized additive character vector that Fourier-selects one unit x0.
def invmod(a,q):
    return pow(a,-1,q)

def e_q(a,q):
    return cmath.exp(2j*pi*(a % q)/q)

def kloosterman(z,k,q):
    return sum(e_q(z*x + k*invmod(x,q), q) for x in range(1,q) if gcd(x,q)==1)

for q0 in (5,7,11):
    x0 = 1
    beta_vec = [e_q(-k*invmod(x0,q0), q0)/sqrt(q0) for k in range(q0)]
    out=[]
    for z in range(q0):
        out.append(sum(kloosterman(z,k,q0)*beta_vec[k] for k in range(q0)))
    in_norm = sqrt(sum(abs(v)**2 for v in beta_vec))
    out_norm = sqrt(sum(abs(v)**2 for v in out))
    assert abs(in_norm-1) < 1e-9
    assert abs(out_norm-q0) < 1e-8

print('G1043_DIAGNOSTICS=PASS')
print('theta_total_legacy: 0 at 4/7, 1/2 at 7/12')
print('typeI_reoriented_top_exponent=5/6')
print('bad_target_gcd_top_exponent=23/24')
print('ratio_lift_top_exponent=3/8 (strictly below on compact cells)')
print('full_kloosterman_operator_norm_saturation=PASS')
print('remaining_incremental_theta: any fixed theta>0 on compact cells')
