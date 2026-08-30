from fractions import Fraction as F
from math import isqrt

# Exact arithmetic checker for G355.
# 1. kappa = mu*mu local anatomy and unique largest-prime peel.
# 2. Route125/139 exponent ledger under Fouvry--Shparlinski Theorem 3.3.


def factor(n):
    out = []
    d = 2
    while d * d <= n:
        if n % d == 0:
            e = 0
            while n % d == 0:
                n //= d
                e += 1
            out.append((d, e))
        d += 1
    if n > 1:
        out.append((n, 1))
    return out


def mu(n):
    s = 1
    for _, e in factor(n):
        if e >= 2:
            return 0
        s = -s
    return s


def divisors(n):
    ds = [1]
    for p, e in factor(n):
        ds = [d * p**j for d in ds for j in range(e + 1)]
    return ds


def kappa(n):
    return sum(mu(d) * mu(n // d) for d in divisors(n))


def squarefree(n):
    return all(e == 1 for _, e in factor(n))


for n in range(1, 1000):
    fs = factor(n)
    expected = 1
    for _, e in fs:
        if e == 1:
            expected *= -2
        elif e == 2:
            expected *= 1
        else:
            expected = 0
            break
    assert kappa(n) == expected, (n, kappa(n), expected)

for u in range(2, 1000):
    if squarefree(u):
        # Every prime divisor has the exact local coefficient needed in
        # kappa(u)=-(2/log u) sum_{p|u} kappa(u/p) log p.
        # Since sum_{p|u} log p = log u for squarefree u, it is enough to
        # verify kappa(u)=-2*kappa(u/p) for every p|u.
        for p, _ in factor(u):
            r = u // p
            assert kappa(u) == -2 * kappa(r), (u, p, r)

# Linear-form helpers. Keys are alpha,beta,delta,eta,nu,rho.
keys = ("alpha", "beta", "delta", "eta", "nu", "rho")

def add(*forms):
    return {k: sum((f.get(k, F(0)) for f in forms), F(0)) for k in keys}

def scale(c, f):
    return {k: c * f.get(k, F(0)) for k in keys}

def unit(k, c=F(1)):
    return {j: (c if j == k else F(0)) for j in keys}

def clean(f):
    return {k: v for k, v in f.items() if v}

alpha, beta = unit("alpha"), unit("beta")
delta, eta = unit("delta"), unit("eta")
nu, rho = unit("nu"), unit("rho")
qexp = add(alpha, scale(-1, delta))
tau = add(beta, scale(-1, delta), scale(-1, eta), scale(-2, nu), scale(-1, rho))

# F-S Theorem 3.3: Q^(13/10) P^(3/5) + Q^(13/12) P^(5/6).
# Restore full r-family R and v-family V. g|N and h|g have N^o(1) multiplicity.
E1 = add(scale(F(13,10), qexp), scale(F(3,5), tau), nu, rho)
E2 = add(scale(F(13,12), qexp), scale(F(5,6), tau), nu, rho)
assert clean(E1) == {
    "alpha": F(13,10), "beta": F(3,5), "delta": F(-19,10),
    "eta": F(-3,5), "nu": F(-1,5), "rho": F(2,5)
}
assert clean(E2) == {
    "alpha": F(13,12), "beta": F(5,6), "delta": F(-23,12),
    "eta": F(-5,6), "nu": F(-2,3), "rho": F(1,6)
}

# Giant p>Q means tau > alpha-delta, equivalently
# rho < beta-alpha-eta-2nu. Since rho coefficients are positive,
# the worst giant layer is the boundary rho=beta-alpha-eta-2nu.
rho_boundary = add(beta, scale(-1, alpha), scale(-1, eta), scale(-2, nu))

def substitute_rho(f, replacement):
    c = f.get("rho", F(0))
    base = dict(f)
    base["rho"] = F(0)
    return add(base, scale(c, replacement))

E1g = substitute_rho(E1, rho_boundary)
E2g = substitute_rho(E2, rho_boundary)
assert clean(E1g) == {
    "alpha": F(9,10), "beta": F(1), "delta": F(-19,10),
    "eta": F(-1), "nu": F(-1)
}
assert clean(E2g) == {
    "alpha": F(11,12), "beta": F(1), "delta": F(-23,12),
    "eta": F(-1), "nu": F(-1)
}

# Nonprimitive descent: D=(numerator,q), q'=q/D. If P>(Q')^(3/2),
# then Q'<P^(2/3), and trivial q'-count times trivial prime count is < P^(5/3).
Ebad = add(scale(F(5,3), tau), nu, rho)
assert clean(Ebad) == {
    "beta": F(5,3), "delta": F(-5,3), "eta": F(-5,3),
    "nu": F(-7,3), "rho": F(-2,3)
}

# Square-root slice alpha=1/2.
a = F(1,2)
bc_wall = F(10,19)
giant_wall = F(13,24)
assert giant_wall > bc_wall
assert giant_wall - bc_wall == F(7,456)
assert giant_wall + F(11,12) * a == 1       # binding E2 boundary
assert giant_wall + F(9,10) * a == F(119,120)  # E1 still saves 1/120
assert F(5,3) * giant_wall == F(65,72)      # too-giant/nonprimitive trivial branch

print("kappa anatomy OK for n<1000")
print("F-S exponents E1 =", clean(E1))
print("F-S exponents E2 =", clean(E2))
print("giant-boundary E1 =", clean(E1g))
print("giant-boundary E2 =", clean(E2g))
print("square-root open gain: 13/24 - 10/19 =", giant_wall - bc_wall)
print("at beta=13/24: E1=119/120, E2=1, bad-branch=65/72")
print("all exact checks passed")
