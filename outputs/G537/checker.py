from fractions import Fraction as F
import cmath
import math

# G537 structural checker.
# This checks exact finite-group identities and exponent ledgers only.


def prime_factors(n):
    out = []
    d = 2
    while d * d <= n:
        if n % d == 0:
            out.append(d)
            while n % d == 0:
                n //= d
        d += 1
    if n > 1:
        out.append(n)
    return out


def primitive_root(p):
    fac = prime_factors(p - 1)
    for g in range(2, p):
        if all(pow(g, (p - 1) // r, p) != 1 for r in fac):
            return g
    raise RuntimeError


def additive_ratio_identity():
    # For unit-supported alpha,gamma, verify
    # E = q^{-1} sum_{a != 0} X(a)Y(-a) - |sum alpha|^2|sum gamma|^2/[q(q-1)],
    # where E is the centered product-congruence energy.
    maxerr = 0.0
    for q in (17, 19, 23):
        alpha = {2: 1.0 + .2j, 3: -.7 + .1j, 5: .4 - .3j}
        gamma = {4: .8 + .1j, 6: -1.1 + .2j, 7: .5 + .4j}
        zeta = lambda t: cmath.exp(2j * math.pi * (t % q) / q)

        D = 0j
        for x1, a1 in alpha.items():
            for x2, a2 in alpha.items():
                for p1, b1 in gamma.items():
                    for p2, b2 in gamma.items():
                        if (x1 * p1 - x2 * p2) % q == 0:
                            D += a1 * a2.conjugate() * b1 * b2.conjugate()
        Atot = sum(alpha.values())
        Ptot = sum(gamma.values())
        E = D - abs(Atot) ** 2 * abs(Ptot) ** 2 / (q - 1)

        rhs = 0j
        for h in range(1, q):
            Xh = sum(
                a1 * a2.conjugate() * zeta(h * x1 * pow(x2, -1, q))
                for x1, a1 in alpha.items()
                for x2, a2 in alpha.items()
            )
            Ymh = sum(
                b1 * b2.conjugate() * zeta(-h * p2 * pow(p1, -1, q))
                for p1, b1 in gamma.items()
                for p2, b2 in gamma.items()
            )
            rhs += Xh * Ymh / q
        rhs -= abs(Atot) ** 2 * abs(Ptot) ** 2 / (q * (q - 1))
        maxerr = max(maxerr, abs(E - rhs))
    assert maxerr < 1e-9, maxerr
    print('PASS exact centered additive-ratio Fourier identity; maxerr', maxerr)


def scale_ledger():
    for beta in (F(4, 7), F(23, 40), F(7, 12)):
        h = 2 * beta - 1          # H exponent in Q
        p = beta                  # P exponent in Q
        R = 3 * beta - 1          # HP exponent in Q
        X = 4 * beta - 1          # HP^2 exponent in Q
        assert 2 * p == 1 + h     # P^2 = QH
        assert R == h + p
        assert X == R + p

        # Vaughan choice U=V=sqrt(H).
        uv = h / 2
        assert p - uv == F(1, 2)  # P/sqrt(H) = sqrt(Q)

        # Critical Type-I divisor M=H: smooth cofactor L=P/H=Q/P,
        # reciprocal completion dual q/L=P.
        L = p - h
        dual = 1 - L
        assert L == 1 - p
        assert dual == p

        # Blomer-Pascadi Theorem 1.1, equal complete lengths P=q^beta.
        # Relative to the best trivial q-bound, the worst term in this M2 strip is
        # q^(2 beta/3 - 7/18), hence saving delta_BP=7/18-2 beta/3.
        delta_bp = F(7, 18) - F(2, 3) * beta
        assert delta_bp >= 0

        # A pointwise Type-I Fourier bound P^2 q^-delta would need delta>beta
        # merely to fall below the natural P scale needed after the other ratio spectrum.
        assert delta_bp < beta

        # FKS prime-product variance scale Q P^2; max-weighting by H^2 misses desired
        # Q X=Q*(H P^2) by a factor H.
        fks_weighted = 2 + 3 * h   # Q^2 H^3, in Q-exponent
        desired = 2 + 2 * h        # Q^2 H^2 = Q X
        assert fks_weighted - desired == h

        print('beta', beta, 'H,P,R,X=', h, p, R, X,
              'sqrtH=', uv, 'TypeI L,dual=', L, dual,
              'BP delta=', delta_bp, 'FKS miss=', h)
    print('PASS M2/Vaughan/BP/FKS exponent ledger')


def type_ii_geometry():
    # With U=V=sqrt(H), a Vaughan Type-II bilinear pair rs~P satisfies
    # sqrt(H) < r,s < P/sqrt(H)=sqrt(Q).
    for beta in (F(4, 7), F(23, 40), F(7, 12)):
        h = 2 * beta - 1
        lo = h / 2
        hi = F(1, 2)
        assert lo < beta / 2 < hi
        # Any dyadic exponents u,v in the Type-II window add to beta.
        # Endpoints pair lo with beta-lo=1/2.
        assert beta - lo == hi
        print('beta', beta, 'TypeII exponent window [', lo, ',', hi, '], u+v=', beta)
    print('PASS Vaughan Type-II window geometry')


if __name__ == '__main__':
    additive_ratio_identity()
    scale_ledger()
    type_ii_geometry()
    print('ALL G537 STRUCTURAL CHECKS PASS')
