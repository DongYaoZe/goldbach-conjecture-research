import math

def primes_upto(n):
    s = [True] * (n + 1)
    if n >= 0: s[0] = False
    if n >= 1: s[1] = False
    for p in range(2, int(n**0.5) + 1):
        if s[p]:
            for k in range(p*p, n + 1, p):
                s[k] = False
    return [i for i, v in enumerate(s) if v]

for z in [10, 30, 100, 300, 1000]:
    P = primes_upto(z)
    log10M = sum(math.log10(p) for p in P)
    density = 1.0
    for q in P:
        if q > 2:
            density *= (q - 2) / (q - 1)
    print(f"z={z:4d} pi(z)={len(P):4d} log10(M)={log10M:9.3f} "
          f"min_local_escape_fraction={density:.8f} N=z^2={z*z}")
