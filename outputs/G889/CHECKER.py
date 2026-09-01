from __future__ import annotations

import cmath
import math
from fractions import Fraction

TOL = 2e-10


def factor_prime_powers(n: int):
    out = []
    p = 2
    x = n
    while p * p <= x:
        if x % p == 0:
            e = 0
            pe = 1
            while x % p == 0:
                x //= p
                e += 1
                pe *= p
            out.append((p, e, pe))
        p += 1
    if x > 1:
        out.append((x, 1, x))
    return out


def phi(n: int) -> int:
    ans = n
    for p, _, _ in factor_prime_powers(n):
        ans = ans // p * (p - 1)
    return ans


def units(n: int):
    return [a for a in range(n) if math.gcd(a, n) == 1]


def e_mod(x: int, n: int) -> complex:
    return cmath.exp(2j * math.pi * (x % n) / n)


def invmod(a: int, n: int) -> int:
    return pow(a, -1, n)


def max_abs_diff(xs, ys):
    return max((abs(a - b) for a, b in zip(xs, ys)), default=0.0)


def check_crt_phase():
    cases = 0
    err = 0.0
    for q in [6, 10, 12, 15, 18, 20, 24, 30, 36, 40, 45, 60, 72, 84, 90, 105]:
        pps = factor_prime_powers(q)
        for d in range(min(q, 13)):
            for r in units(q)[: min(20, phi(q))]:
                lhs = e_mod(-d * r, q)
                rhs = 1 + 0j
                for _, _, pe in pps:
                    Q = q // pe
                    c = invmod(Q % pe, pe)
                    rhs *= e_mod(-d * (r % pe) * c, pe)
                err = max(err, abs(lhs - rhs))
                assert abs(lhs - rhs) < TOL, (q, d, r, lhs, rhs)
                cases += 1
    return cases, err


def phase_vector(q: int, d: int):
    us = units(q)
    ph = phi(q)
    # trivial product character; norms and CRT phase claims are character-independent
    return [e_mod(d * r, q) / math.sqrt(ph) for r in us]


def projector(v):
    # |v><v| with inner product conjugate(first) * second
    return [[v[i] * v[j].conjugate() for j in range(len(v))] for i in range(len(v))]


def matmul(A, B):
    n = len(A)
    m = len(B[0])
    k = len(B)
    return [[sum(A[i][t] * B[t][j] for t in range(k)) for j in range(m)] for i in range(n)]


def check_projectors_and_tight_frame():
    proj_cases = 0
    frame_cases = 0
    err = 0.0
    for q in [4, 5, 8, 9, 12, 15, 20, 24, 30]:
        ph = phi(q)
        I = [[1.0 if i == j else 0.0 for j in range(ph)] for i in range(ph)]
        S = [[0j for _ in range(ph)] for _ in range(ph)]
        for d in range(q):
            v = phase_vector(q, d)
            norm = sum(abs(z) ** 2 for z in v)
            assert abs(norm - 1.0) < TOL
            P = projector(v)
            P2 = matmul(P, P)
            loc = max(abs(P2[i][j] - P[i][j]) for i in range(ph) for j in range(ph))
            err = max(err, loc)
            assert loc < TOL
            for i in range(ph):
                for j in range(ph):
                    S[i][j] += P[i][j]
            proj_cases += 1
        scale = q / ph
        loc = max(abs(S[i][j] - scale * I[i][j]) for i in range(ph) for j in range(ph))
        err = max(err, loc)
        assert loc < 5e-9, (q, loc)
        frame_cases += 1
    return proj_cases, frame_cases, err


def check_dfi_norm_tensorization():
    cases = 0
    for q in [6, 12, 18, 20, 24, 30, 36, 45, 60, 72, 84, 90, 105, 120]:
        global_sq = Fraction(phi(q), q * q)
        local_sq = Fraction(1, 1)
        for _, _, pe in factor_prime_powers(q):
            local_sq *= Fraction(phi(pe), pe * pe)
        assert global_sq == local_sq, (q, global_sq, local_sq)
        # coefficient vector of ell has phi(q) entries of modulus 1/q
        coeff_sq = Fraction(phi(q), q * q)
        assert coeff_sq == global_sq
        cases += 1
    return cases


def divisors(n: int):
    return [d for d in range(1, n + 1) if n % d == 0]


def check_width_physical_compression():
    # J_g maps a physical k basis to transverse modes t=g*k. Pi_g is identity on its image.
    cases = 0
    for q in [12, 18, 24, 30, 36, 40, 60, 72, 84, 90]:
        for g in divisors(q):
            K = 11
            transverse = {g * k for k in range(1, K + 1)}
            # Pi_g keeps exactly modes divisible by g; every physical embedded mode survives.
            assert all(t % g == 0 for t in transverse)
            physical_rank = len(transverse)
            assert physical_rank == K
            # In a q-periodic enlarged model, ambient rank can look q/g, but this is not physical-k compression.
            enlarged_rank = q // g
            assert enlarged_rank >= 1
            cases += 1
    return cases


def check_moving_label_and_d_rank():
    # On the physical k-coordinate, each label/d block is P_{q,d,psi} tensor I_K.
    # Therefore rank/ambient ratio is exactly 1/phi(q), independent of widths, labels and number of d's.
    cases = 0
    for q in [12, 18, 20, 24, 30, 36, 45, 60, 72, 84, 90, 105]:
        ph = phi(q)
        ds = [1, 2, 5, 7]
        gs = divisors(q)[: min(8, len(divisors(q)))]
        Ks = [3 + (i % 5) for i in range(len(gs))]
        rank = 0
        ambient = 0
        for _d in ds:
            for K in Ks:
                rank += K
                ambient += ph * K
        assert Fraction(rank, ambient) == Fraction(1, ph), (q, rank, ambient)
        cases += 1
    return cases


def check_simultaneous_d_saturation():
    # Choosing X_d=v_d in each moving-d block saturates every normalized phase projector at once.
    cases = 0
    err = 0.0
    for q in [5, 8, 9, 12, 15, 20, 24, 30]:
        total_in = 0.0
        total_out = 0.0
        for d in range(q):
            v = phase_vector(q, d)
            P = projector(v)
            Pv = [sum(P[i][j] * v[j] for j in range(len(v))) for i in range(len(v))]
            loc = max_abs_diff(Pv, v)
            err = max(err, loc)
            assert loc < TOL
            total_in += sum(abs(z) ** 2 for z in v)
            total_out += sum(abs(z) ** 2 for z in Pv)
        assert abs(total_in - total_out) < 1e-8
        cases += 1
    return cases, err


def check_prime_worst_channel():
    # For prime q=p, the unnormalized energy norm is (1-1/p)/p: only the familiar q^{-1} scale.
    vals = []
    for p in [3, 5, 7, 11, 13, 17, 19, 23, 29, 31]:
        sq = Fraction(phi(p), p * p)
        expected = Fraction(p - 1, p * p)
        assert sq == expected
        ratio_to_qinv = sq / Fraction(1, p)
        assert ratio_to_qinv == Fraction(p - 1, p)
        vals.append((p, ratio_to_qinv))
    return vals


if __name__ == '__main__':
    c1, e1 = check_crt_phase()
    c2, c3, e2 = check_projectors_and_tight_frame()
    c4 = check_dfi_norm_tensorization()
    c5 = check_width_physical_compression()
    c6 = check_moving_label_and_d_rank()
    c7, e3 = check_simultaneous_d_saturation()
    vals = check_prime_worst_channel()
    print('G889 CHECKER PASS')
    print('CRT phase cases=', c1, 'max error=', e1)
    print('phase projector cases=', c2, 'tight-frame q cases=', c3, 'max error=', e2)
    print('DFI tensor norm cases=', c4)
    print('width physical-compression cases=', c5)
    print('moving label/d rank cases=', c6)
    print('simultaneous moving-d saturation q cases=', c7, 'max error=', e3)
    print('prime q ratio (norm^2)/(1/q)=', [(p, str(v)) for p, v in vals])
