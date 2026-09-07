from fractions import Fraction
from math import gcd

# Diagnostic exponent and finite modular checks for G993.

def inv(a,m):
    return pow(a,-1,m)

# M2 source/modulus exponent rho = log_u Q = 1/(2 beta).
for beta, rho in [(Fraction(4,7), Fraction(7,8)), (Fraction(7,12), Fraction(6,7))]:
    assert rho == 1/(2*beta)
    print(f"beta={beta} rho={rho}")
assert min(Fraction(7,8),Fraction(6,7)) == Fraction(6,7)
print("uniform_BG_volume_requires=(gamma+eta)*k<6/7 PASS")

# Inversion preserves fibers modulo every divisor q1 for unit sets.
for m in [105, 165, 385, 1001]:
    units=[x for x in range(1,m) if gcd(x,m)==1]
    for q1 in [d for d in range(2,m+1) if m%d==0]:
        for a in range(q1):
            lhs=sum(1 for x in units if x%q1==a)
            # inverse residue fiber indexed by inverse(a) when a is a unit; nonunits have no unit fiber
            inv_units=[inv(x,m)%q1 for x in units]
            if gcd(a,q1)==1:
                b=inv(a,q1)
                rhs=sum(1 for y in inv_units if y==b)
                assert lhs==rhs
            else:
                assert lhs==0
print("inverse_map_preserves_divisor_fibers=PASS")

# Exact top additive reciprocity: e_r(A/u) -> reciprocal mod u.
# Check modular identity inv(u,r)/r + inv(r,u)/u = 1/(ru) mod 1 via integer numerator.
count=0
for r in range(3,80,2):
    for u in range(2,70):
        if gcd(r,u)!=1: continue
        num=inv(u,r)*u + inv(r,u)*r - 1
        assert num%(r*u)==0
        count+=1
print(f"additive_reciprocity=PASS {count}")

# A dense interval set A in [R,2R) has at most ceil(R/q1)+1 points in one residue.
# The asymptotic sufficient exponent condition is density loss delta < epsilon*(1-gamma),
# plus theta>gamma for |A|>u^gamma.
examples=[(Fraction(1,10),Fraction(1,100),Fraction(1,20)),
          (Fraction(1,20),Fraction(1,200),Fraction(1,30))]
for gamma,delta,epsilon in examples:
    assert delta < epsilon*(1-gamma)
print("dense_interval_anti_concentration_exponent_test=PASS")

# Bourgain-Garaev bilinear fallback: balanced block theta=rho/2, k1=k2=2.
# Relative power exponent delta_B=(1-2 theta)/8=(1-rho)/8.
for rho in [Fraction(7,8),Fraction(6,7)]:
    theta=rho/2
    delta=(1-2*theta)/8
    assert delta>0
    print(f"balanced_bilinear_rho={rho} theta={theta} saving_exponent={delta}")
print("checks=PASS (diagnostic only)")
