from __future__ import annotations

import math
import random
from collections import defaultdict


def egcd(a: int, b: int):
    if b == 0:
        return (abs(a), 1 if a >= 0 else -1, 0)
    g, x1, y1 = egcd(b, a % b)
    return g, y1, x1 - (a // b) * y1


def det(a1, b1, a2, b2):
    return a2 * b1 - a1 * b2


def test_determinant_fibers():
    rng = random.Random(94601)
    cases = 0
    for _ in range(300):
        a1 = rng.randint(1, 15)
        a2 = rng.randint(1, 15)
        g = math.gcd(a1, a2)
        m = rng.randint(-8, 8)
        D = g * m
        gg, x, y = egcd(a1, a2)
        assert gg == g
        b10 = y * (D // g)
        b20 = -x * (D // g)
        assert det(a1, b10, a2, b20) == D

        # Every parameterized point stays on the determinant slice.
        for t in range(-20, 21):
            b1 = b10 + (a1 // g) * t
            b2 = b20 + (a2 // g) * t
            assert det(a1, b1, a2, b2) == D

        # Every bounded brute-force solution is on this one lattice fiber.
        for b1 in range(-30, 31):
            for b2 in range(-30, 31):
                if det(a1, b1, a2, b2) != D:
                    continue
                num = b1 - b10
                step = a1 // g
                assert num % step == 0
                t = num // step
                assert b2 == b20 + (a2 // g) * t
                cases += 1

    # Non-divisible determinant has no solutions.
    for a1 in range(1, 10):
        for a2 in range(1, 10):
            g = math.gcd(a1, a2)
            if g == 1:
                continue
            D = 1
            for b1 in range(-20, 21):
                for b2 in range(-20, 21):
                    assert det(a1, b1, a2, b2) != D
    print(f"PASS determinant-slice one-dimensional fiber parameterization cases={cases}")


def test_c4_light_cone_slices():
    rng = random.Random(94602)
    total_pairs = 0
    for _ in range(200):
        p = rng.choice([1, 2, 3, 5, 7])
        q = rng.choice([1, 2, 3, 5, 7])
        sigma = rng.randint(-20, 20)
        J = rng.randint(4, 20)
        groups = defaultdict(list)
        for t in range(J):
            for u in range(J):
                s = sigma + p * q * (u - t)
                groups[s].append((t, u))
                total_pairs += 1
        assert sum(map(len, groups.values())) == J * J
        for s, pairs in groups.items():
            assert (s - sigma) % (p * q) == 0
            h = (s - sigma) // (p * q)
            for t, u in pairs:
                assert u - t == h
            # Exact diagonal length in a J x J box.
            assert len(pairs) == J - abs(h)
    print(f"PASS C4 fixed-determinant slices are exact u=t+h fibers pairs={total_pairs}")


def test_physical_mass_restriction():
    rng = random.Random(94603)
    for _ in range(500):
        nslices = rng.randint(1, 12)
        groups = []
        for _h in range(nslices):
            n = rng.randint(1, 15)
            vals = []
            for _ in range(n):
                w = 0.05 + 2.0 * rng.random()
                theta = 2.0 * math.pi * rng.random()
                amp = rng.random()  # <= 1
                eps = amp * complex(math.cos(theta), math.sin(theta))
                vals.append((w, eps))
            groups.append(vals)

        M = 0.0
        Q = 0.0
        S = 0j
        for vals in groups:
            Mh = sum(w for w, _ in vals)
            Ch = sum(w * eps for w, eps in vals)
            M += Mh
            S += Ch
            Q += abs(Ch) ** 2 / Mh
        assert abs(S) ** 2 <= M * Q + 1e-9
        assert Q <= M + 1e-9

    # Coherent phases saturate both inequalities exactly.
    masses = [[0.5, 1.0, 1.5], [2.0], [0.25, 0.75]]
    M = sum(sum(row) for row in masses)
    C = [sum(row) for row in masses]
    Q = sum(c * c / c for c in C)
    S = sum(C)
    assert abs(Q - M) < 1e-12
    assert abs(S * S - M * Q) < 1e-12
    print("PASS physical-mass restriction inequality; coherent data saturate the trivial bound")


def test_macroscopic_determinant_no_geometric_gain():
    # Constant phases saturate Q=M even after deleting a fixed-width central h band.
    for J in [20, 31, 50]:
        eta = J // 4
        masses = []
        for h in range(-(J - 1), J):
            if abs(h) < eta:
                continue
            n = J - abs(h)
            if n > 0:
                masses.append(n)
        M = sum(masses)
        Q = sum((n * n) / n for n in masses)
        assert Q == M
    print("PASS macroscopic-determinant deletion alone gives no restriction-energy saving")


def test_eight_sign_second_moment_expansion():
    rng = random.Random(94604)
    for J in range(4, 14):
        A = [rng.choice([-1, 1]) for _ in range(J)]
        C = [rng.choice([-1, 1]) for _ in range(J)]
        B = [rng.choice([-1, 1]) for _ in range(J)]
        D = [rng.choice([-1, 1]) for _ in range(J)]
        F = [A[t] * C[t] for t in range(J)]
        G = [B[t] * D[t] for t in range(J)]
        lhs = 0
        rhs = 0
        for h in range(-(J - 1), J):
            ts = [t for t in range(J) if 0 <= t + h < J]
            Ch = sum(F[t] * G[t + h] for t in ts)
            lhs += Ch * Ch
            for t in ts:
                for tp in ts:
                    rhs += (
                        A[t] * C[t] * B[t + h] * D[t + h]
                        * A[tp] * C[tp] * B[tp + h] * D[tp + h]
                    )
        assert lhs == rhs
    print("PASS literal slice second moment expands to the expected eight-sign correlation")


if __name__ == "__main__":
    test_determinant_fibers()
    test_c4_light_cone_slices()
    test_physical_mass_restriction()
    test_macroscopic_determinant_no_geometric_gain()
    test_eight_sign_second_moment_expansion()
    print("ALL_G946_DIAGNOSTIC_CHECKS_PASSED")
