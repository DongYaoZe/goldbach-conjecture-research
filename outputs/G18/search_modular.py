from math import gcd, prod

LIMIT = 5000

def primes_upto(n):
    s = bytearray(b"\x01") * (n + 1)
    if n >= 0: s[0] = 0
    if n >= 1: s[1] = 0
    for p in range(2, int(n**0.5) + 1):
        if s[p]:
            s[p*p:n+1:p] = b"\x00" * (((n - p*p)//p) + 1)
    return [i for i in range(2, n + 1) if s[i]]

P = primes_upto(LIMIT)

def escape_residues(Q, b):
    M = prod(Q)
    return [a for a in range(M)
            if gcd(a, M) == 1 and all((a-b) % q != 0 for q in Q)]

def formula(Q, b):
    c = 1
    for q in Q:
        if q == 2:
            if b % 2 != 0:
                return 0
        elif b % q == 0:
            c *= q - 1
        else:
            c *= q - 2
    return c

def cand_primes(N):
    return [p for p in P if p <= N - 2]

def smallest_escape(N, Q):
    for p in cand_primes(N):
        if all((N-p) % q != 0 for q in Q):
            return p
    return None

def weak_cover(N, Q):
    return all(any((N-p) % q == 0 for q in Q) for p in cand_primes(N))

def strict_cover(N, Q):
    return all(any((N-p) % q == 0 and q < N-p for q in Q)
               for p in cand_primes(N))

Q = [2, 3, 5, 7]
M = prod(Q)
vals = []
ok = True
for b in range(0, M, 2):
    e = escape_residues(Q, b)
    vals.append((b, len(e), e[:5]))
    ok &= len(e) == formula(Q, b)
print("Q", Q, "M", M, "formula_verified_all_even_b=", ok)
mn = min(x[1] for x in vals)
mx = max(x[1] for x in vals)
print("escape_count_min", mn, "at", [b for b,c,_ in vals if c == mn][:20])
print("escape_count_max", mx, "at", [b for b,c,_ in vals if c == mx][:20])
for b in [0, 2, 10, 100, 208]:
    e = escape_residues(Q, b)
    print("b", b, "count", len(e), "first", e[:12])

for Q in ([2,3], [2,3,5], [2,3,5,7], [2,3,5,7,11], [2,3,5,7,11,13]):
    no = []
    maxesc = 0
    worst = None
    for N in range(4, LIMIT + 1, 2):
        p = smallest_escape(N, Q)
        if p is None:
            no.append(N)
        elif p > maxesc:
            maxesc = p
            worst = N
    print("fixedQ", Q, "no_escape_N_count", len(no),
          "last_no_escape", no[-1] if no else None,
          "largest_smallest_escape", maxesc, "at_N", worst,
          "sample_no", no[:20])

Q = [2,3,5,7]
weak_not_strict = []
strict = []
for N in range(4, 501, 2):
    w = weak_cover(N, Q)
    s = strict_cover(N, Q)
    if w and not s: weak_not_strict.append(N)
    if s: strict.append(N)
print("Q", Q, "weak_but_not_strict_up_to_500", weak_not_strict,
      "count", len(weak_not_strict))
print("strict_cover_up_to_500", strict)

N = 10
print("N=10 candidates and witnesses for weak Q=2,3,5,7")
for p in cand_primes(N):
    hits = [q for q in Q if (N-p) % q == 0]
    strict_hits = [q for q in hits if q < N-p]
    print(p, "N-p", N-p, "hits", hits, "strict_hits", strict_hits)
