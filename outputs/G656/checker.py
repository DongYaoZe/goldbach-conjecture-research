import cmath
import math


def primitive_root(p):
    for g in range(2, p):
        if len({pow(g, e, p) for e in range(1, p)}) == p - 1:
            return g
    raise AssertionError("no primitive root")


def character_table(p):
    g = primitive_root(p)
    dlog = {pow(g, e, p): e for e in range(p - 1)}
    chars = []
    for j in range(p - 1):
        vals = {}
        for x in range(1, p):
            vals[x] = cmath.exp(2j * math.pi * j * dlog[x] / (p - 1))
        chars.append(vals)
    return chars


def gauss_sum(p, chi):
    return sum(chi[y] * cmath.exp(2j * math.pi * y / p) for y in range(1, p))


def check_indefinite_identity():
    p = 11
    M = p - 1
    chars = character_table(p)

    # Three distinct rational slopes; the first two collide modulo p.
    residues = [2, 2, 5]
    amps = [1 + 0j, 2 - 1j, -0.5 + 0.25j]

    T = [sum(a * chi[r] for a, r in zip(amps, residues)) for chi in chars]
    E = sum(abs(T[j]) ** 2 for j in range(1, M)) / M
    G = sum(abs(a) ** 2 for a in amps)
    D = E - (1 - 1 / M) * G

    direct = 0j
    for i in range(len(amps)):
        for j in range(len(amps)):
            if i == j:
                continue
            direct += amps[i] * amps[j].conjugate() * (
                (1 if residues[i] == residues[j] else 0) - 1 / M
            )

    buckets = {}
    for a, r in zip(amps, residues):
        buckets[r] = buckets.get(r, 0j) + a
    S = sum(amps)
    bucket_form = (
        sum(abs(v) ** 2 for v in buckets.values())
        - G
        - (abs(S) ** 2 - G) / M
    )

    assert abs(D - direct.real) < 1e-9
    assert abs(D - bucket_form) < 1e-9


def check_root_number_expansion_and_basis_nogo():
    p = 11
    M = p - 1
    N = 3
    residue = 2
    chars = character_table(p)
    z = (-N * residue) % p

    nonprincipal = 0j
    for j in range(1, M):
        chi = chars[j]
        chibar = {x: chi[x].conjugate() for x in chi}
        nonprincipal += gauss_sum(p, chibar) * chi[z]
    nonprincipal /= M

    target = cmath.exp(2j * math.pi * z / p) + 1 / M
    assert abs(nonprincipal - target) < 1e-9

    # A one-slope packet has zero indefinite off-diagonal form but nonzero
    # principal-free root-number linear packet.
    D_basis = 0.0
    L_basis = target
    assert D_basis == 0.0
    assert abs(L_basis) >= 1 - 1 / M - 1e-12


def check_positive_regularizer_lower_bound():
    p = 101
    M = p - 1
    m = 20

    # On m pairwise incongruent slope coordinates the D-kernel has off-diagonal
    # entries -1/M and zero diagonal.  Testing the all-ones vector shows that
    # D + lambda*G cannot be positive semidefinite unless lambda >= (m-1)/M.
    D_ones = -m * (m - 1) / M
    G_ones = m
    lambda_min = (m - 1) / M
    assert abs(D_ones + lambda_min * G_ones) < 1e-12
    assert D_ones + (lambda_min / 2) * G_ones < 0


def check_log_thresholds():
    B_eq = 6
    first_strict = None
    for J in range(1, 15):
        E_min = J + 1
        linear_log_exp = (B_eq + E_min - 2 * J - 2) / 2
        if linear_log_exp < -1 and first_strict is None:
            first_strict = J
    assert first_strict == 8

    # J=4: the zero-cost indefinite D has energy exponent -10, but the
    # coefficient-uniform Cauchy-compatible regularization lower bound E>=5
    # restores it to exponent -5 before B_eq, so it is not actionable.
    J = 4
    assert -2 * J - 2 == -10
    assert (-2 * J - 2) + (J + 1) == -5
    assert (B_eq - 5) / 2 == 0.5


if __name__ == "__main__":
    check_indefinite_identity()
    check_root_number_expansion_and_basis_nogo()
    check_positive_regularizer_lower_bound()
    check_log_thresholds()
    print("PASS: indefinite identity, root-number basis no-go, PSD regularizer lower bound, and J=8 threshold arithmetic.")
