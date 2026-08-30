"""Finite falsification checks for G46.

These checks are evidence only, not proof. Infinite Euler products are truncated at
LIMIT, so near a marginal sign change the reported crossing can shift by a few primes.
"""
from __future__ import annotations

import bisect
import math
import random

LIMIT = 1_000_000


def primes_upto(n: int) -> list[int]:
    s = bytearray(b"\x01") * (n + 1)
    s[:2] = b"\x00\x00"
    for i in range(2, int(n**0.5) + 1):
        if s[i]:
            s[i * i : n + 1 : i] = b"\x00" * (((n - i * i) // i) + 1)
    return [i for i in range(3, n + 1, 2) if s[i]]


P = primes_upto(LIMIT)
IDX = {p: i for i, p in enumerate(P)}
LOGB = [math.log(1 - 1 / (p * (p - 1))) for p in P]
LOGA = [math.log((p - 1) / (p - 2)) for p in P]
LOGC = [math.log(1 - 1 / (p - 1) ** 2) for p in P]
LOGA0 = sum(LOGB)
LOGC2 = sum(LOGC)
SUF = [0.0] * (len(P) + 1)
for i in range(len(P) - 1, -1, -1):
    SUF[i] = SUF[i + 1] + LOGB[i]


def F_support(D: set[int]) -> float:
    sb = sum(LOGB[IDX[p]] for p in D)
    sa = sum(LOGA[IDX[p]] for p in D)
    A = math.exp(LOGA0 - sb)
    return 2 * math.exp(LOGC2 + sa) * (1 - A)


def one_hole_prefix(q: int, D: set[int]) -> bool:
    above = sorted(p for p in D if p > q)
    if not above:
        return True
    target = [p for p in P[IDX[q] + 1 :] if p <= above[-1]]
    return above == target


def descend(q: int, D: set[int]):
    D = set(D)
    path = []
    for _ in range(500):
        inversion = None
        for r in sorted(x for x in D if x > q):
            for p in P[IDX[q] + 1 : IDX[r]]:
                if p not in D:
                    inversion = (p, r)
                    break
            if inversion:
                break
        if inversion is None:
            return D, path
        p, r = inversion
        before = F_support(D)
        D0 = D - {r}
        deleted = F_support(D0)
        if deleted <= before + 1e-14:
            D = D0
            after = deleted
            action = "delete"
        else:
            D = D0 | {p}
            after = F_support(D)
            action = "exchange"
        assert after <= before + 1e-11
        assert q not in D
        assert all(t in D for t in P if t < q)
        path.append((action, p, r, before, after))
    raise AssertionError("descent guard exhausted")


def exhaustive_supports() -> None:
    small = [p for p in P if p <= 43]
    for q in [3, 5, 7, 11, 13]:
        req = [p for p in small if p < q]
        opts = [p for p in small if p > q]
        best = (float("inf"), None)
        for mask in range(1 << len(opts)):
            D = set(req + [opts[j] for j in range(len(opts)) if (mask >> j) & 1])
            f = F_support(D)
            if f < best[0]:
                best = (f, D)
        assert one_hole_prefix(q, best[1])
        print("exhaustive", q, sorted(best[1]))


def random_descent() -> None:
    random.seed(20260828)
    pool = [p for p in P if p <= 53]
    deletions = exchanges = max_steps = 0
    for _ in range(500):
        q = random.choice([3, 5, 7, 11, 13, 17, 19])
        D = {p for p in pool if p < q}
        D |= {p for p in pool if p > q and random.random() < 0.45}
        final, path = descend(q, D)
        assert one_hole_prefix(q, final)
        max_steps = max(max_steps, len(path))
        deletions += sum(x[0] == "delete" for x in path)
        exchanges += sum(x[0] == "exchange" for x in path)
    print("random descent", {"max_steps": max_steps, "deletions": deletions, "exchanges": exchanges})


def marginal_checks() -> None:
    eps = 0.10
    for q in [47, 97, 199, 307, 499]:
        iq = IDX[q]
        bq = math.exp(LOGB[iq])
        bad_low = []
        bad_high = []
        hi = min(LIMIT, int(1.3 * q * q))
        for j in range(iq + 1, bisect.bisect_right(P, hi)):
            p = P[j]
            Bp = math.exp(SUF[j])
            Tp = (p * p - p - 1) / (p * p - 2)
            beneficial = bq * Bp > Tp
            if p <= (1 - eps) * q * q and not beneficial:
                bad_low.append(p)
            if p >= (1 + eps) * q * q and beneficial:
                bad_high.append(p)
        print("eps=.1", q, "bad_low_first", bad_low[:3], "bad_high_first", bad_high[:3])

    multi = []
    one = 0
    zero = []
    for q in [p for p in P if p <= 199]:
        iq = IDX[q]
        bq = math.exp(LOGB[iq])
        hi = min(LIMIT, int(1.3 * q * q))
        previous = None
        changes = 0
        for j in range(iq + 1, bisect.bisect_right(P, hi)):
            p = P[j]
            Tp = (p * p - p - 1) / (p * p - 2)
            sign = bq * math.exp(SUF[j]) > Tp
            if previous is not None and sign != previous:
                changes += 1
            previous = sign
        if changes > 1:
            multi.append((q, changes))
        elif changes == 1:
            one += 1
        else:
            zero.append(q)
    print("marginal sign changes q<=199", {"one": one, "multi": multi, "zero": zero})


if __name__ == "__main__":
    print("truncated products", {"A0": math.exp(LOGA0), "C2": math.exp(LOGC2), "limit": LIMIT})
    exhaustive_supports()
    random_descent()
    marginal_checks()
    print("all G46 finite falsification checks passed")
