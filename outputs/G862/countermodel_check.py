from fractions import Fraction


def rank(mat):
    a = [[Fraction(x) for x in row] for row in mat]
    m = len(a)
    n = len(a[0]) if m else 0
    r = 0
    for c in range(n):
        piv = next((i for i in range(r, m) if a[i][c]), None)
        if piv is None:
            continue
        a[r], a[piv] = a[piv], a[r]
        z = a[r][c]
        a[r] = [x / z for x in a[r]]
        for i in range(m):
            if i != r and a[i][c]:
                z = a[i][c]
                a[i] = [a[i][j] - z * a[r][j] for j in range(n)]
        r += 1
        if r == m:
            break
    return r


def first_primes(k):
    out = []
    n = 2
    while len(out) < k:
        if all(n % d for d in range(2, int(n ** 0.5) + 1)):
            out.append(n)
        n += 1
    return out


M = 16
primes = first_primes(M)

# A: moving singleton support.
A = [[1 if i == j else 0 for i in range(M)] for j in range(M)]
bvs = []
for i in range(M):
    z = [A[j][i] for j in range(M)]
    bvs.append(max(abs(x) for x in z) + sum(abs(z[j + 1] - z[j]) for j in range(M - 1)))
assert rank(A) == M
assert max(bvs) <= 3

# B: one fixed state, alternating support.
alt = [j % 2 for j in range(M)]
B = [[alt[j] if i == 0 else 0 for i in range(M)] for j in range(M)]
bv_alt = max(alt) + sum(abs(alt[j + 1] - alt[j]) for j in range(M - 1))
assert rank(B) == 1
assert bv_alt == M

# C: divisibility support encodes an arbitrary subset.
S = {0, 2, 5, 7, 11, 15}
T = 1
for j, p in enumerate(primes):
    if j in S:
        T *= p
encoded = [1 if T % p == 0 else 0 for p in primes]
expected = [1 if j in S else 0 for j in range(M)]
assert encoded == expected

# Fixed-n rank-one Gram units span M dimensions.
G = []
for j in range(M):
    flat = []
    for i in range(M):
        for k in range(M):
            flat.append(1 if i == j and k == j else 0)
    G.append(flat)
assert rank(G) == M

print(f'M={M}')
print(f'moving-singleton rank={rank(A)}, max fixed-state BV={max(bvs)}')
print(f'alternating rank={rank(B)}, active-state BV={bv_alt}')
print(f'divisibility subset exact={encoded == expected}, T={T}')
print(f'fixed-n rank-one Gram span rank={rank(G)}')
print('G862 diagnostic checks: PASS')
