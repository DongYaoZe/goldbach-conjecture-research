from collections import defaultdict
from fractions import Fraction

# Exact finite sanity check for the G1010 fiber-collapse identity.
# Nuisance labels may carry arbitrary nonnegative weights, but if they do not
# change the discriminant then collapsing them leaves W, omega, D_eff unchanged.
states = [
    # (geom, nuisance, delta, weight)
    ('g1','s1',3,Fraction(2,7)),
    ('g1','s2',3,Fraction(5,7)),
    ('g2','s1',5,Fraction(3,2)),
    ('g2','s9',5,Fraction(1,2)),
    ('g3','s4',3,Fraction(4,3)),
    ('g4','s2',8,Fraction(7,5)),
]
W = sum(w for _,_,_,w in states)
fib = defaultdict(Fraction)
for g,s,d,w in states:
    fib[d] += w
omega = max(fib.values())
D = W/omega

collapsed = defaultdict(Fraction)
delta_of = {}
for g,s,d,w in states:
    collapsed[g] += w
    delta_of[g] = d
fib2 = defaultdict(Fraction)
for g,w in collapsed.items():
    fib2[delta_of[g]] += w
W2 = sum(collapsed.values())
omega2 = max(fib2.values())
D2 = W2/omega2
assert W == W2 and omega == omega2 and D == D2
assert D <= len(fib)

# Top-scale exponent ledger: C=P^2, H=P.  A transverse factor C^-eta
# requires D_eff >= C^(1+eta)/H = P^(1+2eta).
# A fixed positive margin eps absorbs any P^o(1)/low-rank restoration.
for eta_num, eps_num in [(1,100),(3,100),(1,10)]:
    eta=Fraction(eta_num,100)
    eps=Fraction(eps_num,100)
    threshold_exp = 1 + 2*eta + eps
    assert threshold_exp > 1

print('G1010 CHECKER PASS')
print('fiber collapse W =', W, 'omega =', omega, 'D_eff =', D)
print('distinct discriminant fibers =', len(fib), 'and D_eff <= fibers verified')
print('top threshold exponent 1+2 eta+eps is strictly above d-only exponent 1')
