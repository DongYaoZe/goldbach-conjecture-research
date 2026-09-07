import math


def legendre(a, p):
    a %= p
    if a == 0:
        return 0
    x = pow(a, (p - 1) // 2, p)
    return -1 if x == p - 1 else 1


# 1. Exact fixed-r quarter-power Burgess defect.
endpoint_checks = 0
for r in range(2, 101):
    defect = 1.0 / (4.0 * r * r)
    assert defect > 0.0
    # At H=q^(1/4), q exponent relative to the trivial H bound is exactly this.
    raw = -(1.0 / 4.0) / r + (r + 1.0) / (4.0 * r * r)
    assert abs(raw - defect) < 1e-15
    endpoint_checks += 1


# 2. A fixed polylog collar cannot yield a fixed log saving, even in the
# optimistic continuous-r envelope with no r-dependent constants.
polylog_checks = 0
for B in (1.0, 3.0, 10.0, 50.0):
    for A in (1.0, 5.0, 20.0):
        # Q=log q chosen increasingly large. Need discriminant <0 for
        # Q/4*x^2 - B log(Q)*x + A log(Q) <= 0.
        Q = 1.0e8
        discr = (B * math.log(Q)) ** 2 - A * Q * math.log(Q)
        assert discr < 0.0
        polylog_checks += 1


# 3. Source-legal KSY prime-modulus moving-r envelope.
# If W=u-(1/4)log Q>0 and r=ceil(Q/W), W<=Q, then
# Q/(4r^2)-W/r <= -W^2/(4Q).
ksy_checks = 0
for Q in (1.0e4, 1.0e6, 1.0e8):
    for Wfrac in (0.01, 0.03, 0.08, 0.2):
        W = Wfrac * Q
        r = math.ceil(Q / W)
        assert r >= 2
        f = Q / (4.0 * r * r) - W / r
        rhs = -(W * W) / (4.0 * Q)
        assert f <= rhs + 1e-12
        ksy_checks += 1


# 4. Exceptional exponent is flat on the quarter-power cell:
# delta_* <= L^(-73/100), log K <= C L^(1/2) implies
# delta_* log K <= C L^(-23/100) -> 0.
flatness_checks = 0
for L in (1e8, 1e12, 1e20, 1e40):
    delta = L ** (-73.0 / 100.0)
    logK = 3.0 * L ** 0.5
    lhs = delta * logK
    rhs = 3.0 * L ** (-23.0 / 100.0)
    assert abs(lhs - rhs) <= 1e-12 * max(1.0, rhs)
    flatness_checks += 1
assert 3.0 * (1e40 ** (-23.0 / 100.0)) < 1e-8


# 5. Exact CRT/cofactor split identity for a real squarefree character.
# For q_o=d*p with d squarefree and p prime, fixing k=a mod d turns the
# p-component into a shifted consecutive Legendre character.
crt_checks = 0
prime_sets = [([3], 5), ([3, 7], 11), ([5, 13], 17), ([3, 5, 7], 19)]
for d_primes, p in prime_sets:
    d = math.prod(d_primes)
    inv_d = pow(d, -1, p)
    chi_p_d = legendre(d, p)
    for a in range(1, d + 1):
        chi_d_a = 1
        for ell in d_primes:
            chi_d_a *= legendre(a, ell)
        for j in range(0, 30):
            k = a + d * j
            lhs_p = legendre(k, p)
            rhs_p = chi_p_d * legendre(j + a * inv_d, p)
            assert lhs_p == rhs_p
            # Full odd real character factorization on this residue class.
            full = chi_d_a * lhs_p
            split = chi_d_a * rhs_p
            assert full == split
            crt_checks += 1


print('G1000 DIAGNOSTIC CHECK PASS')
print('fixed_r_endpoint_defect_checks', endpoint_checks)
print('polylog_collar_no_go_checks', polylog_checks)
print('ksy_moving_r_envelope_checks', ksy_checks)
print('exceptional_exponent_flatness_checks', flatness_checks)
print('crt_prime_cofactor_split_checks', crt_checks)
print('finite checks are diagnostic only')
