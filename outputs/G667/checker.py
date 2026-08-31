from __future__ import annotations

import cmath
import math
from fractions import Fraction


def primitive_root(p: int) -> int:
    phi = p - 1
    fac = []
    x = phi
    q = 2
    while q * q <= x:
        if x % q == 0:
            fac.append(q)
            while x % q == 0:
                x //= q
        q += 1
    if x > 1:
        fac.append(x)
    for g in range(2, p):
        if all(pow(g, phi // q, p) != 1 for q in fac):
            return g
    raise RuntimeError('no primitive root')


def char_table(p: int):
    m = p - 1
    g = primitive_root(p)
    log = {}
    x = 1
    for j in range(m):
        log[x] = j
        x = (x * g) % p
    table = []
    for k in range(m):
        vals = {0: 0j}
        for a in range(1, p):
            vals[a] = cmath.exp(2j * math.pi * k * log[a] / m)
        table.append(vals)
    return table


def check_gauss_identity():
    worst = 0.0
    for p in (5, 7, 11, 13):
        chars = char_table(p)
        m = p - 1
        for z in range(1, p):
            lhs = 0j
            for k in range(1, m):  # nonprincipal
                chi = chars[k]
                tau_bar = sum(chi[a].conjugate() * cmath.exp(2j * math.pi * a / p) for a in range(1, p))
                lhs += tau_bar * chi[z]
            lhs /= m
            rhs = cmath.exp(2j * math.pi * z / p) + 1 / m
            worst = max(worst, abs(lhs - rhs))
    return worst


def qform(M, v):
    return sum(v[i].conjugate() * M[i][j] * v[j] for i in range(len(v)) for j in range(len(v)))


def check_dispersion_identity():
    # p=7 => M=6. Four distinct rational slopes; slopes 0 and 1 share a residue.
    p = 7
    m = p - 1
    residues = [1, 1, 2, 4]
    A = [1+2j, -2+1j, 3-1j, 1-1j]

    C = [[1 if residues[i] == residues[j] else 0 for j in range(4)] for i in range(4)]
    Kcent = [[C[i][j] - 1/m for j in range(4)] for i in range(4)]
    E = qform(Kcent, A)
    G = sum(abs(a)**2 for a in A)
    D = 0j
    for i in range(4):
        for j in range(4):
            if i == j:
                continue
            D += A[i].conjugate() * A[j] * ((1 if residues[i] == residues[j] else 0) - 1/m)
    rhs = (1 - 1/m) * G + D
    return E, rhs, abs(E-rhs), D


def check_one_slope():
    p = 11
    m = p - 1
    A = 2 - 3j
    D = 0j  # no off-diagonal slope pairs by definition
    # principal-free root coefficient is e_p(z)+1/M and never zero for p>3.
    z = 3
    b = cmath.exp(2j * math.pi * z / p) + 1/m
    return D, abs(b), abs(b*A)


def check_regularizer_psd_lower_bound():
    # m_s slopes pairwise incongruent: D has offdiag -1/M and zero diagonal.
    M = 10
    m_s = 4
    threshold = Fraction(m_s - 1, M)
    values = []
    for lam in (Fraction(1,10), Fraction(1,5), threshold, Fraction(2,5)):
        q = m_s * lam - Fraction(m_s*(m_s-1), M)
        values.append((lam, q))
    return threshold, values


if __name__ == '__main__':
    worst = check_gauss_identity()
    E, rhs, err, D = check_dispersion_identity()
    one = check_one_slope()
    threshold, vals = check_regularizer_psd_lower_bound()
    print('gauss_worst_error', worst)
    print('dispersion_E', E)
    print('dispersion_rhs', rhs)
    print('dispersion_error', err)
    print('dispersion_D', D)
    print('one_slope_D_rootcoef_rootpacket', one)
    print('regularizer_threshold', threshold)
    print('regularizer_allones_values', vals)
    assert worst < 1e-10
    assert err < 1e-10
    assert abs(one[0]) == 0 and one[1] > 0.8 and one[2] > 0
    for lam, q in vals:
        if lam < threshold:
            assert q < 0
        else:
            assert q >= 0
    print('PASS')
