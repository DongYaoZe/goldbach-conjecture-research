from fractions import Fraction
import cmath
import math


def is_prime(n: int) -> bool:
    if n < 2:
        return False
    if n % 2 == 0:
        return n == 2
    r = int(math.isqrt(n))
    for q in range(3, r + 1, 2):
        if n % q == 0:
            return False
    return True


def endpoint_ledger() -> None:
    rows = []
    for beta in (Fraction(4, 7), Fraction(7, 12)):
        eta = 2 * beta - 1
        mexp = 3 * beta - 1
        old_floor_ratio_exp = 7 * beta - 4
        rank_ratio_exp = 4 * beta - 3
        five_half_margin_exp = (3 - 5 * beta) / 2
        rows.append((beta, eta, mexp, old_floor_ratio_exp, rank_ratio_exp, five_half_margin_exp))
    assert rows[0][1] == Fraction(1, 7)
    assert rows[1][1] == Fraction(1, 6)
    assert rows[0][2] == Fraction(5, 7)
    assert rows[1][2] == Fraction(3, 4)
    assert rows[0][3] == 0
    assert rows[1][3] == Fraction(1, 12)
    assert rows[0][4] == Fraction(-5, 7)
    assert rows[1][4] == Fraction(-2, 3)
    assert rows[0][5] == Fraction(1, 14)
    assert rows[1][5] == Fraction(1, 24)
    print("ENDPOINT_LEDGER_PASS")
    for row in rows:
        print("beta=%s eta=%s mexp=%s old-floor-ratio-exp=%s rank-ratio-exp=%s five-half-margin=%s" % row)


def toy_identity(d: int, beta: float = 0.575) -> None:
    P = max(5, int(d ** beta))
    H = max(1, int(d ** (2 * beta - 1)))
    ps = [p for p in range(P, 2 * P) if is_prime(p) and math.gcd(p, d) == 1]
    hs = [h for h in range(H, 2 * H) if math.gcd(h, d) == 1]
    U = [(h * pow(p, -1, d)) % d for h in hs for p in ps]
    assert len(U) == len(set(U)), (d, P, H, len(U), len(set(U)))

    m = len(U)
    n = len(ps)
    E = float(m)
    S2 = float(m * m)
    twopi = 2.0 * math.pi

    A = []
    for x in range(d):
        A.append(sum(cmath.exp(1j * twopi * ((u * x) % d) / d) for u in U))

    sample = {pow(p, -1, d) for p in ps}
    M = sum(abs(A[x]) ** 2 for x in sample)

    C = [0.0] * d
    for u in U:
        for v in U:
            C[(u - v) % d] += 1.0

    q = (S2 - E) / (d - 1)
    barE = (d * E - S2) / (d - 1)
    centered_energy = sum((C[k] - q) ** 2 for k in range(1, d))
    punctured_variance = sum((abs(A[x]) ** 2 - barE) ** 2 for x in range(1, d)) / d
    assert abs(centered_energy - punctured_variance) <= 1e-8 * max(1.0, centered_energy)

    baseline = n * (d * E - S2) / (d - 1)
    covariance = M - baseline

    # Direct centered sampling covariance on nonzero residues.
    nu_cov = 0.0
    density = n / (d - 1)
    for x in range(1, d):
        nu = (1.0 if x in sample else 0.0) - density
        nu_cov += nu * (abs(A[x]) ** 2)
    assert abs(covariance - nu_cov) <= 1e-8 * max(1.0, abs(covariance), abs(nu_cov))

    # Relation to the G933 all-residue split M = nE + D.
    D = M - n * E
    rank_shift = n * q
    assert abs(covariance - (D + rank_shift)) <= 1e-8 * max(1.0, abs(covariance))

    # Exact Pythagorean split of G933's raw nonzero-difference energy.
    raw_nonzero_energy = sum(C[k] ** 2 for k in range(1, d))
    floor = (S2 - E) ** 2 / (d - 1)
    assert abs(raw_nonzero_energy - (floor + centered_energy)) <= 1e-8 * max(1.0, raw_nonzero_energy)

    print(
        "TOY_PASS",
        f"d={d}",
        f"P={P}",
        f"H={H}",
        f"n={n}",
        f"m={m}",
        f"M={M:.6f}",
        f"baseline={baseline:.6f}",
        f"cov={covariance:.6f}",
        f"centered_energy={centered_energy:.6f}",
    )


if __name__ == "__main__":
    endpoint_ledger()
    for modulus in (1009, 2003, 4001):
        toy_identity(modulus)
    print("G989_CENTERED_MATRIX_CHECKER_PASS")
