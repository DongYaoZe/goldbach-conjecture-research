from fractions import Fraction as F
import math, random

# This checker validates algebraic identities and exponent ledgers used in G480.
# It is not evidence for Goldbach or for the analytic theorems imported from Routes183/195.


def normalization_checks(trials=50000):
    rng = random.Random(480)
    ok = 0
    for _ in range(trials):
        F0 = rng.randint(1, 20)
        A0 = rng.randint(1, 30)
        H = rng.randint(1, 20)
        J = rng.randint(1, 20)
        u = rng.randint(1, 50)
        Gamma = rng.randint(1, 20)
        G = rng.randint(1, 30)
        A = F0 * A0
        g = Gamma * J * G
        V = H * J * u
        q = A * V
        # Choose N divisible enough only to make all displayed scales rational.
        N = rng.randint(10**8, 10**10)

        X = F(u, 1)
        Y = F(N, g * A * V)
        XY = F(N, g * A * H * J)
        C = F(N, g * F0 * H)
        B = A0 * J

        assert F(q, 1) == F(A * H * J * u, 1)
        assert X * Y == XY
        assert B * XY == C
        # The target-gcd split used in the gate audit.
        assert g == Gamma * J * G

        # Gate ratio identity:
        # [sqrt(N/q)/G] / sqrt(Y) = sqrt(g)/G.
        lhs_sq = F(N, q * G * G) / Y
        rhs_sq = F(g, G * G)
        assert lhs_sq == rhs_sq

        # Joint-root / residual-root squared ratio is exactly X.
        assert XY / Y == X
        ok += 1
    return ok


def universal_nonempty_equivalence(trials=50000):
    # Work in ordinary positive real scales. Verify that U exceeds every lower
    # barrier iff the algebraic inequalities in the RESULT hold.
    rng = random.Random(195480)
    ok = 0
    for _ in range(trials):
        L = math.exp(rng.uniform(5, 20))
        C0 = rng.uniform(2, 20)
        D = rng.uniform(2, 15)
        Bp = rng.uniform(2, 25)
        X = math.exp(rng.uniform(0, 30))
        Y = math.exp(rng.uniform(20, 100))
        g = math.exp(rng.uniform(0, 20))
        G = math.exp(rng.uniform(0, 12))
        # q is only used through Lq in the actual-modulus gate.
        Lq = L * rng.uniform(0.85, 1.0)
        ell = math.log(L)
        logL = math.log(L)
        logX = math.log(X)
        logY = math.log(Y)
        logg = math.log(g)
        logG = math.log(G)
        logLq = math.log(Lq)
        logZ = D * logL + ell * ell
        logU = 0.5 * (logX + logY) - D * logL
        loglows = [
            logX,
            0.5 * logY - C0 * logL,
            logZ,
            0.5 * (logg + logY) - logG - Bp * logLq,
        ]
        direct = logU > max(loglows)

        conds = [
            logY > logX + 2 * D * logL,
            logX > 2 * (D - C0) * logL,
            logX + logY > 4 * D * logL + 2 * ell * ell,
            2 * logG + logX - logg > 2 * D * logL - 2 * Bp * logLq,
        ]
        derived = all(conds)
        if direct != derived:
            print('mismatch', L, C0, D, Bp, X, Y, g, G, Lq, U, lows, conds)
            raise AssertionError
        ok += 1
    return ok


def polylog_width_checks():
    # Let X=L^kappa and g/G^2=L^eta, with Lq~L.
    # Then effective multiplicative width exponent is
    # min(kappa/2+C0-D, kappa/2-eta/2+B-D).
    cases = []
    for kappa in [4, 8, 16, 30]:
        for eta in [-4, 0, 5, 20, 40]:
            for C0, D, B in [(12, 5, 10), (8, 6, 7), (20, 10, 4)]:
                w1 = F(kappa, 2) + C0 - D
                w2 = F(kappa - eta, 2) + B - D
                w = min(w1, w2)
                # Full-band criterion: eta <= 2(B-C0)
                full = eta <= 2 * (B - C0)
                # Nonempty gate criterion: eta < kappa + 2(B-D)
                nonempty = eta < kappa + 2 * (B - D)
                if full:
                    assert w == w1
                assert (w2 > 0) == nonempty
                cases.append((kappa, eta, C0, D, B, w, full, nonempty))
    return cases


def actual_h4_power_exponent_check():
    # Global pivotal cutoff R0=exp((log log N)^3) has log_N R0 -> 0.
    vals = []
    for logN in [10**4, 10**6, 10**8, 10**10]:
        ell = math.log(logN)
        x_max = ell**3 / logN
        vals.append((logN, x_max))
    assert all(vals[i+1][1] < vals[i][1] for i in range(len(vals)-1))
    return vals


if __name__ == '__main__':
    n1 = normalization_checks()
    n2 = universal_nonempty_equivalence()
    cases = polylog_width_checks()
    vals = actual_h4_power_exponent_check()
    print(f'normalization identities checked: {n1}')
    print(f'universal nonempty equivalences checked: {n2}')
    print(f'polylog taxonomy cases checked: {len(cases)}')
    print('log_N R0 samples:', ', '.join(f'{v:.6g}' for _, v in vals))
    print('G480 algebra/exponent checks: PASS')
