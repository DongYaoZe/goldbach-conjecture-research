"""Exact algebra audits for Route445; no floating-point logarithms."""
import sys
sys.stdout.reconfigure(encoding="utf-8")
from collections import defaultdict
from fractions import Fraction as F
from pathlib import Path
import json, math

LIMIT = 360
mu = [0] * (LIMIT + 1)
logs = [{} for _ in range(LIMIT + 1)]
divs = [[] for _ in range(LIMIT + 1)]
lam = [{} for _ in range(LIMIT + 1)]
mu[1] = 1
for n in range(1, LIMIT + 1):
    for k in range(n, LIMIT + 1, n):
        divs[k].append(n)
    t, fs = n, {}
    for p in range(2, math.isqrt(n) + 1):
        while t % p == 0:
            fs[p] = fs.get(p, 0) + 1
            t //= p
    if t > 1:
        fs[t] = fs.get(t, 0) + 1
    logs[n] = {(p,): k for p, k in fs.items()}
    if n > 1:
        mu[n] = 0 if any(k > 1 for k in fs.values()) else (-1) ** len(fs)
        if len(fs) == 1:
            lam[n] = {(next(iter(fs)),): 1}

def add(*args):
    out = defaultdict(int)
    for scale, poly in args:
        for key, value in poly.items():
            out[key] += scale * value
    return {k: v for k, v in out.items() if v}

def mul(a, b):
    out = defaultdict(int)
    for ka, va in a.items():
        for kb, vb in b.items():
            out[tuple(sorted(ka + kb))] += va * vb
    return {k: v for k, v in out.items() if v}

def clipped_log(z, d):
    return add((1, logs[z]), (-1, logs[d])) if d < z else {}

stats = dict(formal_log_vaughan=0, support_zero=0, boundary_formula=0,
             large_prime_coefficient=0, interval_quadratic_expansions=0,
             exponent_checks=0)
for z0, z1 in [(3, 9), (6, 12), (10, 30), (16, 32), (25, 81)]:
    D = add((1, logs[z1]), (-1, logs[z0]))
    aa = [{}] + [add((mu[d], clipped_log(z1, d)),
                      (-mu[d], clipped_log(z0, d)))
                  for d in range(1, LIMIT + 1)]
    conv = [{}] + [add(*[(1, aa[d]) for d in divs[n]])
                    for n in range(1, LIMIT + 1)]
    cc = [{}] + [add((1 if n == 1 else 0, D), (-1, conv[n]))
                  for n in range(1, LIMIT + 1)]
    for n in range(1, LIMIT + 1):
        if n <= z0:
            assert cc[n] == {}
            stats["support_zero"] += 1
        if z0 < n <= min(2*z0, z1):
            assert cc[n] == add((mu[n], logs[n]), (-mu[n], logs[z0]))
            stats["boundary_formula"] += 1
        if len(logs[n]) == 1 and next(iter(logs[n].values())) == 1 and n >= z1:
            assert cc[n] == add((-1, D))
            stats["large_prime_coefficient"] += 1
    first = [{}] + [
        add(*[(1, mul(aa[d], logs[n//d])) for d in divs[n]])
        for n in range(1, LIMIT + 1)]
    for R in [1, 2, 7, 19, 50, 360]:
        for n in range(1, LIMIT + 1):
            rhs = add((1, first[n]),
                      *[(-1, mul(lam[k], conv[n//k])) for k in divs[n] if k <= R],
                      (1 if n <= R else 0, mul(D, lam[n])),
                      *[(1, mul(lam[k], cc[n//k])) for k in divs[n] if k > R])
            assert rhs == mul(D, lam[n]), (z0, z1, R, n, rhs)
            stats["formal_log_vaughan"] += 1
    for left, right in [(2, 20), (11, 55), (31, 123), (95, 260)]:
        direct = add(*[(1, mul(cc[n], cc[n])) for n in range(left, right+1)])
        gram_terms = []
        for d in range(1, z1):
            for e in range(1, z1):
                step = math.lcm(d, e)
                count = right//step - (left-1)//step
                if count:
                    gram_terms.append((count, mul(aa[d], aa[e])))
        assert direct == add(*gram_terms), (z0, z1, left, right)
        stats["interval_quadratic_expansions"] += 1

for eta in [F(1, 60), F(1, 72), F(1, 120), F(1, 600)]:
    z0, z1, r = F(1,12)+eta, F(1,12)+2*eta, F(1,6)-3*eta
    assert r >= z1 > z0 and z1+r == F(1,4)-eta
    assert r/4 >= eta
    for beta in [F(9,16), F(4,7), F(7,12)]:
        assert z0-(beta-F(1,2)) >= eta
        assert beta-z0-F(1,2) <= -eta
        assert beta/2-2*z1 >= F(23,480)
        assert beta+F(3,8) <= 1-eta
        assert F(1,2)+3*beta/4 <= 1-eta
        assert r+5*z0-beta >= 2*eta
        stats["exponent_checks"] += 6
    stats["exponent_checks"] += 3

out = {
    "status": "PASS",
    "scope": "finite exact algebra and exponent audits; no numerical claim about infinite covariance",
    "arithmetic": "integer polynomial coefficients in formal log(prime), plus Fraction exponent arithmetic",
    "counts": stats,
}
Path(__file__).with_suffix(".json").write_text(
    json.dumps(out, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
print(json.dumps(out, indent=2, ensure_ascii=False))
