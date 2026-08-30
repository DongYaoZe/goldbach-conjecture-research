from fractions import Fraction
from collections import defaultdict
from math import gcd

# Exact power-ledger identities.
for beta in [Fraction(4, 7), Fraction(7, 12)]:
    H = beta - Fraction(1, 2)
    P = beta / 2
    Q = Fraction(1, 2)
    L = Q - P
    H2 = 2 * H
    X = H + P
    assert H + L == P       # H*L=P at exponent level
    assert P + L == Q       # P*L=Q
    assert L + H2 == X      # L*H^2=H*P
    assert X + P == Q + H2  # X*P=Q*H^2
    print("beta", beta, "L", L, "H^2", H2, "X", X, "L/H^2", L - H2)

# G475: reciprocal-difference phase and uniqueness of Delta=q*r in a toy P^2>Delta regime.
Pprimes = [11, 13]
seen = {}
for q in Pprimes:
    for r in range(1, 6):
        Delta = q * r
        assert Delta not in seen, (Delta, seen[Delta], (q, r))
        seen[Delta] = (q, r)

checks = 0
for p in [17, 19]:
    for q in Pprimes:
        if p == q:
            continue
        for r in range(1, 5):
            for d in range(21, 80):
                d2 = d + q * r
                if gcd(p, d * d2 * q) != 1:
                    continue
                for A in [-37, 23]:
                    lhs = (A * pow(q, -1, p) * (pow(d, -1, p) - pow(d2, -1, p))) % p
                    rhs = (A * r * pow((d * d2) % p, -1, p)) % p
                    assert lhs == rhs
                    checks += 1
print("G475 phase checks", checks, "Delta injections", len(seen))

# G477: exact six-variable collision equals four-variable grouping x=h*p1, y=p2.
D = 101
Hs = [1, 2, 3]
P1 = [11, 13, 17]
P2 = [19, 23]
fac = {}
for h in Hs:
    for p in P1:
        x = h * p
        assert x not in fac, (x, fac[x], (h, p))
        fac[x] = (h, p)

a = {h: (2 * h - 1) for h in Hs}
b1 = {p: (p % 5 - 2) for p in P1}
b2 = {p: (p % 7 - 3) for p in P2}
ys = []
for h in Hs:
    for p1 in P1:
        for p2 in P2:
            w = a[h] * b1[p1] * b2[p2]
            ys.append((h, p1, p2, w))

direct = 0
for h1, r1, r2, w1 in ys:
    for h2, p1, p2, w2 in ys:
        if (h1 * r1 * r2 - h2 * p1 * p2) % D == 0:
            direct += w1 * w2

alpha = defaultdict(int)
for h in Hs:
    for p1 in P1:
        alpha[h * p1] += a[h] * b1[p1]

grouped = 0
for x1, ax1 in alpha.items():
    for y1 in P2:
        for x2, ax2 in alpha.items():
            for y2 in P2:
                if (x1 * y1 - x2 * y2) % D == 0:
                    grouped += ax1 * b2[y1] * ax2 * b2[y2]
assert direct == grouped
print("G477 direct/grouped weighted collision", direct, grouped, "alpha support", len(alpha))

# Exact G477 centered fiber identity.
rho = defaultdict(int)
T = 0
for h, p1, p2, w in ys:
    t = (h * pow((p1 * p2) % D, -1, D)) % D
    rho[t] += w
    T += w
collision = sum(v * v for v in rho.values())
centered = sum(
    (Fraction(rho.get(t, 0), 1) - Fraction(T, D - 1)) ** 2
    for t in range(1, D)
)
assert centered == Fraction(collision, 1) - Fraction(T * T, D - 1)
print("centered identity PASS; collision=", collision, "T=", T, "centered=", centered)

# ACZ square-root interval-box error at G477 reduced lengths.
for beta in [Fraction(4, 7), Fraction(7, 12), Fraction(23, 40)]:
    H = beta - Fraction(1, 2)
    P = beta / 2
    Q = Fraction(1, 2)
    X = H + P
    sqrt_volume = (2 * X + 2 * P) / 2
    assert sqrt_volume == X + P == Q + 2 * H
print("ACZ scale identity sqrt(volume)=X*P=Q*H^2: PASS")
print("G495 structural checker: PASS")
