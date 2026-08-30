from fractions import Fraction as F

lo = F(9, 16)
hi = F(7, 12)


def bp_general_exponents(m, n):
    # Exponents of the five H(M,N,c) terms in Blomer-Pascadi 2026.
    return [
        m/F(8) + (max(F(1),m+n) + max(F(1),2*n))/F(16) - F(1,4) + min(F(1)-m,F(1,2))/F(16),
        max(2*n-F(2), n/F(2)+m+max(F(1),2*n)-F(5,2))/F(16),
        max(m,n)/F(3)-F(1,5),
        max(m/F(2)+n/F(6),m/F(6)+n/F(2))-F(7,18),
        max(m,n)/F(15)-F(1,15),
    ]

cells = 0
for i in range(1, 4000):
    beta = lo + (hi-lo)*F(i,4000)
    theta = 2*beta/3              # T = q^theta
    h = 1-theta                   # H = q^h
    r = 2*theta                   # R=T^2=q^r

    assert F(3,8) < theta < F(7,18)
    assert theta < F(1,2) < h < r < 1

    # Full Kloosterman-transform L2 operator baseline after one-factor completion.
    E_N = F(3,4) + beta/2
    assert E_N > 1
    need_q = beta-F(1,2)
    need_T = F(3,2)-F(3,4)/beta
    assert 2*(E_N-1) == need_q
    assert (E_N-1)/(beta/3) == need_T
    assert F(1,16) < need_q < F(1,12)
    assert F(1,6) < need_T < F(3,14)

    # MQW Theorem 1.1 cannot use the full inverse-image array M=q, N=H:
    # MN <= q^(5/4) already fails.
    assert 1+h > F(5,4)

    # Blomer-Pascadi general theorem can take M=q, N=H, but its final
    # (M^(1/15)+N^(1/15))/q^(1/15) term contains 1 exactly.
    assert bp_general_exponents(F(1),h)[4] == 0

    # Pascadi 7.5 on M=q, N=H. At the optimal allowed delta=1/24,
    # the factor is controlled by term 2, but the theorem is normalized
    # against the Weil baseline q*sqrt(H), not the sharper Fourier baseline q.
    delta = F(1,24)
    A = (-13 + 12*theta + 53*delta)/64
    B = (2*theta - 1 - delta)/6
    C = (6*theta - 4 - delta)/12
    D = theta/2 - F(13,24)
    assert B > A and B > C and B > D
    sigma75 = -B
    relative75 = h/2 - sigma75
    assert relative75 > 0

    # Pascadi 7.6 with the bounded h-variable in the alpha slot, M=H,N=q.
    # Its term 2 at delta=1/24 gives relative exponent 23/96 after restoring
    # the Fourier baseline normalization, hence no saving.
    B6 = (1-delta)/4 - h/2
    assert h/2 + B6 == F(23,96) > 0

    # Square-root block localization cannot rescue the headline savings:
    # restoring h-blocks and reciprocal-image blocks costs q^(h/2).
    assert h/2 - F(1,32) > 0   # Blomer-Pascadi q^(-1/32)
    assert h/2 - F(1,12) > 0   # Pascadi favorable q^(-1/12)
    cells += 1

# Exact endpoint checkpoints (limits for the open beta strip).
for beta, needq, needt in [
    (lo, F(1,16), F(1,6)),
    (hi, F(1,12), F(3,14)),
]:
    theta = 2*beta/3
    assert beta-F(1,2) == needq
    assert F(3,2)-F(3,4)/beta == needt

beta = hi
theta = F(7,18)
h = F(11,18)
assert 1/theta == F(18,7)     # q = T^(18/7)
assert F(3,4)+beta/2 == F(25,24)
assert F(3,64)/beta == F(9,112)  # q^(-1/32) in T units
assert F(9,112) > F(1,14)        # tempting vs original Route200 target
assert F(9,112) < F(3,14)        # insufficient after this completion

# Favorable comparable-semiprime Pascadi 7.1, even if the T x H inverse
# supports were magically direct intervals, saves only q^(-5/108) at top.
pascadi_special_TH = F(5,108)
assert pascadi_special_TH < F(1,12)

print('beta-grid cells:', cells)
print('hostile geometry: q=T^(18/7), H=q^(11/18)=T^(11/7)')
print('operator q-sum baseline: N^(25/24)')
print('required post-completion saving: q^(-1/12) = T^(-3/14)')
print('BP square-root headline: q^(-1/32) = T^(-9/112)')
print('Pascadi favorable-semiprime T x H theorem factor: q^(-5/108)')
print('ALL ASSERTIONS PASSED')
