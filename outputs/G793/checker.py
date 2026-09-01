import cmath
import math
import random


def zeros(n):
    return [[0j for _ in range(n)] for _ in range(n)]


def matmul(A, B):
    n, p, m = len(A), len(B), len(B[0])
    C = [[0j for _ in range(m)] for _ in range(n)]
    for i in range(n):
        for k in range(p):
            aik = A[i][k]
            if aik == 0:
                continue
            for j in range(m):
                C[i][j] += aik * B[k][j]
    return C


def adjoint(A):
    return [[A[j][i].conjugate() for j in range(len(A))] for i in range(len(A[0]))]


def add(A, B):
    return [[A[i][j] + B[i][j] for j in range(len(A[0]))] for i in range(len(A))]


def max_abs_diff(A, B):
    return max(abs(A[i][j] - B[i][j]) for i in range(len(A)) for j in range(len(A[0])))


def gram_from_features(features):
    # features[j][k] = j-th Gram coordinate of column k
    r = len(features)
    n = len(features[0])
    B = [[0j for _ in range(n)] for _ in range(n)]
    for k in range(n):
        for l in range(n):
            B[k][l] = sum(features[j][k].conjugate() * features[j][l] for j in range(r))
    return B


def random_complex():
    return complex(random.uniform(-1, 1), random.uniform(-1, 1))


def block_schur(B, X, m):
    n = len(B)
    Y = zeros(n * m)
    for k in range(n):
        for l in range(n):
            z = B[k][l]
            for a in range(m):
                for b in range(m):
                    Y[k*m+a][l*m+b] = z * X[k*m+a][l*m+b]
    return Y


def kraus_sum(features, X, m):
    r = len(features)
    n = len(features[0])
    Y = zeros(n * m)
    for j in range(r):
        D = zeros(n * m)
        for k in range(n):
            z = features[j][k]
            for a in range(m):
                D[k*m+a][k*m+a] = z
        term = matmul(adjoint(D), matmul(X, D))
        Y = add(Y, term)
    return Y


def test_kraus_identity():
    random.seed(793)
    worst = 0.0
    cases = 0
    for n in (2, 3, 4):
        for m in (1, 2, 3):
            for r in (1, 2, 4):
                for _ in range(20):
                    features = [[random_complex() for _ in range(n)] for _ in range(r)]
                    B = gram_from_features(features)
                    X = [[random_complex() for _ in range(n*m)] for _ in range(n*m)]
                    lhs = block_schur(B, X, m)
                    rhs = kraus_sum(features, X, m)
                    err = max_abs_diff(lhs, rhs)
                    worst = max(worst, err)
                    assert err < 1e-10, err
                    cases += 1
    return cases, worst


def test_sharpness():
    random.seed(1793)
    cases = 0
    for n in (2, 3, 5):
        for m in (1, 2, 4):
            for r in (1, 3):
                features = [[random_complex() for _ in range(n)] for _ in range(r)]
                B = gram_from_features(features)
                diag = [B[k][k].real for k in range(n)]
                k0 = max(range(n), key=lambda k: diag[k])
                c = diag[k0]
                X = zeros(n*m)
                for a in range(m):
                    X[k0*m+a][k0*m+a] = 1.0
                Y = block_schur(B, X, m)
                # X is a coordinate projection, so ||X||=1 and Y=cX exactly.
                err = 0.0
                for i in range(n*m):
                    for j in range(n*m):
                        err = max(err, abs(Y[i][j] - c * X[i][j]))
                assert err < 1e-10, err
                cases += 1
    return cases


def units_mod(q):
    return [r for r in range(q) if math.gcd(r, q) == 1]


def test_phase_erasure():
    # Prime-modulus diagnostic: before covering the unit-residue Fourier sum
    # is a Ramanujan sum depending on d; after replacing phases by 1 it is q-1.
    checked = 0
    for q in (3, 5, 7, 11):
        U = units_mod(q)
        covered = len(U)
        values = []
        for d in range(q):
            s = sum(cmath.exp(-2j * math.pi * r * d / q) for r in U)
            values.append(s)
            # prime q: c_q(0)=q-1, and c_q(d)=-1 for d not 0 mod q
            target = q - 1 if d == 0 else -1
            assert abs(s - target) < 1e-10, (q, d, s, target)
            assert covered == q - 1
            checked += 1
        assert abs(values[0] - values[1]) > 1.0
    return checked


def test_full_channel_unitary():
    # Omega_d = diag(e_q(-rd)) on every unit channel: full rank and norm 1.
    checked = 0
    for q in (5, 7, 11):
        U = units_mod(q)
        for d in range(q):
            phases = [cmath.exp(-2j * math.pi * r * d / q) for r in U]
            assert all(abs(abs(z) - 1.0) < 1e-12 for z in phases)
            # The phase-blind PSD cover has diagonal entries all 1.
            cover = [1.0 for _ in U]
            assert max(abs(z) for z in phases) == 1.0
            assert max(cover) == 1.0
            assert len(phases) == len(U)  # all channels occupied
            checked += 1
    return checked


if __name__ == "__main__":
    kc, worst = test_kraus_identity()
    sc = test_sharpness()
    pc = test_phase_erasure()
    uc = test_full_channel_unitary()
    print("G793 CHECKER PASS")
    print("Kraus block identities checked=", kc)
    print("max Kraus numerical error=", worst)
    print("sharp block-coordinate saturations checked=", sc)
    print("phase-erasure Ramanujan cases checked=", pc)
    print("full-channel unitary fibers checked=", uc)
