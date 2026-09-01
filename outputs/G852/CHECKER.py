#!/usr/bin/env python3
"""Finite diagnostics for G852's exact two-log layer-cake lemma.

Diagnostic only: the proof in RESULT.md is analytic/algebraic.
"""

import cmath
import math
import random

RNG = random.Random(85220260901)
X = 10_000
L = math.log(2 * X)


def rectangle_integral(records):
    """Exactly integrate the finite step function

       F(s,t)=sum c * 1_{s<log(u)/L} * 1_{t<log(v)/L}

    over [0,1]^2 by its exact breakpoints.
    """
    sb = {0.0, 1.0}
    tb = {0.0, 1.0}
    for u, v, _c in records:
        sb.add(math.log(u) / L)
        tb.add(math.log(v) / L)
    sb = sorted(sb)
    tb = sorted(tb)
    total = 0j
    for i in range(len(sb) - 1):
        s0, s1 = sb[i], sb[i + 1]
        sm = (s0 + s1) / 2
        for j in range(len(tb) - 1):
            t0, t1 = tb[j], tb[j + 1]
            tm = (t0 + t1) / 2
            value = sum(c for u, v, c in records
                        if sm < math.log(u) / L and tm < math.log(v) / L)
            total += value * (s1 - s0) * (t1 - t0)
    return total


max_err = 0.0
for _ in range(100):
    rec = []
    for _j in range(RNG.randint(2, 18)):
        u = RNG.randint(1, 2 * X)
        v = RNG.randint(1, 2 * X)
        c = complex(RNG.uniform(-2, 2), RNG.uniform(-2, 2))
        rec.append((u, v, c))
    direct = sum(c * math.log(u) * math.log(v) for u, v, c in rec)
    layered = L * L * rectangle_integral(rec)
    err = abs(direct - layered)
    max_err = max(max_err, err)
    assert err < 5e-9 * max(1.0, abs(direct))

# Simulate the source seminorm sum_q |F_q| and verify Minkowski exactly
# on the same breakpoint partition.
for _ in range(80):
    q_records = []
    q_direct = []
    for _q in range(RNG.randint(2, 7)):
        rec = []
        for _j in range(RNG.randint(2, 14)):
            u = RNG.randint(1, 2 * X)
            v = RNG.randint(1, 2 * X)
            c = complex(RNG.uniform(-1, 1), RNG.uniform(-1, 1))
            rec.append((u, v, c))
        q_records.append(rec)
        q_direct.append(sum(c * math.log(u) * math.log(v) for u, v, c in rec))

    lhs = sum(abs(z) for z in q_direct)

    sb = {0.0, 1.0}
    tb = {0.0, 1.0}
    for rec in q_records:
        for u, v, _c in rec:
            sb.add(math.log(u) / L)
            tb.add(math.log(v) / L)
    sb, tb = sorted(sb), sorted(tb)
    integral_norm = 0.0
    for i in range(len(sb) - 1):
        sm = (sb[i] + sb[i + 1]) / 2
        ds = sb[i + 1] - sb[i]
        for j in range(len(tb) - 1):
            tm = (tb[j] + tb[j + 1]) / 2
            dt = tb[j + 1] - tb[j]
            norm = 0.0
            for rec in q_records:
                val = sum(c for u, v, c in rec
                          if sm < math.log(u) / L and tm < math.log(v) / L)
                norm += abs(val)
            integral_norm += ds * dt * norm
    rhs = L * L * integral_norm
    assert lhs <= rhs + 1e-9 * max(1.0, rhs)

# Normalized logarithms are always 1-bounded on the HB ambient support.
for n in range(1, 2 * X + 1):
    w = math.log(n) / L
    assert -1e-15 <= w <= 1 + 1e-15

# Tail intersection with an interval is again an interval (or empty).
for _ in range(1000):
    a = RNG.randint(1, 2 * X - 1)
    b = RNG.randint(a + 1, 2 * X)
    y = RNG.uniform(1, 2 * X)
    ints = [n for n in range(a, b + 1) if n > y]
    if ints:
        assert ints == list(range(min(ints), max(ints) + 1))

print("G852 CHECKER PASS")
print("two-log exact layer-cake random cases=100")
print("source-seminorm Minkowski random cases=80")
print("max reconstruction error=", max_err)
print("normalized-log 1-bounded check through", 2 * X)
print("tail-subinterval closure cases=1000")
