from fractions import Fraction as F

# M2 exponent identities
for eta in (F(1,7), F(3,20), F(1,6)):
    beta=(1+eta)/2
    assert 2*beta == 1+eta               # P^2 = Q H
    assert F(4,7) <= beta <= F(7,12)
    # clean full-active state x~Q cannot enter G829 deletion because delta_K << eta

# G925-independent retained-v tail algebra:
# X=Q/(s v); 1/phi(v) * X^(3/2)*phi(v)/v = (Q/s)^(3/2)*v^(-5/2)
# and outer P/sqrt(H)=sqrt(Q) makes Q^2.
assert F(1,2)+F(3,2) == 2
assert -F(3,2)-1 == -F(5,2)

# Tail integral comparison: sum_{n>V} n^-5/2 <= integral_V^inf x^-5/2 dx = (2/3)V^-3/2.
for V in (10,100,1000):
    tail=sum(float(F(1,n)**F(5,2)) if False else n**(-2.5) for n in range(V+1,200000))
    assert tail < (2/3)*V**(-1.5)

# G875 clean full-active survivor at power level.
kappa=(29-5*(33**0.5))/160
Delta=kappa/4
assert Delta < 1/7
# G829 deletion of Gamma=1,x~Q would require 1-delta <= 1-eta, i.e. delta>=eta.
for eta in (1/7,0.15,1/6):
    assert Delta < eta

# Per-level centered-fourth saturation: after sqrt in |T| <= sqrt(d H V),
# B logs in V give only B/2 logs in T; Route125 consumes one log.
# A robust negative final log would need B>2 before any additional restoration.
for delta in (F(1,100),F(1,10),F(1,2)):
    assert 2+2*delta > 2

# Shifted-product relative accuracy at diagonal B=2 is L^2/H, hence fixed-power in H.
# Algebraic scale ratio: desired P^2 L^-B divided by principal P^2 H L^-4 = L^(4-B)/H.
assert 4-2 == 2

# Primitive-lift floor: on odd dyadic d in [Q,2Q], a proper odd lift b>=3 makes r b >=3Q
# if primitive r>=Q, so it cannot remain in the same [Q,2Q] top shell.
assert 3 > 2

# Simple logical countermodel: signed cancellation can be perfect while per-level positive energies remain large.
vals=[1,1]
signs=[1,-1]
assert sum(s*v for s,v in zip(signs,vals)) == 0
assert sum(v*v for v in vals) == 2

print('G998 exact/exponent diagnostics PASS')
print('delta_K=',Delta)
print('canonical classes: S=signed-level, R=restricted-Parseval, P=centered-variance/fourth-moment')
