from math import isqrt

# Diagnostic only: finite verification of the exact selector algebra used in G762.
N = 200_000
eps = 0.10
a = 1.9
tau = (a - 1.0) / a - eps
cs = [4/53, 1/3, 4/33, 3/11]
alpha, one_third, beta, gamma = cs
assert 1.5 + 3 * eps < a < 2
assert N > eps ** ((1 - a) / (a * eps))
assert alpha < beta < (1 - 3 * beta) / 3 < gamma < one_third < tau

# Eratosthenes + smallest prime factor.
is_prime = bytearray(b'\x01') * (N + 1)
is_prime[0:2] = b'\x00\x00'
spf = list(range(N + 1))
for i in range(2, isqrt(N) + 1):
    if is_prime[i]:
        for j in range(i * i, N + 1, i):
            is_prime[j] = 0
            if spf[j] == j:
                spf[j] = i
primes = [p for p in range(2, N + 1) if is_prime[p]]


def factor(n):
    fs = []
    while n > 1:
        p = spf[n]
        if p == n:
            fs.append(p)
            break
        fs.append(p)
        n //= p
    return fs


def mobius_from_factors(fs):
    if len(set(fs)) != len(fs):
        return 0
    return -1 if len(fs) % 2 else 1


def weight(n, c):
    fs = factor(n)
    pmin = fs[0]
    omega = len(fs)
    rough_c = pmin >= N ** c
    rough_tau = pmin >= N ** tau
    # Use Proposition 4.1's displayed inequality (Omega>=2 in the tau subtraction).
    # The v2 proof contains a local typo writing Omega=2 in the displayed w(n),
    # while its case analysis and subsequent Goldbachw1 use Omega>=2.
    return int(rough_c) - int(omega >= 2 and rough_tau) + int(omega >= 3 and rough_tau) - int(omega >= 3 and rough_c)

A = [N - p for p in primes if p < (1 - eps) * N]
rows = []
for c in cs:
    P = S = W = M = 0
    accepted_prime = None
    accepted_semi = None
    for n in A:
        w = weight(n, c)
        assert w in (0, 1)
        if not w:
            continue
        fs = factor(n)
        mu = mobius_from_factors(fs)
        W += 1
        M += mu
        if len(fs) == 1:
            assert mu == -1
            P += 1
            accepted_prime = accepted_prime or n
        elif len(fs) == 2:
            r, q = fs
            assert r != q
            assert N ** c <= r < N ** tau
            assert q > eps * N ** (1 - tau)
            assert mu == 1
            S += 1
            accepted_semi = accepted_semi or n
        else:
            raise AssertionError((c, n, fs, w))
    assert W == P + S
    assert M == -P + S
    assert 2 * P == W - M
    assert 2 * S == W + M
    for theta in (0.0, 0.5, 1.0):
        total = 0.0
        for n in A:
            w = weight(n, c)
            if w:
                mu = mobius_from_factors(factor(n))
                total += w * ((1 + theta) / 2 + (theta - 1) * mu / 2)
        assert abs(total - (P + theta * S)) < 1e-9

    # Small-divisor feature no-go: all accepted n are N^c-rough, hence every
    # divisibility indicator by a prime < N^c is zero, on both branches.
    small_primes = [p for p in primes if p < N ** c]
    if accepted_prime is not None and accepted_semi is not None:
        sig_p = tuple(int(accepted_prime % p == 0) for p in small_primes)
        sig_s = tuple(int(accepted_semi % p == 0) for p in small_primes)
        assert sig_p == sig_s == tuple(0 for _ in small_primes)

    rows.append((c, P, S, W, M, accepted_prime, accepted_semi, len(small_primes)))

sumW = sum(r[3] for r in rows)
sumM = sum(r[4] for r in rows)
P0s = {r[1] for r in rows}
assert len(P0s) == 1, P0s
P0 = next(iter(P0s))
assert sumW - sumM == 8 * P0

print(f'N={N} eps={eps} a={a} tau={tau:.12f}')
for c, P, S, W, M, ap, ass, ns in rows:
    print(f'c={c:.12f} P={P} S={S} W={W} M={M} sampleP={ap} sampleS={ass} small_primes={ns}')
print(f'sumW={sumW} sumM={sumM} sumW-sumM={sumW-sumM} 8P={8*P0}')
print('SIGNED_SELECTOR_DIAGNOSTIC=PASS')
