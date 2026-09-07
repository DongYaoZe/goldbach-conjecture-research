from fractions import Fraction
from math import gcd


def factor(n):
    ps = []
    p = 2
    while p * p <= n:
        if n % p == 0:
            ps.append(p)
            while n % p == 0:
                n //= p
        p += 1
    if n > 1:
        ps.append(n)
    return ps


def squarefree_odd(n):
    if n % 2 == 0:
        return False
    ps = factor(n)
    z = 1
    for p in ps:
        z *= p
    return z == n


def phi(n):
    z = n
    for p in factor(n):
        z = z // p * (p - 1)
    return z


def mobius(n):
    ps = factor(n)
    z = 1
    for p in ps:
        z *= p
    if z != n:
        return 0
    return -1 if len(ps) % 2 else 1


def lcm(a, b):
    return a // gcd(a, b) * b


def delta_p(M, p):
    return Fraction(1 if M % p == 0 else 0, 1) - Fraction(1, p - 1)


def Delta(M, x):
    ans = Fraction(1)
    for p in factor(x):
        ans *= delta_p(M, p)
    return ans


def kappa(x):
    ans = Fraction(1)
    for p in factor(x):
        ans *= Fraction(p - 2, (p - 1) ** 2)
    return ans


def centered(M, d):
    return Fraction(1 if M % d == 0 else 0, 1) - Fraction(1, phi(d))


mods = [n for n in range(3, 80) if squarefree_odd(n)]

# 1. Complete-unit active-mode orthogonality.
cases = 0
for x in mods:
    for y in mods:
        L = lcm(x, y)
        N = 1
        c = 2
        assert gcd(N * c, L) == 1
        units = [r for r in range(L) if gcd(r, L) == 1]
        lhs = sum((Delta(N - c * r, x) * Delta(N - c * r, y) for r in units), Fraction(0)) / len(units)
        rhs = kappa(x) if x == y else Fraction(0)
        assert lhs == rhs, (x, y, lhs, rhs)
        cases += 1
print(f"active_orthogonality_cases {cases} PASS")

# 2. Complete-unit covariance of whole centered projectors.
cases2 = 0
for d in mods[:25]:
    for e in mods[:25]:
        L = lcm(d, e)
        N = 1
        c = 2
        units = [r for r in range(L) if gcd(r, L) == 1]
        lhs = sum((centered(N - c * r, d) * centered(N - c * r, e) for r in units), Fraction(0)) / len(units)
        g = gcd(d, e)
        rhs = Fraction(phi(g) - 1, phi(d) * phi(e))
        assert lhs == rhs, (d, e, lhs, rhs)
        cases2 += 1
print(f"whole_centered_gcd_covariance_cases {cases2} PASS")

# 3. Exact active-expansion diagonalization for a finite modulus family.
Ds = [15, 21, 33, 35, 39, 55, 65, 77]
coeff = {d: Fraction((d % 7) - 3, 5) for d in Ds}
L = 1
for d in Ds:
    L = lcm(L, d)
units = [r for r in range(L) if gcd(r, L) == 1]


def signed_shell(r):
    return sum((mobius(d) * coeff[d] * centered(1 - 2 * r, d) for d in Ds), Fraction(0))


lhs = sum((signed_shell(r) ** 2 for r in units), Fraction(0)) / len(units)
xs = sorted({x for d in Ds for x in range(3, d + 1, 2) if d % x == 0 and x > 1 and squarefree_odd(x)})
rhs = Fraction(0)
for x in xs:
    Bx = Fraction(0)
    for d in Ds:
        if d % x == 0:
            y = d // x
            if gcd(x, y) == 1 and squarefree_odd(y):
                Bx += Fraction(mobius(y), phi(y)) * coeff[d]
    rhs += kappa(x) * Bx * Bx
assert lhs == rhs, (lhs, rhs)
print(f"active_aggregate_diagonalization PASS energy={lhs}")

# 4. In a gcd-pair d1=g*a, d2=g*b, the shared gcd carries no Mobius sign.
for g in mods[:12]:
    for a in mods[:12]:
        for b in mods[:12]:
            if gcd(g, a * b) == 1 and gcd(a, b) == 1:
                assert mobius(g * a) * mobius(g * b) == mobius(a) * mobius(b)
print("gcd_sign_collapse PASS")

# 5. Pointwise central-shell parity lock: no uniform pointwise log saving can follow from Mobius alone.
for d in [15, 35, 77, 143]:
    M = d * d
    vals = [D for D in range(d, 2 * d) if M % D == 0 and squarefree_odd(D) and len(factor(D)) >= 2]
    assert vals == [d], (d, vals)
    assert sum(mobius(D) for D in vals) == 1
print("central_composite_parity_lock PASS")

print("G938_EXACT_DIAGNOSTICS_PASS")
print("finite checks are diagnostic only")
