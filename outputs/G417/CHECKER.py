from fractions import Fraction as F
from math import gcd


def divisors(n):
    return [d for d in range(1, n + 1) if n % d == 0]


def mobius(n):
    if n == 1:
        return 1
    m = n
    w = 0
    p = 2
    while p * p <= m:
        if m % p == 0:
            m //= p
            w += 1
            if m % p == 0:
                return 0
            while m % p == 0:
                m //= p
        p += 1
    if m > 1:
        w += 1
    return -1 if w % 2 else 1


def kappa(n):
    return sum(mobius(d) * mobius(n // d) for d in divisors(n))


def cubefree_split(n):
    """Return (s,v) with n=s^2 v, s,v squarefree coprime, or None if kappa(n)=0."""
    m = n
    s = 1
    v = 1
    p = 2
    while p * p <= m:
        e = 0
        while m % p == 0:
            m //= p
            e += 1
        if e >= 3:
            return None
        if e == 2:
            s *= p
        elif e == 1:
            v *= p
        p += 1
    if m > 1:
        v *= m
    return s, v


# Exact kappa squarepart decomposition.
for n in range(1, 1201):
    kv = kappa(n)
    sv = cubefree_split(n)
    if kv == 0:
        # cubefree_split can still return a pair for numbers where cancellation gives zero only if impossible.
        if sv is not None:
            s, v = sv
            assert s * s * v == n
            assert kappa(v) == kv
    else:
        assert sv is not None
        s, v = sv
        assert s * s * v == n
        assert gcd(s, v) == 1
        assert mobius(s) != 0 and mobius(v) != 0
        assert kv == kappa(v), (n, kv, s, v, kappa(v))


# Primitive-root FS27 exponents.
def raw(beta):
    return 2 * beta - F(3, 4), 1 - beta


def b(beta):
    return F(3, 2) - 2 * beta


def d(beta):
    return 6 * beta - F(11, 4)


def e1(beta, tau):
    # Q P R^(1/2)
    return F(1, 2) + beta / 2 + tau / 2


def e2(beta, tau):
    # Q^(5/4) P^(1/2) R
    return F(5, 8) + beta - tau / 2


assert raw(F(7, 12))[0] == raw(F(7, 12))[1] == F(5, 12)
assert (2 * F(9, 16) - F(3, 4)) == b(F(9, 16))
assert d(F(11, 20)) == F(11, 20)
assert d(F(13, 24)) - (1 - F(13, 24)) == F(1, 24)
# Limiting collar deficits and normalized sufficient gains.
beta_top = F(7, 12)
lo_top, hi_top = raw(beta_top)
b_top = b(beta_top)
assert (lo_top - b_top) / 2 == F(1, 24)
assert (beta_top - hi_top) / 2 == F(1, 12)
assert (lo_top - b_top) / (2 * (beta_top - b_top)) == F(1, 6)  # residual R gain
assert (beta_top - hi_top) / (2 * beta_top) == F(1, 7)  # prime P gain

samples = [
    (F(13, 24) + F(1, 1000), "A"),
    (F(11, 20) - F(1, 1000), "A"),
    (F(11, 20) + F(1, 1000), "B1"),
    (F(9, 16) - F(1, 1000), "B1"),
    (F(9, 16) + F(1, 1000), "B2"),
    (F(4, 7) - F(1, 1000), "B2"),
    (F(4, 7) + F(1, 1000), "C"),
    (F(7, 12) - F(1, 1000), "C"),
]
for beta, reg in samples:
    lo, hi = raw(beta)
    bb = b(beta)
    assert bb < hi
    assert lo < hi
    assert 2 * bb > beta  # unique U1 upper prime; residual scales lie below b.
    if reg == "A":
        dd = d(beta)
        assert lo < bb < hi < dd
        assert dd - hi == 7 * beta - F(15, 4)
    elif reg == "B1":
        assert lo < bb < hi < beta
        assert beta - hi == 2 * beta - 1
    else:
        assert bb < lo < hi < beta
        assert lo - bb == 4 * beta - F(9, 4)
        assert beta - hi == 2 * beta - 1

    # Raw window exactly matches both term exponents < 1.
    mid = (lo + hi) / 2
    assert e1(beta, mid) < 1 and e2(beta, mid) < 1
    assert e1(beta, hi) == 1
    assert e2(beta, lo) == 1


# Pointwise deficit/gain formulas on failing sides.
for beta in [F(137, 250), F(14, 25), F(23, 40), F(29, 50)]:
    lo, hi = raw(beta)
    # upper excess is (tau-hi)/2
    tau_u = (hi + beta) / 2
    if tau_u <= beta:
        assert e1(beta, tau_u) - 1 == (tau_u - hi) / 2
    # lower excess is (lo-tau)/2 when a lower collar exists
    bb = b(beta)
    if bb < lo:
        tau_l = (bb + lo) / 2
        assert e2(beta, tau_l) - 1 == (lo - tau_l) / 2


# Exact numerator descent phase: e_q(K*x^{-1}) equals e_{q'}(K'*x^{-1}) modulo 1.
for q in range(2, 80):
    for K in range(1, 100):
        dd = gcd(K, q)
        qp, Kp = q // dd, K // dd
        assert gcd(Kp, qp) == 1
        for x in range(1, q):
            if gcd(x, q) != 1:
                continue
            lhs_num = (K * pow(x, -1, q)) % q
            # Compare rational phases modulo integers.
            rhs_num = (Kp * pow(x % qp, -1, qp)) % qp if qp > 1 else 0
            assert (F(lhs_num, q) - (F(rhs_num, qp) if qp > 1 else F(0))).denominator == 1


# Squarepart attachment exponents and source-length implications.
def sq_e1(beta, nu, tau):
    rho = beta - 2 * nu - tau
    return nu + F(1, 2) + tau + rho / 2


def sq_e2(beta, nu, tau):
    rho = beta - 2 * nu - tau
    return nu + F(5, 8) + tau / 2 + rho


def sq_lo(beta, nu):
    return 2 * beta - 2 * nu - F(3, 4)

for beta, nu in [
    (F(11, 20), F(1, 100)),
    (F(9, 16), F(1, 32)),
    (F(4, 7), F(1, 20)),
    (F(7, 12) - F(1, 100), F(1, 16)),
]:
    assert F(0) <= nu <= beta / 2
    lo = sq_lo(beta, nu)
    hi = 1 - beta
    assert sq_e2(beta, nu, lo) == 1
    assert sq_e1(beta, nu, hi) == 1
    phys_hi = beta - 2 * nu
    if lo < min(hi, phys_hi):
        tau = (lo + min(hi, phys_hi)) / 2
        rho = beta - 2 * nu - tau
        assert rho >= 0
        assert sq_e1(beta, nu, tau) < 1
        assert sq_e2(beta, nu, tau) < 1
        # Lemma 2.7 source lengths P,R <= Q=N^(1/2).
        assert tau < F(1, 2)
        assert rho < F(1, 2)
        # artificial p|r diagonal S Q R is saving
        assert F(1, 2) + beta - nu - tau < 1
        # bad descended-modulus sector S*PR*max(P,R) is saving
        bad = beta - nu + max(tau, rho)
        assert bad < 1

print("PASS: G417 FS27 raw/U1 collars, gain formulas, numerator descent, and squarepart attachment")
