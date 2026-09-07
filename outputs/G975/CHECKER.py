from fractions import Fraction
from collections import defaultdict


def scales(beta):
    H = beta - Fraction(1, 2)
    R = 2*beta - 1
    G = Fraction(3, 2) - 2*beta
    C = R + 2*G
    U = H + G
    B = C - beta
    rho = B / C
    a = H / C
    delta_p = G / C
    sigma = delta_p / 6
    blackbox_needed = Fraction(1, 4) + a
    return H, R, G, C, U, B, rho, a, delta_p, sigma, blackbox_needed

for b in [Fraction(4, 7), Fraction(23, 40), Fraction(7, 12)]:
    H, R, G, C, U, B, rho, a, dp, sig, need = scales(b)
    assert C == 2 - 2*b
    assert U == 1 - b
    assert 2*U == C
    assert U - 2*H == B
    assert Fraction(1,2)*b - H == Fraction(1,4)*C  # P^(1/2)/H = C^(1/4)
    assert sig < Fraction(1,4)
    assert sig < need

assert scales(Fraction(4,7))[6] == Fraction(1,3)
assert scales(Fraction(7,12))[6] == Fraction(3,10)
assert scales(Fraction(4,7))[7] == Fraction(1,12)
assert scales(Fraction(7,12))[7] == Fraction(1,10)
assert scales(Fraction(4,7))[9] == Fraction(5,72)
assert scales(Fraction(7,12))[9] == Fraction(1,15)
assert scales(Fraction(4,7))[10] == Fraction(1,3)
assert scales(Fraction(7,12))[10] == Fraction(7,20)

# G924 half-material frontier: (4-theta)/(7-2 theta), theta=1/2.
theta = Fraction(1,2)
frontier = (4-theta)/(7-2*theta)
assert frontier == Fraction(7,12)

# Finite toy for prime-residual zero-shift rigidity.
# Choose strict separated ranges with p > H*R and R > 2H.
Hmax = 5
rs = [29, 31, 37, 41, 43]
ps = [251, 257, 263, 269]
states = []
for h in list(range(-Hmax, 0)) + list(range(1, Hmax+1)):
    for r in rs:
        for p in ps:
            states.append((h, r, p))

fibers = defaultdict(list)
for st in states:
    h, r, p = st
    fibers[h*r*p].append(st)

bad = {v: sts for v, sts in fibers.items() if len(sts) != 1}
assert not bad, bad

print('G975_DIAGNOSTICS_PASS')
print('half_material_frontier=', frontier)
print('rho_endpoints=', scales(Fraction(4,7))[6], scales(Fraction(7,12))[6])
print('a_endpoints=', scales(Fraction(4,7))[7], scales(Fraction(7,12))[7])
print('pascadi_sigma_endpoints=', scales(Fraction(4,7))[9], scales(Fraction(7,12))[9])
print('blackbox_needed_endpoints=', scales(Fraction(4,7))[10], scales(Fraction(7,12))[10])
print('prime_residual_toy_states=', len(states))
