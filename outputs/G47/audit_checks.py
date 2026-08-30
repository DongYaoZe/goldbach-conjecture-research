from __future__ import annotations

import itertools
import math
import random
from bisect import bisect_right

LIMIT = 2_000_000


def sieve(n: int) -> list[int]:
    a = bytearray(b"\x01") * (n + 1)
    a[:2] = b"\x00\x00"
    a[4::2] = b"\x00" * (((n - 4) // 2) + 1)
    r = int(n**0.5)
    for p in range(3, r + 1, 2):
        if a[p]:
            start = p * p
            a[start::2*p] = b"\x00" * (((n - start) // (2*p)) + 1)
    return [2] + [p for p in range(3, n + 1, 2) if a[p]]


PRIMES = sieve(LIMIT)
ODD = PRIMES[1:]


def a(p: int) -> float:
    return (p - 1.0) / (p - 2.0)


def b(p: int) -> float:
    return 1.0 - 1.0 / (p * (p - 1.0))


def c(p: int) -> float:
    return 1.0 - 1.0 / ((p - 1.0) ** 2)


# Truncated constants/products. The omitted tail beyond LIMIT is ~1+O(1/(LIMIT log LIMIT)),
# far below the separation in the finite checks below.
A0 = 1.0
C2 = 1.0
for p in ODD:
    A0 *= b(p)
    C2 *= c(p)

# suffix_b[i] = product b(ODD[j]) for j>=i, truncated at LIMIT.
suffix_b = [1.0] * (len(ODD) + 1)
for i in range(len(ODD) - 1, -1, -1):
    suffix_b[i] = suffix_b[i + 1] * b(ODD[i])

# prefix_a[i] = product a(ODD[j]) for j<i.
prefix_a = [1.0] * (len(ODD) + 1)
for i, p in enumerate(ODD):
    prefix_a[i + 1] = prefix_a[i] * a(p)


def B_ge(p: int) -> float:
    i = bisect_right(ODD, p - 1)
    return suffix_b[i]


def B_gt(y: int) -> float:
    i = bisect_right(ODD, y)
    return suffix_b[i]


def T(p: int) -> float:
    return (p*p - p - 1.0) / (p*p - 2.0)


def F_support(D: set[int]) -> float:
    prod_a = 1.0
    prod_b = 1.0
    for p in D:
        prod_a *= a(p)
        prod_b *= b(p)
    A = A0 / prod_b
    return 2.0 * C2 * prod_a * (1.0 - A)


def prefix_support(q: int, y: int, universe_limit: int | None = None) -> set[int]:
    lim = y if universe_limit is None else min(y, universe_limit)
    return {p for p in ODD if p <= lim and p != q}


def prefix_F(q: int, y: int) -> float:
    # O(log pi(LIMIT)) exact-prefix formula with the common infinite products
    # truncated only beyond LIMIT. y>=q in every call.
    i = bisect_right(ODD, y)
    singular = 2.0 * C2 * prefix_a[i] / a(q)
    missing = b(q) * suffix_b[i]
    return singular * (1.0 - missing)


def previous_prime(x: float) -> int:
    i = bisect_right(PRIMES, int(x)) - 1
    while i >= 0 and PRIMES[i] == 2:
        i -= 1
    return PRIMES[i]


def next_prime(x: float) -> int:
    i = bisect_right(PRIMES, int(x))
    if i >= len(PRIMES):
        raise ValueError("LIMIT too small")
    return PRIMES[i]


def exhaustive_budget_checks() -> list[str]:
    out = []
    # Finite-universe falsification: arbitrary supports using primes <= U,
    # exact integer product budget, compare against all feasible one-hole prefixes.
    for q, U in [(3, 29), (5, 31), (7, 31), (11, 37), (13, 41)]:
        forced = [p for p in ODD if p < q]
        optional = [p for p in ODD if q < p <= U]
        forced_prod = math.prod(forced) if forced else 1
        # Several budgets, deliberately including unsaturated cases.
        candidate_caps = []
        run = forced_prod
        candidate_caps.append(run)
        for p in optional[: min(5, len(optional))]:
            run *= p
            candidate_caps.extend([run, run * 2, max(forced_prod, run - 1)])
        candidate_caps = sorted(set(candidate_caps))
        for cap in candidate_caps:
            best_all = math.inf
            best_D = None
            for mask in range(1 << len(optional)):
                D = set(forced)
                prod = forced_prod
                ok = True
                for j, p in enumerate(optional):
                    if mask >> j & 1:
                        prod *= p
                        if prod > cap:
                            ok = False
                            break
                        D.add(p)
                if not ok:
                    continue
                val = F_support(D)
                if val < best_all:
                    best_all, best_D = val, D
            # all feasible prefixes in same universe
            cutoffs = [q] + optional
            best_pref = math.inf
            best_y = None
            for y in cutoffs:
                D = set(forced) | {p for p in optional if p <= y}
                prod = math.prod(D) if D else 1
                if prod <= cap:
                    val = F_support(D)
                    if val < best_pref:
                        best_pref, best_y = val, y
            rel = abs(best_all - best_pref) / max(best_pref, 1e-300)
            if rel > 5e-12:
                raise AssertionError(("budget-prefix violation", q, U, cap, best_all, best_pref, best_D, best_y))
        out.append(f"budget-prefix exhaustive q={q}, U={U}: passed {len(candidate_caps)} caps")
    return out


def descent_budget_checks(seed: int = 20260828) -> str:
    rng = random.Random(seed)
    trials = 1000
    operations = 0
    for _ in range(trials):
        q = rng.choice([3, 5, 7, 11, 13, 17, 19])
        forced = {p for p in ODD if p < q}
        optional = [p for p in ODD if q < p <= 59]
        D = set(forced)
        for p in optional:
            if rng.random() < 0.35:
                D.add(p)
        old_budget = sum(math.log(p) for p in D)
        old_F = F_support(D)
        # Literal deletion/exchange descent.
        while True:
            inv = None
            included = sorted(p for p in D if p > q)
            for r in included:
                missing_below = [p for p in optional if q < p < r and p not in D]
                if missing_below:
                    inv = (missing_below[0], r)
                    break
            if inv is None:
                break
            p, r = inv
            D0 = D - {r}
            if F_support(D0) <= F_support(D) * (1 + 2e-13):
                D = D0
            else:
                Dnew = D0 | {p}
                if not F_support(Dnew) < F_support(D) * (1 + 2e-13):
                    raise AssertionError(("exchange did not lower F", q, p, r))
                D = Dnew
            operations += 1
            new_budget = sum(math.log(s) for s in D)
            if new_budget > old_budget + 1e-12:
                raise AssertionError(("budget increased", q, old_budget, new_budget))
            if any(p < q and p not in D for p in ODD if p < q) or q in D:
                raise AssertionError(("q constraint broken", q, D))
            old_budget = new_budget
        # terminal prefix test inside optional universe
        inc = sorted(p for p in D if p > q)
        if inc:
            y = inc[-1]
            expected = {p for p in optional if p <= y}
            if set(inc) != expected:
                raise AssertionError(("not prefix", q, inc, expected))
        if F_support(D) > old_F * (1 + 2e-12):
            raise AssertionError(("descent final F increased", q))
    return f"random descent: {trials} trials, {operations} operations passed"


def transition_checks() -> list[str]:
    out = []
    for q in [47, 97, 199, 307, 499, 701]:
        q2 = q*q
        vals = []
        for lam in [0.55, 0.80, 0.95, 1.00, 1.05, 1.25, 1.60]:
            Y = previous_prime(lam*q2)
            if Y <= q:
                Y = q
            # scan every prime cutoff q or p in (q,Y]
            cutoffs = [q] + [p for p in ODD if q < p <= Y]
            best_y = min(cutoffs, key=lambda y: prefix_F(q, y))
            target = min(q2, Y)
            vals.append((lam, Y/q2, best_y/target))
        compact = "; ".join(f"lam={lam:.2f},Y/q2={yr:.4f},y*/min={rr:.4f}" for lam, yr, rr in vals)
        out.append(f"q={q}: {compact}")
    return out


def margin_uniformity_checks() -> list[str]:
    out = []
    for q in [47, 97, 199, 499, 997]:
        for y_kind, y0 in [("q", q), ("qlogq", q*math.log(q)), ("q2", q*q)]:
            y = previous_prime(y0)
            if y < q:
                y = q
            delta = 1.0 / (q*(q-1.0))
            tau = 1.0 - B_gt(y)
            exact = 1.0 - b(q)*B_gt(y)
            approx = 1.0/(q*q) + 1.0/(y*math.log(y))
            out.append(
                f"q={q}, y={y_kind}:{y}, delta/tau={delta/max(tau,1e-300):.6g}, "
                f"exact/(delta+tau)={exact/(delta+tau):.12f}, exact/asym2={exact/approx:.6f}"
            )
    return out


def comparison_transition() -> list[str]:
    # Pure algebra check of new leading expression vs Route010/Route013 in regime r=q^2/L>=1.
    out = []
    for r in [1, 1.2, 2, 5, 10, 100, 1000]:
        L = 1e12
        new = 1 + math.log(L)/r
        route010 = 1
        route013 = (math.log(L) + math.log(r))/r
        out.append(f"r={r:g}: new={new:.6f}, R010={route010:.6f}, R013={route013:.6f}, new-max={new-max(route010,route013):.6f}")
        if not new > max(route010, route013):
            raise AssertionError(("not strict improvement", r))
    return out


def main() -> None:
    print(f"prime sieve limit={LIMIT}, pi={len(PRIMES)}, truncated A0={A0:.15f}, C2={C2:.15f}")
    for line in exhaustive_budget_checks():
        print(line)
    print(descent_budget_checks())
    print("TRANSITION PREFIX SCANS")
    for line in transition_checks():
        print(line)
    print("UNIFORM TWO-SOURCE MARGIN SCANS")
    for line in margin_uniformity_checks():
        print(line)
    print("REGIME-B COMPARISON (normalized by e^gamma/L)")
    for line in comparison_transition():
        print(line)
    print("all G47 finite falsification checks passed")


if __name__ == "__main__":
    main()
