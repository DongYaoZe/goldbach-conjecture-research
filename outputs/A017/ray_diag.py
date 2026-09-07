#!/usr/bin/env python3
"""A017 finite ray arithmetic diagnostic. Standard library only."""
from __future__ import annotations

import argparse
import json
import math
from collections import defaultdict


def mobius_sieve(n: int) -> list[int]:
    mu = [1] * (n + 1)
    prime = [True] * (n + 1)
    mu[0] = 0
    for p in range(2, n + 1):
        if prime[p]:
            for k in range(p, n + 1, p):
                prime[k] = False if k != p else prime[k]
                mu[k] *= -1
            p2 = p * p
            if p2 <= n:
                for k in range(p2, n + 1, p2):
                    mu[k] = 0
    return mu


def bucket(L: int) -> str:
    if L <= 1:
        return "1"
    if L == 2:
        return "2"
    lo = 3
    hi = 4
    while L > hi:
        lo = hi + 1
        hi *= 2
    return f"{lo}-{hi}"


def analyze(U: int, H: int, mu: list[int], q: int | None = None) -> dict:
    # Positive h only. Negative h gives an identical disjoint copy and hence
    # multiplies every energy by 2; all ratios below are unchanged.
    signed = defaultdict(float)
    absmass = defaultdict(float)
    length = defaultdict(int)
    diag = 0.0
    n_pairs = 0
    n_u = 0
    n_u_nonzero = 0

    for u in range(U + 1, 2 * U + 1):
        if q is not None and math.gcd(u, q) != 1:
            continue
        n_u += 1
        m = mu[u]
        if m == 0:
            continue
        n_u_nonzero += 1
        w = m * math.log(u / U)
        w2 = w * w
        for h in range(1, H + 1):
            d = math.gcd(h, u)
            key = (h // d, u // d)
            signed[key] += w
            absmass[key] += abs(w)
            length[key] += 1
            diag += w2
            n_pairs += 1

    Es = sum(x * x for x in signed.values())
    Ep = sum(x * x for x in absmass.values())
    cap = (math.log(2.0) ** 2) * sum(L * L for L in length.values())

    blocks = defaultdict(lambda: {"rays": 0, "pairs": 0, "Es": 0.0, "Ep": 0.0, "diag": 0.0, "cap": 0.0, "maxL": 0})
    # For block-level diagonal energy, assign each pair's w(u)^2 to its ray bucket.
    # Reiterate pairs to avoid storing every individual pair.
    ray_diag = defaultdict(float)
    for u in range(U + 1, 2 * U + 1):
        if q is not None and math.gcd(u, q) != 1:
            continue
        m = mu[u]
        if m == 0:
            continue
        w2 = math.log(u / U) ** 2
        for h in range(1, H + 1):
            d = math.gcd(h, u)
            key = (h // d, u // d)
            ray_diag[key] += w2

    for key, L in length.items():
        b = bucket(L)
        z = blocks[b]
        z["rays"] += 1
        z["pairs"] += L
        z["Es"] += signed[key] ** 2
        z["Ep"] += absmass[key] ** 2
        z["diag"] += ray_diag[key]
        z["cap"] += (math.log(2.0) ** 2) * L * L
        z["maxL"] = max(z["maxL"], L)

    def safe(a: float, b: float) -> float:
        return a / b if b else float("nan")

    return {
        "U": U,
        "H": H,
        "q_filter": q,
        "u_count": n_u,
        "u_squarefree_count": n_u_nonzero,
        "pair_count_nonzero_mu": n_pairs,
        "ray_count": len(length),
        "max_ray_length": max(length.values(), default=0),
        "signed_energy": Es,
        "positive_envelope": Ep,
        "diagonal_energy": diag,
        "log2_collision_cap": cap,
        "signed_over_positive": safe(Es, Ep),
        "signed_over_diag": safe(Es, diag),
        "positive_over_diag": safe(Ep, diag),
        "positive_over_cap": safe(Ep, cap),
        "blocks": dict(sorted(blocks.items(), key=lambda kv: int(kv[0].split('-')[0]))),
    }


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--q", type=int, default=210)
    ap.add_argument("--json", default="ray_results.json")
    args = ap.parse_args()

    scales = [(100, 20), (300, 60), (1000, 200), (3000, 600), (6000, 1200)]
    maxn = 2 * max(U for U, _ in scales)
    mu = mobius_sieve(maxn)

    out = {"scales": [], "q": args.q, "note": "positive h only; negative h doubles all energies"}
    for U, H in scales:
        plain = analyze(U, H, mu, None)
        filt = analyze(U, H, mu, args.q)
        out["scales"].append({"plain": plain, "coprime_q": filt})
        print(
            f"U={U:5d} H={H:4d} | plain Es/Ep={plain['signed_over_positive']:.6f} "
            f"Es/diag={plain['signed_over_diag']:.6f} Ep/diag={plain['positive_over_diag']:.3f} "
            f"maxL={plain['max_ray_length']:3d} | q={args.q} Es/Ep={filt['signed_over_positive']:.6f}"
        )

    with open(args.json, "w", encoding="utf-8") as f:
        json.dump(out, f, ensure_ascii=False, indent=2)


if __name__ == "__main__":
    main()
