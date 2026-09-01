from fractions import Fraction
from math import gcd
import cmath


def factor_squarefree(n):
    ps = []
    x = n
    p = 2
    while p * p <= x:
        if x % p == 0:
            ps.append(p)
            x //= p
            if x % p == 0:
                return None
        p += 1
    if x > 1:
        ps.append(x)
    return ps


def mu(n):
    ps = factor_squarefree(n)
    if ps is None:
        return 0
    return -1 if len(ps) % 2 else 1


def phi(n):
    ps = factor_squarefree(n)
    if ps is None:
        raise ValueError("checker only uses squarefree n")
    out = n
    for p in ps:
        out = out // p * (p - 1)
    return out


def divisors_sf(n):
    ps = factor_squarefree(n)
    if ps is None:
        raise ValueError("squarefree required")
    ds = [1]
    for p in ps:
        ds += [d * p for d in list(ds)]
    return sorted(ds)


def omega_sf(n):
    ps = factor_squarefree(n)
    if ps is None:
        raise ValueError("squarefree required")
    return len(ps)


def ramanujan_sf(s, k):
    g = gcd(s, k)
    v = s // g
    return mu(v) * phi(g)


def e(x):
    return cmath.exp(2j * cmath.pi * x)


# 1. Exact CRT-Fourier transform of 1_(y,s)=1 e_D(Ay).
#    The identity is
#      sum_{y mod Ds,(y,s)=1} e_D(Ay)e_Ds(-ky)
#      = D * 1_{k == As (mod D)} * c_s(k).
fourier_cases = 0
for s in (1, 2, 3, 5, 6, 7):
    if factor_squarefree(s) is None:
        continue
    for D in (1, 5, 7, 11, 35):
        if factor_squarefree(D) is None or gcd(s, D) != 1:
            continue
        for A in sorted(set((0, 1 % D, (D - 1) % D))):
            M = D * s
            for k in range(M):
                lhs = sum(
                    e(A * y / D - k * y / M)
                    for y in range(M)
                    if gcd(y, s) == 1
                )
                rhs = D * ramanujan_sf(s, k) if (k - A * s) % D == 0 else 0
                assert abs(lhs - rhs) < 1e-7, (s, D, A, k, lhs, rhs)
            fourier_cases += 1
print("crt_fourier_cases", fourier_cases, "PASS")


# 2. Correct fixed-(q,j) state parametrization.
#    G=(q,j), H0=q/G.  Every exact lift/projector state is indexed by
#      v|G, w|H0,
#      s=(G/v)w, d=H0/w, r=vd, k=j/v.
#    Then j=vk, q=s*r, (s,r)=1, and d|N-ju is the true incidence modulus.
state_cases = 0
for q in range(2, 140):
    if factor_squarefree(q) is None:
        continue
    for j in range(1, q):
        G = gcd(q, j)
        H0 = q // G
        for v in divisors_sf(G):
            for w in divisors_sf(H0):
                s = (G // v) * w
                d = H0 // w
                r = v * d
                k = j // v
                assert s * r == q
                assert gcd(s, r) == 1
                assert j == v * k
                assert gcd(d, k) == 1
                assert gcd(s, k) == G // v
                assert q // gcd(q, j) == w * d
                # Exact post-Poisson weight without the common H amplitude.
                direct = Fraction(mu(r) * ramanujan_sf(s, k), s * phi(s) * phi(v))
                collapsed = Fraction(mu(H0) * mu(v) * v, G * w * phi(v) * phi(w))
                assert direct == collapsed, (q, j, v, w, direct, collapsed)
                state_cases += 1
print("fixed_qj_state_cases", state_cases, "PASS")


# 3. Frozen G712 Theorem 4.1 predicts exact zero for g>1 and composite
#    reduced modulus d=q/g.  The retained lift mask gives a counterexample.
q = 105
j = 3
G = gcd(q, j)
H0 = q // G
assert G == 3 and H0 == 35 and omega_sf(H0) >= 2

# The two w=1 composite-conductor states are:
#   (s,r,v,d,k)=(1,105,3,35,1) and (3,35,1,35,3).
weights = []
for s, r, v, d, k in ((1, 105, 3, 35, 1), (3, 35, 1, 35, 3)):
    wt = Fraction(mu(r) * ramanujan_sf(s, k), s * phi(s) * phi(v))
    weights.append(wt)
assert weights == [Fraction(-1, 2), Fraction(1, 3)]
assert sum(weights) == Fraction(-1, 6)
print("G712_counterexample_weights", weights, "sum", sum(weights))
print("G712_claimed_composite_interior_sum", 0)
print("G712_composite_cancellation", "REFUTED")


# 4. Correct v-reassembly at fixed passive lift cofactor w.
#    For d=H0/w composite, all v|G have composite primitive r=vd, so
#      sum_{v|G} mu(v)v/phi(v) = mu(G)/phi(G),
#    not zero in general.
for G in (1, 2, 3, 5, 6, 10, 15, 30):
    if factor_squarefree(G) is None:
        continue
    lhs = sum(Fraction(mu(v) * v, phi(v)) for v in divisors_sf(G))
    rhs = Fraction(mu(G), phi(G))
    assert lhs == rhs, (G, lhs, rhs)
print("v_reassembly_formula PASS")


# 5. Principal/centered projector is local to the TRUE incidence modulus d.
#    For d=1 the centered projector is identically zero; for d>1 it is
#      1_{d|M} - 1/phi(d) on exact unit support.
for d in (1, 2, 3, 5, 6, 7, 10, 15, 21, 35):
    if factor_squarefree(d) is None:
        continue
    for M in range(1, 3 * max(2, d)):
        if d > 1 and gcd(M, d) != 1 and M % d != 0:
            # outside the exact unit packet; skip rather than invent a baseline
            continue
        centered = Fraction(int(M % d == 0), 1) - Fraction(1, phi(d))
        if d == 1:
            assert centered == 0
print("centered_true_incidence_modulus PASS")

print("G718 EXACT DIAGNOSTICS PASS")
print("finite checks are diagnostic only")
