import cmath
import math


def e(q, a):
    return cmath.exp(2j * math.pi * (a % q) / q)


def inv(a, q):
    return pow(a, -1, q)


def lcm(a, b):
    return a // math.gcd(a, b) * b


def mat_max_err(A, B):
    return max(abs(A[i][j] - B[i][j]) for i in range(len(A)) for j in range(len(A[0])))


def mat_add(A, B):
    return [[A[i][j] + B[i][j] for j in range(len(A[0]))] for i in range(len(A))]


def mat_scale(c, A):
    return [[c * z for z in row] for row in A]


def quad(c, A):
    return sum(c[i].conjugate() * A[i][j] * c[j] for i in range(len(c)) for j in range(len(c)))


def ones(m, n):
    return [[1.0 + 0j for _ in range(n)] for _ in range(m)]


def diag_frame(D, U):
    m = len(U)
    return [[(D if i == j else 0) - 1 for j in range(m)] for i in range(m)]


def lifted_frame(D1, U1, D2, U2):
    M = lcm(D1, D2)
    a1 = M // D1
    a2 = M // D2
    B = []
    full = []
    for u in U1:
        rowB = []
        rowF = []
        for v in U2:
            t = (a1 * u - a2 * v) % M
            rowF.append(sum(e(M, t * x) for x in range(M)))
            rowB.append(sum(e(M, t * x) for x in range(1, M)))
        B.append(rowB)
        full.append(rowF)
    return M, B, full


def sample_gram(D1, U1, D2, U2, primes, b1=None, b2=None):
    M = lcm(D1, D2)
    a1 = M // D1
    a2 = M // D2
    if b1 is None:
        b1 = [1.0 + 0j] * len(primes)
    if b2 is None:
        b2 = [1.0 + 0j] * len(primes)
    G = [[0j for _ in U2] for _ in U1]
    for r, p in enumerate(primes):
        x = inv(p, M)
        w = b1[r] * b2[r].conjugate()
        for i, u in enumerate(U1):
            for j, v in enumerate(U2):
                t = (a1 * u - a2 * v) % M
                G[i][j] += w * e(M, t * x)
    n12 = sum(b1[r] * b2[r].conjugate() for r in range(len(primes)))
    return M, G, n12


def centered_nonzero_block(D1, U1, D2, U2, primes, b1=None, b2=None):
    M, G, n12 = sample_gram(D1, U1, D2, U2, primes, b1, b2)
    _, B, _ = lifted_frame(D1, U1, D2, U2)
    alpha = n12 / (M - 1)
    K = mat_add(G, mat_scale(-alpha, B))
    return M, G, B, K, alpha


def test_cross():
    D1, D2 = 77, 91
    U1 = [1, 2, 3, 4]
    U2 = [1, 3, 5, 9]
    M = lcm(D1, D2)
    primes = [17, 19, 23, 29]
    assert all(math.gcd(p, M) == 1 for p in primes)
    M, G, B, K, alpha = centered_nonzero_block(D1, U1, D2, U2, primes)
    J = ones(len(U1), len(U2))
    err_frame = mat_max_err(B, mat_scale(-1, J))
    err_decomp = mat_max_err(G, mat_add(mat_scale(alpha, B), K))
    _, _, full = lifted_frame(D1, U1, D2, U2)
    err_full = max(abs(z) for row in full for z in row)
    # G991 all-residue centering equals raw G on distinct levels because full frame is zero.
    print(f"CROSS M={M} full={err_full:.3e} nonzero_frame={err_frame:.3e} decomp={err_decomp:.3e}")
    assert err_full < 1e-9 and err_frame < 1e-9 and err_decomp < 1e-9


def test_diagonal():
    D = 77
    U = [1, 2, 3, 4]
    primes = [17, 19, 23, 29]
    M, G, B, K, alpha = centered_nonzero_block(D, U, D, U, primes)
    B0 = diag_frame(D, U)
    err_frame = mat_max_err(B, B0)
    n = len(primes)
    # G933 all-residue centered matrix: D933 = G - n I.
    m = len(U)
    I = [[1.0 if i == j else 0.0 for j in range(m)] for i in range(m)]
    D933 = mat_add(G, mat_scale(-n, I))
    shift = mat_scale(n / (D - 1), mat_add(ones(m, m), mat_scale(-1, I)))
    err_shift = mat_max_err(K, mat_add(D933, shift))
    c = [1 + 0j, 2 - 1j, -1 + 2j, 0.5 - 0.25j]
    E = sum(abs(z) ** 2 for z in c)
    S = sum(c)
    q = (abs(S) ** 2 - E) / (D - 1)
    scalar_err = abs(quad(c, K) - (quad(c, D933) + n * q))
    print(f"DIAG D={D} frame={err_frame:.3e} matrix_shift={err_shift:.3e} scalar_shift={scalar_err:.3e}")
    assert err_frame < 1e-9 and err_shift < 1e-9 and scalar_err < 1e-9


def test_pythagoras():
    D = 77
    U = [1, 2, 3, 4]
    c = [1 + 0j, 2 - 1j, -1 + 2j, 0.5 - 0.25j]
    C = {}
    for u, cu in zip(U, c):
        for v, cv in zip(U, c):
            k = (u - v) % D
            C[k] = C.get(k, 0j) + cu * cv.conjugate()
    E = sum(abs(z) ** 2 for z in c)
    S = sum(c)
    q = (abs(S) ** 2 - E) / (D - 1)
    raw = sum(abs(C.get(k, 0j)) ** 2 for k in range(1, D))
    balanced = sum(abs(C.get(k, 0j) - q) ** 2 for k in range(1, D))
    floor = (abs(S) ** 2 - E) ** 2 / (D - 1)
    err = abs(raw - (floor + balanced))
    print(f"PYTHAGORAS err={err:.3e} raw={raw:.6f} floor={floor:.6f} balanced={balanced:.6f}")
    assert err < 1e-9


if __name__ == '__main__':
    test_cross()
    test_diagonal()
    test_pythagoras()
    print('G1052_COMMON_SPACE_CHECK_PASS')
