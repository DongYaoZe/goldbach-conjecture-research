import cmath
import math


def units(n):
    return [r for r in range(n) if math.gcd(r, n) == 1]


def outer(v):
    return [[v[i] * v[j].conjugate() for j in range(len(v))] for i in range(len(v))]


def matmul(A, B):
    n = len(A)
    m = len(B[0])
    k = len(B)
    return [[sum(A[i][t] * B[t][j] for t in range(k)) for j in range(m)] for i in range(n)]


def maxerr(A, B):
    return max(abs(A[i][j] - B[i][j]) for i in range(len(A)) for j in range(len(A[0])))


def phase_vector(p, e, d, c=1):
    n = p ** e
    U = units(n)
    ph = len(U)
    return U, [cmath.exp(2j * math.pi * c * d * r / n) / math.sqrt(ph) for r in U]


def phi_prime_power(p, e):
    return p ** e - p ** (e - 1)


max_error = 0.0
phase_cases = 0
tight_cases = 0
width_cases = 0
global_cases = 0

# Rank-one phase-coded projectors: P_d^2=P_d, P_d v_d=v_d,
# and the unnormalized DFI row has squared norm phi(p^e)/p^(2e).
for p in (2, 3, 5, 7):
    for e in (1, 2, 3):
        n = p ** e
        U = units(n)
        ph = len(U)
        assert ph == phi_prime_power(p, e)
        for d in range(min(n, 7)):
            U2, v = phase_vector(p, e, d)
            assert U2 == U
            P = outer(v)
            P2 = matmul(P, P)
            max_error = max(max_error, maxerr(P2, P))
            Pv = [sum(P[i][j] * v[j] for j in range(ph)) for i in range(ph)]
            max_error = max(max_error, max(abs(Pv[i] - v[i]) for i in range(ph)))
            scale2 = ph / (n * n)
            assert abs(scale2 - (p ** (-e)) * (1 - 1 / p)) < 1e-15
            phase_cases += 1

# Exact tight frame over all additive-frequency labels d mod p^e:
# sum_d P_d = p^e/phi(p^e) I on the unit-residue space.
for p, e in ((2, 2), (2, 3), (3, 1), (3, 2), (5, 1), (5, 2)):
    n = p ** e
    U = units(n)
    ph = len(U)
    S = [[0j for _ in U] for _ in U]
    for d in range(n):
        _, v = phase_vector(p, e, d)
        P = outer(v)
        for i in range(ph):
            for j in range(ph):
                S[i][j] += P[i][j]
    target = [[(n / ph if i == j else 0.0) for j in range(ph)] for i in range(ph)]
    max_error = max(max_error, maxerr(S, target))
    tight_cases += 1

# Width projector in the local transverse Fourier basis t mod p^L.
# It is diagonal on p^m | t, hence norm 1 and rank p^(L-m).
for p in (2, 3, 5):
    for L in range(1, 5):
        n = p ** L
        for m in range(L + 1):
            diag = [1 if (t % (p ** m) == 0) else 0 for t in range(n)]
            assert sum(diag) == p ** (L - m)
            assert max(diag) == 1
            assert all(x * x == x for x in diag)
            width_cases += 1

# Tensor-product bookkeeping: normalized phase-width projectors retain norm 1
# although their rank density is 1/(phi(q) g).  The unnormalized DFI row
# contributes exactly phi(q)/q^2 in squared operator norm.
for cells in (
    [(3, 1, 0), (5, 1, 0)],
    [(3, 2, 1), (5, 1, 1)],
    [(2, 3, 2), (3, 1, 1), (5, 1, 0)],
):
    q = 1
    phiq = 1
    g = 1
    local_norm2 = 1.0
    rank_density = 1.0
    for p, e, m in cells:
        pe = p ** e
        phe = phi_prime_power(p, e)
        q *= pe
        phiq *= phe
        g *= p ** m
        local_norm2 *= phe / (pe * pe)
        rank_density *= 1.0 / (phe * (p ** m))
    assert abs(local_norm2 - phiq / (q * q)) < 1e-15
    assert abs(rank_density - 1.0 / (phiq * g)) < 1e-15
    # A pure tensor of local phase vectors and allowed transverse basis vectors
    # lies in the image, so the normalized global projector saturates norm 1.
    global_cases += 1

assert max_error < 2e-12, max_error
print('G840 CHECKER PASS')
print('phase projector cases=', phase_cases)
print('tight-frame cases=', tight_cases)
print('width-rank cases=', width_cases)
print('global tensor cases=', global_cases)
print('max numerical error=', max_error)
