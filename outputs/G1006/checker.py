from __future__ import annotations

import cmath
import math
import random


def zero_get(a, i):
    return a[i] if 0 <= i < len(a) else 0


def test_shared_displacement_identity():
    rng = random.Random(100601)
    cases = 0
    for J in range(4, 17):
        # Endpoint signs model the two-Mobius endpoint products F,G.
        F = [rng.choice([-1, 1]) for _ in range(J)]
        G = [rng.choice([-1, 1]) for _ in range(J)]

        # K_h(t) is an arbitrary complex physical coefficient on u=t+h.
        K = {}
        Mh = {}
        for h in range(-(J - 1), J):
            row = {}
            mass = 0.0
            for t in range(J):
                u = t + h
                if not (0 <= u < J):
                    continue
                amp = 0.1 + 1.9 * rng.random()
                phase = cmath.exp(2j * math.pi * rng.random())
                row[t] = amp * phase
                mass += amp
            K[h] = row
            Mh[h] = mass

        # Direct physical energy.
        q_direct = 0j
        for h, row in K.items():
            C = sum(F[t] * G[t + h] * z for t, z in row.items())
            q_direct += abs(C) ** 2 / Mh[h]

        # Expand by common displacement r=t'-t and set u=t+h.
        q_shift = 0j
        for r in range(-(J - 1), J):
            for t in range(J):
                tp = t + r
                if not (0 <= tp < J):
                    continue
                for u in range(J):
                    up = u + r
                    if not (0 <= up < J):
                        continue
                    h = u - t
                    z1 = K.get(h, {}).get(t, 0j)
                    z2 = K.get(h, {}).get(tp, 0j)
                    if z1 == 0 or z2 == 0:
                        continue
                    weight = z1 * z2.conjugate() / Mh[h]
                    q_shift += F[t] * F[tp] * G[u] * G[up] * weight
        assert abs(q_direct - q_shift) < 1e-8
        assert abs(q_shift.imag) < 1e-8
        cases += 1
    print(f"PASS shared-displacement exact energy identity cases={cases}")


def test_weighted_diagonal_participation():
    rng = random.Random(100602)
    for _ in range(1000):
        rows = []
        for _h in range(rng.randint(1, 15)):
            weights = [0.01 + 4 * rng.random() for _ in range(rng.randint(1, 25))]
            rows.append(weights)

        direct = 0.0
        effective = 0.0
        M = 0.0
        for w in rows:
            Mh = sum(w)
            sq = sum(x * x for x in w)
            neff = Mh * Mh / sq
            direct += sq / Mh
            effective += Mh / neff
            M += Mh
        assert abs(direct - effective) < 1e-10
        assert 0 < direct <= M + 1e-12

    # One concentrated point per slice saturates the diagonal mass D=M.
    rows = [[3.0], [1.25], [7.0]]
    D = sum(sum(x * x for x in w) / sum(w) for w in rows)
    M = sum(sum(w) for w in rows)
    assert abs(D - M) < 1e-12

    # Flat length-J slices have D/M=1/J.
    for J in [5, 20, 101]:
        rows = [[1.0] * J for _ in range(17)]
        D = sum(sum(x * x for x in w) / sum(w) for w in rows)
        M = sum(sum(w) for w in rows)
        assert abs(D / M - 1 / J) < 1e-12
    print("PASS weighted diagonal participation-ratio identity and concentration extremes")


def dft(a):
    J = len(a)
    return [
        sum(a[t] * cmath.exp(-2j * math.pi * k * t / J) for t in range(J))
        for k in range(J)
    ]


def test_cyclic_fourier_energy_identity():
    rng = random.Random(100603)
    for J in range(3, 25):
        F = [rng.choice([-1, 1]) for _ in range(J)]
        G = [rng.choice([-1, 1]) for _ in range(J)]
        C = [sum(F[t] * G[(t + h) % J] for t in range(J)) for h in range(J)]
        Q = sum(abs(x) ** 2 for x in C) / J
        FH = dft(F)
        GH = dft(G)
        rhs = sum(abs(FH[(-k) % J]) ** 2 * abs(GH[k]) ** 2 for k in range(J)) / (J * J)
        assert abs(Q - rhs) < 1e-8

        # One-sided spectral cap implication, written in exact finite form.
        cap_bound = (max(abs(x) for x in FH) ** 2) * sum(abs(x) ** 2 for x in GH) / (J * J)
        assert Q <= cap_bound + 1e-8
    print("PASS cyclic flat-slice Fourier/U2 energy identity and one-sided spectral-cap bound")


def test_exact_two_mobius_endpoint_form():
    # Pure algebra: on a target line alpha*p*A + beta*q*C = c2,
    # A,C move by +beta*q and -alpha*p under t -> t+1.
    rng = random.Random(100604)
    cases = 0
    for _ in range(5000):
        alpha = rng.randint(1, 12)
        beta = rng.randint(1, 12)
        p = rng.randint(1, 9)
        q = rng.randint(1, 9)
        A0 = rng.randint(1, 100)
        C0 = rng.randint(50, 180)
        c2 = alpha * p * A0 + beta * q * C0
        t = rng.randint(-8, 8)
        A = A0 + beta * q * t
        C = C0 - alpha * p * t
        if A <= 0 or C <= 0:
            continue
        assert alpha * p * A + beta * q * C == c2
        cases += 1
    assert cases > 1000
    print(f"PASS endpoint affine target-line invariant cases={cases}")


if __name__ == "__main__":
    test_shared_displacement_identity()
    test_weighted_diagonal_participation()
    test_cyclic_fourier_energy_identity()
    test_exact_two_mobius_endpoint_form()
    print("ALL_G1006_DIAGNOSTIC_CHECKS_PASSED")
