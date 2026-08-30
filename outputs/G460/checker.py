from fractions import Fraction
from math import gcd


def F(n, d=1):
    return Fraction(n, d)


def mminus(beta):
    return 2 - 3 * beta


def mplus(beta):
    return 4 * beta - 2


def a(beta):
    return 3 * beta - F(3, 2)


def b(beta):
    return F(3, 2) - 2 * beta


def hostile(beta, tau, eps):
    s1 = a(beta) - eps
    s2 = b(beta) - tau + eps
    eta = beta - F(1, 2)
    kap = eta - s2
    x = tau + s1
    return s1, s2, eta, kap, x


# Exact symbolic identities on a rational grid of strict hostile cells.
count = 0
for ib in range(1, 120):
    beta = F(4, 7) + (F(7, 12) - F(4, 7)) * F(ib, 120)
    mm, mp = mminus(beta), mplus(beta)
    for it in range(1, 80):
        tau = mm + (mp - mm) * F(it, 80)
        # Choose epsilon below every relevant strict-cell margin.
        eps = min(a(beta), tau - mm, mp - tau, b(beta) - tau) / 20
        if eps <= 0:
            continue
        s1, s2, eta, kap, x = hostile(beta, tau, eps)
        assert s1 > 0 and s2 > 0
        assert s1 + s2 == beta - tau
        assert kap == tau - mm - eps
        assert x == F(1, 2) + kap
        assert kap > 0
        assert kap < 7 * beta - 4 < F(1, 12)
        # Collision rigidity: H*T2 is much shorter than q=N^(1/2).
        assert eta + s2 < F(1, 2)
        # Resonant FS branch B: Q^(5/4)P^(3/4)T1^(1/2)
        # and Q P^(3/4)T1 are both power-saving.
        er1 = F(5, 8) + F(3, 4) * tau + F(1, 2) * s1
        er2 = F(1, 2) + F(3, 4) * tau + s1
        assert er1 < 1 and er2 < 1
        # Nonresonant energy after injectivity and complete frequency Parseval.
        # E_nr <= Q^2 * X * K, so relative to Q^2*X the energy defect is K.
        e_target = 1 + x
        e_nr = 1 + x + kap
        assert e_nr - e_target == kap
        # Shparlinski/Vinogradov bilinear form: A-energy H*T2 and
        # B-energy X*(1+K) give per-q size M*sqrt(K) on K>1 cells.
        per_q_exp = F(1, 2) * (F(1, 2) + eta + s2 + x + kap)
        assert per_q_exp == beta + kap / 2
        global_exp = per_q_exp + F(1, 2) - eta
        assert global_exp == 1 + kap / 2
        # Positive B-energy has an unavoidable Cauchy occupancy X^2/q = X*K.
        assert 2 * x - F(1, 2) == x + kap
        # Final normalized amplitude leaves sqrt(K).
        final_defect = kap / 2
        assert final_defect < F(1, 24)
        count += 1


# Toy collision check: if 2 H T < q, nonresonant prime-denominator
# fractions are injective modulo q; resonances t|h collapse exactly to k=h/t.
q = 1009
H = 20
t_primes = [11, 13, 17, 19]
assert 2 * H * max(t_primes) < q
seen = {}
for t in t_primes:
    inv_t = pow(t, -1, q)
    for h in list(range(-H, 0)) + list(range(1, H + 1)):
        z = (h * inv_t) % q
        if h % t == 0:
            k = h // t
            assert z == k % q
            continue
        key = z
        if key in seen:
            raise AssertionError((key, seen[key], (h, t)))
        seen[key] = (h, t)


# Constant hostile kappa on three distinct primes: (mu*mu)(p1 p2 p3)=(-2)^3=-8.
def mobius_squarefree(n):
    x = n
    parity = 0
    p = 2
    while p * p <= x:
        if x % p == 0:
            x //= p
            parity ^= 1
            if x % p == 0:
                return 0
            while x % p == 0:
                x //= p
        p += 1
    if x > 1:
        parity ^= 1
    return -1 if parity else 1


def divisors(n):
    return [d for d in range(1, n + 1) if n % d == 0]


def kappa(n):
    return sum(mobius_squarefree(d) * mobius_squarefree(n // d) for d in divisors(n))

assert kappa(2 * 3 * 5) == -8
assert kappa(3 * 5 * 7) == -8

print(f"PASS G460 exact M1 resonance/nonresonance ledger on {count} strict rational cells")
print("collision rigidity toy check: PASS")
print("hostile kappa=-8 check: PASS")
