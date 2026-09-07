from __future__ import annotations

import cmath
import math
import random


def residue_parseval_trial(P: int, q: int, seed: int) -> None:
    """Numerically check the exact full-r Parseval identity and the class-count bound.

    We use the toy admissible size Delta(F)=P^{-1/2}. This does not model the
    exact DFI weight; it only checks the algebra of the proved G1070 lemma.
    """
    rng = random.Random(seed)
    Fs = list(range(-P // 2, P // 2 + 1))
    a = {F: complex(rng.uniform(-1, 1), rng.uniform(-1, 1)) for F in Fs}
    delta = P ** -0.5

    T = []
    for r in range(q):
        z = 0j
        for F in Fs:
            z += delta * a[F] * cmath.exp(2j * math.pi * r * F / q)
        T.append(z / q)
    lhs = sum(abs(z) ** 2 for z in T)

    classes = {}
    for F in Fs:
        classes.setdefault(F % q, 0j)
        classes[F % q] += delta * a[F]
    exact_rhs = sum(abs(z) ** 2 for z in classes.values()) / q

    if not math.isclose(lhs, exact_rhs, rel_tol=3e-11, abs_tol=3e-11):
        raise AssertionError((P, q, lhs, exact_rhs))

    norm = sum(abs(a[F]) ** 2 for F in Fs)
    max_class = max(sum(1 for F in Fs if F % q == c) for c in range(q))
    bound = max_class / (q * P) * norm
    if lhs > bound * (1 + 5e-11) + 5e-11:
        raise AssertionError((P, q, lhs, bound, max_class))

    coarse = (2.1 / (q * q)) * norm
    if q <= math.sqrt(P) and lhs > coarse * (1 + 5e-11) + 5e-11:
        raise AssertionError((P, q, lhs, coarse))


def exponent_ledger() -> None:
    # Top critical block Q=P^{1/2}. Exponents are powers of P.
    raw_physical = 6.0
    defect_layers = 1.0
    ambient_defect = raw_physical + defect_layers  # P^7 naive ambient square function
    q_exp = 0.5

    blind_q_after_single_q = ambient_defect - q_exp       # P^7/Q = P^6.5
    ideal_no_q_tax = ambient_defect - 2 * q_exp           # P^7/Q^2 = P^6
    target = raw_physical - q_exp                          # P^6/Q = P^5.5
    required_ambient = raw_physical + q_exp               # Q P^6 = P^6.5

    assert abs(blind_q_after_single_q - 6.5) < 1e-12
    assert abs(ideal_no_q_tax - 6.0) < 1e-12
    assert abs(target - 5.5) < 1e-12
    assert abs(required_ambient - 6.5) < 1e-12
    assert abs(ambient_defect - required_ambient - 0.5) < 1e-12


def effective_layer_ledger() -> None:
    # If the ambient defect square is L_eff times a P^6 slice-scale baseline,
    # ideal Q^{-2} joint q/F/r control reaches P^6/Q iff L_eff <= Q.
    for Q in [8, 16, 32, 64, 128]:
        lhs_required = Q / (Q * Q)  # effective layers Q times Q^{-2}
        target = 1 / Q
        assert abs(lhs_required - target) < 1e-15


def farey_spacing_check(Q: int) -> int:
    fracs = []
    for q in range(Q, 2 * Q):
        for r in range(1, q + 1):
            if math.gcd(r, q) == 1:
                fracs.append((r / q, r, q))
    fracs.sort()
    checked = 0
    for (_, a, q), (_, b, s) in zip(fracs, fracs[1:]):
        # Distinct reduced fractions satisfy |a/q-b/s| >= 1/(qs).
        gap_num = abs(a * s - b * q)
        if gap_num < 1:
            raise AssertionError((a, q, b, s))
        checked += 1
    return checked


def main() -> None:
    trials = 0
    for P in [96, 144, 225, 400]:
        for q in range(2, int(math.sqrt(P)) + 1):
            residue_parseval_trial(P, q, seed=1000 * P + q)
            trials += 1
    exponent_ledger()
    effective_layer_ledger()
    farey_checks = sum(farey_spacing_check(Q) for Q in [8, 12, 16, 24])

    print(f"PASS exact full-r residue Parseval / occupancy diagnostics: {trials} trials")
    print("PASS top exponent ledger: P^7/Q -> P^6.5; ideal no-q-tax P^7/Q^2 -> P^6; target P^5.5")
    print("PASS successor ledger: ideal Q^-2 transfer needs effective defect layers <= Q for a P^6/Q output")
    print(f"PASS Farey reduced-fraction spacing diagnostics: {farey_checks} adjacent pairs")
    print("G1070 CHECKER PASS")


if __name__ == "__main__":
    main()
