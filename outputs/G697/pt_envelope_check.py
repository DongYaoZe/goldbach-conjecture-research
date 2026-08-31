from fractions import Fraction


def gain(mu, kappa, h):
    mu = Fraction(mu)
    kappa = Fraction(kappa)
    h = Fraction(h)
    return min(mu / h, 1 - 4 * kappa / h)


def best_integer(mu, kappa, hmax=500):
    vals = [(gain(mu, kappa, h), h) for h in range(1, hmax + 1)]
    return max(vals)


def continuous(mu, kappa):
    mu = Fraction(mu)
    kappa = Fraction(kappa)
    h = 4 * kappa + mu
    return mu / h, h


def required_mu(kappa, delta):
    kappa = Fraction(kappa)
    delta = Fraction(delta)
    return 4 * kappa * (1 + 4 * delta) / (1 - 4 * delta)


cases = [(2, 3), (3, 3), (4, 3), (2, 1)]
for mu, kappa in cases:
    cg, ch = continuous(mu, kappa)
    ig, ih = best_integer(mu, kappa)
    assert ig <= cg
    print(f"mu={mu} kappa={kappa} continuous_gain={cg} h*={ch} integer_gain={ig} h={ih}")

# Exact balance identity.
for mu in range(1, 10):
    for kappa in range(1, 10):
        g, h = continuous(mu, kappa)
        assert Fraction(mu, 1) / h == 1 - 4 * Fraction(kappa, 1) / h == g

# I30 threshold equivalence for sample rational deltas.
for delta in [Fraction(0), Fraction(1, 100), Fraction(1, 20), Fraction(1, 10)]:
    for kappa in range(1, 6):
        threshold = required_mu(kappa, delta)
        target = Fraction(1, 2) + 2 * delta
        for mu in range(1, 80):
            lhs = continuous(mu, kappa)[0] > target
            rhs = Fraction(mu, 1) > threshold
            assert lhs == rhs

print("G697 PT ENVELOPE CHECK PASS")
