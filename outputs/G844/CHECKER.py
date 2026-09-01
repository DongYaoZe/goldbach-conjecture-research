from math import gcd, pi
from cmath import exp
from fractions import Fraction


def phi(n):
    return sum(1 for a in range(1, n + 1) if gcd(a, n) == 1)


def U(n):
    return [a for a in range(n) if gcd(a, n) == 1]


def ee(a, n):
    return exp(2j * pi * (a % n) / n)


def ramanujan(n, a):
    return sum(ee(a * x, n) for x in U(n))


def kloosterman(n, a, b):
    return sum(ee(a * x + b * pow(x, -1, n), n) for x in U(n))


def test_centered_2d_fourier():
    cases = 0
    err = 0.0
    for d in [5, 7, 8, 9, 10, 11, 12, 15]:
        units = U(d)
        ph = len(units)
        for C in units[:min(4, len(units))]:
            for a in range(d):
                for b in range(d):
                    lhs = 0j
                    for x in units:
                        for y in units:
                            delta = (1.0 if (x * y - C) % d == 0 else 0.0) - 1.0 / ph
                            lhs += delta * ee(a * x + b * y, d)
                    rhs = kloosterman(d, a, C * b) - ramanujan(d, a) * ramanujan(d, b) / ph
                    err = max(err, abs(lhs - rhs))
                    cases += 1
    assert err < 2e-10, (cases, err)
    print(f"PASS centered 2D Fourier identity cases={cases} maxerr={err:.3e}")


def matmul(A, B):
    n=len(A); m=len(B); k=len(B[0])
    return [[sum(A[i][t]*B[t][j] for t in range(m)) for j in range(k)] for i in range(n)]


def adjoint(A):
    return [[A[i][j].conjugate() for i in range(len(A))] for j in range(len(A[0]))]


def test_operator_singular_values():
    # Instead of numerical SVD, verify K K^* K = d^2 K. Hence every singular
    # value is 0 or d. Frobenius norm^2=d^2(phi(d)-1) then gives multiplicity.
    cases = 0
    err = 0.0
    ferr = 0.0
    for d in [5, 7, 8, 9, 10, 11, 12, 15]:
        units = U(d)
        ph = len(units)
        for C in units[:min(3, len(units))]:
            K = [[kloosterman(d, a, C*b) - ramanujan(d, a)*ramanujan(d, b)/ph
                  for b in range(d)] for a in range(d)]
            KKstarK = matmul(matmul(K, adjoint(K)), K)
            for i in range(d):
                for j in range(d):
                    err=max(err, abs(KKstarK[i][j]-d*d*K[i][j]))
            frob=sum(abs(z)**2 for row in K for z in row)
            ferr=max(ferr, abs(frob-d*d*(ph-1)))
            cases += 1
    assert err < 2e-8, (cases, err)
    assert ferr < 2e-8, (cases, ferr)
    print(f"PASS centered Kloosterman spectrum certificate KK*K=d^2K; rank=phi(d)-1; cases={cases} maxerr={err:.3e} froberr={ferr:.3e}")


def test_exact_bilinear_reconstruction():
    # deterministic complex coefficient vectors on unit residues; verify the
    # physical centered incidence equals d^-2 times the full Kloosterman DFT form.
    cases = 0
    err = 0.0
    for d in [5, 7, 8, 9, 11, 15]:
        units = U(d)
        ph = len(units)
        for C in units[:min(3, len(units))]:
            u = {x: complex(((3*x+1) % 7)-3, ((5*x+2) % 5)-2) for x in units}
            v = {y: complex(((2*y+4) % 11)-5, ((7*y+1) % 7)-3) for y in units}
            physical = 0j
            for x in units:
                for y in units:
                    delta = (1.0 if (x*y-C) % d == 0 else 0.0) - 1.0/ph
                    physical += u[x]*v[y]*delta
            uh = [sum(u[x]*ee(-a*x, d) for x in units) for a in range(d)]
            vh = [sum(v[y]*ee(-b*y, d) for y in units) for b in range(d)]
            dual = 0j
            for a in range(d):
                for b in range(d):
                    K = kloosterman(d, a, C*b) - ramanujan(d, a)*ramanujan(d, b)/ph
                    dual += uh[a]*vh[b]*K
            dual /= d*d
            err = max(err, abs(physical-dual))
            cases += 1
    assert err < 3e-9, (cases, err)
    print(f"PASS full-vector bilinear reconstruction cases={cases} maxerr={err:.3e}")


def bp_savings(lam):
    # Exponents delta_i in c^{-delta_i} for the three balanced BP terms
    return (
        Fraction(3,32) - lam/Fraction(8,1),
        Fraction(3,16) - 5*lam/Fraction(16,1),
        Fraction(7,18) - 2*lam/Fraction(3,1),
    )


def test_bp_block_restoration():
    # For a block of frequency length c^lambda, BP gives at best c^{-delta},
    # delta=min(delta_i), relative to the full c operator scale. Restoring the
    # full Fourier vector by positive blockwise Cauchy costs R=c^(1-lambda),
    # so the net factor over the exact global operator norm is c^(1-lambda-delta).
    lo = Fraction(13,28)
    hi = Fraction(7,12)
    min_def = None
    for i in range(20001):
        lam = lo + (hi-lo)*Fraction(i,20000)
        delta = min(bp_savings(lam))
        deficit = 1-lam-delta
        if min_def is None or deficit < min_def:
            min_def = deficit
    assert min_def == Fraction(5,12), min_def

    # G791 hoped-for block length lambda=beta on M2: 4/7 <= beta <= 7/12.
    # On this strip the third BP term is the bottleneck, giving
    # deficit = 1-beta-(7/18-2beta/3) = 11/18-beta/3 >= 5/12.
    b0 = Fraction(4,7); b1 = Fraction(7,12)
    for i in range(5001):
        beta = b0 + (b1-b0)*Fraction(i,5000)
        d1,d2,d3 = bp_savings(beta)
        assert d3 <= d1 and d3 <= d2
        deficit = 1-beta-d3
        assert deficit == Fraction(11,18)-beta/Fraction(3,1)
        assert deficit >= Fraction(5,12)
    print("PASS positive BP block restoration: any genuinely saving balanced block leaves >=c^(5/12-o(1)) loss")
    print("PASS M2 block length L=P: restoration deficit = c^(11/18-beta/3), hence >=c^(5/12)")


def test_bp_general_unbalanced_restoration():
    # Let block lengths be c^m and c^n. The general BP theorem contains the
    # symmetric term c^(max(m/2+n/6,m/6+n/2)-7/18). If the theorem is genuinely
    # power-saving on a block, this exponent is <0. Positive restoration of the
    # full DFT costs c^(1-(m+n)/2). Combining just this mandatory theorem term
    # gives net exponent >= 11/18-min(m,n)/3 > 5/12.
    for i in range(101):
        m=Fraction(i,100)
        for j in range(101):
            n=Fraction(j,100)
            hD=max(m/Fraction(2)+n/Fraction(6), m/Fraction(6)+n/Fraction(2))-Fraction(7,18)
            if hD < 0:
                nu=min(m,n)
                # saving of the full theorem implies in particular hD<0; the
                # actual H exponent is >=hD, so this is a lower bound on loss.
                net_lower=1-(m+n)/2+hD
                assert nu < Fraction(7,12)
                assert net_lower == Fraction(11,18)-nu/Fraction(3)
                assert net_lower > Fraction(5,12)
    print("PASS general unbalanced BP: any power-saving block + positive full-DFT restoration loses >c^(5/12)")


def test_bp_polya_v_restoration():
    # The Pólya-Vinogradov-style theorem contains (MN)^1/2/c^(3/4).
    # After positive restoration of c/M and c/N block counts via two Cauchy
    # inequalities, the unavoidable net exponent over the exact global operator
    # scale is [1-(m+n)/2] + [(m+n)/2-3/4] = 1/4.
    for i in range(101):
        m=Fraction(i,100)
        for j in range(101):
            n=Fraction(j,100)
            restoration=1-(m+n)/2
            mandatory=(m+n)/2-Fraction(3,4)
            assert restoration+mandatory == Fraction(1,4)
    print("PASS BP Pólya-Vinogradov alternative: positive full-DFT restoration loses at least c^(1/4)")


def test_bp_dual_short_fantasy_no_help():
    # Even if one (incorrectly for prime-supported vectors) imagined Fourier
    # localization to c/P=c^(1-beta), that exponent lies below BP's stated
    # nontriviality threshold 13/28 throughout M2.
    b0=Fraction(4,7); b1=Fraction(7,12)
    for i in range(1001):
        beta=b0+(b1-b0)*Fraction(i,1000)
        alpha=1-beta
        assert Fraction(5,12) <= alpha <= Fraction(3,7)
        assert alpha < Fraction(13,28)
    print("PASS hypothetical dual length c/P lies below BP nontriviality threshold throughout M2")


if __name__ == '__main__':
    test_centered_2d_fourier()
    test_operator_singular_values()
    test_exact_bilinear_reconstruction()
    test_bp_block_restoration()
    test_bp_general_unbalanced_restoration()
    test_bp_polya_v_restoration()
    test_bp_dual_short_fantasy_no_help()
    print('ALL_G844_DIAGNOSTICS_PASSED')
