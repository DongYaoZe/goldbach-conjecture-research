from fractions import Fraction as F
from itertools import combinations, permutations
from math import factorial


def windows(beta, nu):
    gamma = beta - 2 * nu
    L1 = 3 * beta - 2 * nu - F(3, 2)
    U1 = 2 - 3 * beta + 2 * nu
    L2 = 4 * beta - 4 * nu - 2
    U2 = F(3, 2) - 2 * beta
    return gamma, L1, U1, L2, U2


def fc_lower(beta):
    if beta <= F(7, 12):
        return 2 * beta - F(9, 8)
    if beta <= F(9, 14):
        return (11 * beta - 6) / 10
    if beta <= F(13, 20):
        return (5 * beta - 3) / 2
    return (20 * beta - 11) / 16


def criterion(beta, nu):
    return (
        F(1, 2) < beta < F(3, 4)
        and F(0) <= nu < beta - F(1, 2)
        and nu > fc_lower(beta)
    )


def direct_feasible(beta, nu):
    if not (F(1, 2) < beta < F(3, 4) and F(0) <= nu < beta - F(1, 2)):
        return False
    gamma, L1, U1, L2, U2 = windows(beta, nu)
    if not (L1 < U1 and L2 < U2):
        return False
    cap = min(L1, L2)
    if cap <= 0:
        return False
    intervals = sorted([(L1, U1), (L2, U2)])
    components = []
    for left, right in intervals:
        if not components or left >= components[-1][1]:
            components.append([left, right])
        else:
            components[-1][1] = max(components[-1][1], right)
    # A first-crossing interval is (T,T+cap], with T>cap.
    return any(right - max(left, cap) > cap for left, right in components)


def threshold(beta, nu):
    gamma, L1, U1, L2, U2 = windows(beta, nu)
    if beta <= F(7, 12):
        return U2 / 2
    if beta <= F(13, 20):
        return U1 / 2
    return U2 / 2


def in_union(x, intervals):
    return any(left < x < right for left, right in intervals)


# 1. Exact equivalence of the piecewise projection to literal interval fitting.
checked = 0
for db in range(1, 360):
    beta = F(1, 2) + F(db, 1440)
    if beta >= F(3, 4):
        break
    for dn in range(0, 400):
        nu = F(dn, 1600)
        if nu >= beta - F(1, 2):
            break
        assert direct_feasible(beta, nu) == criterion(beta, nu), (beta, nu)
        checked += 1
print("piecewise feasibility cells:", checked)

# 2. For every exact-grid feasible cell, check the explicit threshold, source lengths,
#    union coverage, and large-numerator-gcd trivial-tail interval.
selected = 0
for db in range(1, 360):
    beta = F(1, 2) + F(db, 1440)
    if beta >= F(3, 4):
        break
    for dn in range(0, 400):
        nu = F(dn, 1600)
        if not criterion(beta, nu):
            continue
        gamma, L1, U1, L2, U2 = windows(beta, nu)
        cap = min(L1, L2)
        T = threshold(beta, nu)
        hi = T + cap
        intervals = [(L1, U1), (L2, U2)]

        assert T > cap
        assert hi < gamma
        assert hi < F(1, 2)
        assert gamma - T < F(1, 2)

        # Verify no uncovered open gap intersects the selected interval.
        points = sorted(set([T, hi, L1, U1, L2, U2]))
        for x, y in zip(points, points[1:]):
            left = max(x, T)
            right = min(y, hi)
            if left >= right:
                continue
            mid = (left + right) / 2
            assert in_union(mid, intervals), (beta, nu, cap, T, intervals, mid)

        # Route156/161 large-gcd tail condition.
        tail_lo = 2 * beta - 3 * nu - 1
        tail_hi = 1 - beta + nu
        assert tail_lo < T
        assert hi < tail_hi
        selected += 1
print("threshold/source/descent cells:", selected)

# 3. Key breakpoint arithmetic.
assert fc_lower(F(9, 16)) == 0
assert fc_lower(F(7, 12)) == F(1, 24)
assert fc_lower(F(9, 14)) == F(3, 28)
assert fc_lower(F(13, 20)) == F(1, 8)
assert fc_lower(F(3, 4)) == F(1, 4)
assert F(3, 4) - F(1, 2) == F(1, 4)
print("breakpoints: PASS")

# 4. Independent finite verification of the first-crossing probability formula.
primes = [2, 3, 5, 7, 11]
instances = 0
for k in range(2, 6):
    ps = primes[:k]
    u = 1
    for p in ps:
        u *= p
    for Y in [2, 3, 5, 7, 10, 20, 30]:
        if not (1 < Y < u):
            continue
        counts = {}
        for perm in permutations(ps):
            d = 1
            for p in perm:
                d *= p
                if d > Y:
                    break
            counts[d] = counts.get(d, 0) + 1

        total = F(0)
        for s in range(1, k + 1):
            choose = factorial(k) // (factorial(s) * factorial(k - s))
            for subset in combinations(ps, s):
                d = 1
                for p in subset:
                    d *= p
                if d <= Y:
                    continue
                crossing_primes = sum(1 for p in subset if d // p <= Y)
                if not crossing_primes:
                    continue
                lam = F(crossing_primes, s * choose)
                assert F(counts.get(d, 0), factorial(k)) == lam
                total += lam
        assert total == 1
        instances += 1
print("finite first-crossing instances:", instances)
print("ALL ASSERTIONS PASSED")
