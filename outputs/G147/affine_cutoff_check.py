from fractions import Fraction
from itertools import combinations
import random


def aggregate(cutoffs, theta):
    out = {}
    for e, w in zip(cutoffs, theta):
        out[e] = out.get(e, Fraction(0)) + w
    return sorted(out.items())


def F(t, cutoffs, theta):
    return sum((w for e, w in zip(cutoffs, theta) if t <= e), Fraction(0))


def subsets(exps):
    n = len(exps)
    for r in range(1, n + 1):
        for I in combinations(range(n), r):
            s = sum((exps[i] for i in I), Fraction(0))
            mu = -1 if r % 2 else 1
            yield s, mu


def W_sharp(exps, eta):
    # normalized by log N: sum_{d|m,d<=N^eta} mu(d) log d / log N
    return sum((mu * s for s, mu in subsets(exps) if s <= eta), Fraction(0))


def W_direct(exps, cutoffs, theta):
    return sum((w * W_sharp(exps, e) for e, w in zip(cutoffs, theta)), Fraction(0))


def W_kernel(exps, cutoffs, theta):
    return sum((mu * s * F(s, cutoffs, theta) for s, mu in subsets(exps)), Fraction(0))


def check_one(cutoffs, theta, exps):
    assert sum(theta) == 1
    a = W_direct(exps, cutoffs, theta)
    b = W_kernel(exps, cutoffs, theta)
    assert a == b, (a, b, cutoffs, theta, exps)
    return a

# A deliberately oscillatory example with a repeated minimum cutoff.
cutoffs = [Fraction(1, 5), Fraction(1, 5), Fraction(1, 4), Fraction(1, 3)]
theta = [Fraction(2), Fraction(-3), Fraction(-4), Fraction(6)]  # sum = 1
assert sum(theta) == 1
agg = aggregate(cutoffs, theta)
eta_min = min(cutoffs)
eta_max = max(cutoffs)
assert F(Fraction(0), cutoffs, theta) == 1
assert F(eta_min, cutoffs, theta) == 1            # minimum endpoint is frozen too
assert F(Fraction(21, 100), cutoffs, theta) == 2 # oscillatory intermediate plateau
assert F(Fraction(13, 50), cutoffs, theta) == 6  # another intermediate plateau
assert F(eta_max, cutoffs, theta) == 6           # max endpoint atom need not vanish
assert F(Fraction(34, 100), cutoffs, theta) == 0 # strict upper plateau

# Frozen semiprime: rho < eta_min; q and m are above eta_max.
semi = [Fraction(1, 10), Fraction(4, 5)]
w_semi = check_one(cutoffs, theta, semi)
assert w_semi == -Fraction(1, 10)

# Frozen pure-parity Omega3: p1*p2 core exponent < eta_min; q-containing divisors above eta_max.
omega3 = [Fraction(1, 20), Fraction(1, 20), Fraction(4, 5)]
w_omega3 = check_one(cutoffs, theta, omega3)
assert w_omega3 == 0

# Random exact checks for the kernel identity with signed weights and repeated cutoffs.
rng = random.Random(147)
for _ in range(500):
    cs = [Fraction(rng.randint(5, 20), 100) for _ in range(4)]
    ws = [Fraction(rng.randint(-7, 7)) for _ in range(3)]
    ws.append(Fraction(1) - sum(ws))
    exps = [Fraction(rng.randint(1, 45), 100) for _ in range(rng.choice([2, 3, 4]))]
    check_one(cs, ws, exps)

print('PASS exact affine kernel identity: 500 random signed/repeated-cutoff cases')
print('aggregated cutoffs/weights =', agg)
print('F(eta_min) =', F(eta_min, cutoffs, theta), '(must equal 1)')
print('F(eta_max) =', F(eta_max, cutoffs, theta), '(endpoint atom may be nonzero)')
print('F(t>eta_max) =', F(Fraction(34, 100), cutoffs, theta))
print('frozen semiprime W_F/logN =', w_semi)
print('frozen Omega3 physical W_F/logN =', w_omega3)
