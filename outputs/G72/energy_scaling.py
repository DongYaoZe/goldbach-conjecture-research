from math import gcd, log


def energy_interval(P, H):
    """Exact E([P,P+H)) via reduced-ratio parameterization."""
    off = 0
    for r in range(1, H):
        hcap = min(r - 1, (H * r) // P + 2)
        for h in range(1, hcap + 1):
            if gcd(r, h) != 1:
                continue
            s = r + h
            lo = (P + r - 1) // r
            hi = (P + H - 1) // s
            L = hi - lo + 1
            if L >= 2:
                off += 2 * L * (L - 1)
    base = 2 * H * H - H
    return base + off, off


print("P\tH\tdelta\tdelta_logP\tH2_over_P\tE\toffdiag\toffdiag_over_H2\toffdiag_over_scale")
for P in [10_000, 30_000, 100_000]:
    seen = set()
    for delta in [1 / log(P), 2 / log(P), 0.05, 0.10]:
        H = max(2, round(delta * P))
        if H in seen or H > P:
            continue
        seen.add(H)
        E, off = energy_interval(P, H)
        z = H * H / P
        scale = (H ** 3 / P) * log(z) if z > 1 else float("nan")
        print(P, H, H/P, (H/P)*log(P), z, E, off, off/(H*H), off/scale, sep="\t")
