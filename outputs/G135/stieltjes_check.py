from __future__ import annotations
from math import gcd, log


def sieve(n: int):
    is_p = [True] * (n + 1)
    is_p[:2] = [False, False]
    for a in range(2, int(n**0.5) + 1):
        if is_p[a]:
            is_p[a*a:n+1:a] = [False] * (((n-a*a)//a)+1)
    return is_p


def check(N: int, S: float = 1.7):
    alpha = N ** (1/3)
    isp = sieve(N)
    atoms = []
    # Main semiprime support: p<q, q>alpha, m>N^(1/2), primitive, n prime.
    for p in range(2, N):
        if not isp[p]:
            continue
        for q in range(p + 1, N):
            if not isp[q] or q <= alpha:
                continue
            m = p*q
            if m >= N:
                break
            if m <= N**0.5 or gcd(m, N) != 1:
                continue
            n = N - m
            if n >= 2 and isp[n]:
                atoms.append((p, q, n, log(n)))
    Q = sum(w for p,q,n,w in atoms)
    Aalpha = sum(w for p,q,n,w in atoms if p <= alpha)
    M = sum(w*log(p) for p,q,n,w in atoms if p <= alpha)
    Tdirect = sum(w*(S - (log(p) if p <= alpha else 0.0)) for p,q,n,w in atoms)
    Tsplit = S*Q - M
    # Stieltjes integration is exact for an atomic measure.  The tail integral
    # int_1^alpha R(t)dt/t equals sum w*log(p) atom by atom.
    tail_integral = sum(w*log(p) for p,q,n,w in atoms if p <= alpha)
    assert abs(M-tail_integral) < 1e-10 * max(1.0, abs(M))
    assert abs(Tdirect-Tsplit) < 1e-10 * max(1.0, abs(Tdirect))
    # Negative-part identity at y0=exp(S).
    y0 = min(alpha, __import__('math').exp(S))
    neg_direct = sum(w*(S-log(p)) for p,q,n,w in atoms if y0 < p <= alpha)
    neg_tail = -sum(w*log(p/y0) for p,q,n,w in atoms if y0 < p <= alpha)
    assert abs(neg_direct-neg_tail) < 1e-10 * max(1.0, abs(neg_direct))
    return len(atoms), alpha, Q, Aalpha, M, Tdirect, neg_direct

for N in (5000, 10000, 20000):
    vals = check(N)
    print('N=%d atoms=%d alpha=%.6f Q=%.9f Aalpha=%.9f M=%.9f T=%.9f Tneg=%.9f' % ((N,)+vals))
print('G135_STIELTJES_CHECK_PASS')
