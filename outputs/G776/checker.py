from __future__ import annotations

import cmath
import math


def e(x: float) -> complex:
    return cmath.exp(2j * math.pi * x)


def invmod(a: int, n: int) -> int:
    return pow(a, -1, n)


def phase_checks() -> tuple[int, float]:
    # Diagnostic finite incidences only.  The proof in RESULT.md is exact algebra.
    cases = 0
    max_err = 0.0
    primes = [101, 103, 107, 109]
    N = 10_006
    for n in primes:
        for q1 in range(17, 39):
            if math.gcd(q1, n) != 1:
                continue
            for q2 in range(19, 43):
                if math.gcd(q2, n) != 1:
                    continue
                for h1 in range(1, 13):
                    for h2 in range(1, 13):
                        delta = h2 * q1 - h1 * q2
                        if delta == 0 or delta % n:
                            continue
                        k = delta // n
                        if abs(k) > 4:
                            continue
                        lhs_mod = e((-N * h1 * invmod(q1, n) + N * h2 * invmod(q2, n)) / n)
                        rhs_mod = 1.0 + 0.0j
                        lhs_arch = e(N * h1 / (q1 * n) - N * h2 / (q2 * n))
                        rhs_arch = e(-N * k / (q1 * q2))
                        err = max(abs(lhs_mod - rhs_mod), abs(lhs_arch - rhs_arch))
                        max_err = max(max_err, err)
                        cases += 1
    assert cases > 0
    assert max_err < 1e-10, max_err
    return cases, max_err


def taylor_checks() -> tuple[int, float]:
    # Verify the rigorous exponential-series remainder bound in log scale.
    # This avoids catastrophic cancellation in a direct long floating sum.
    L = 10_000.0
    M = 8
    J = math.ceil(8 * (M + 1) * math.log(L))
    xs = [0.50 + 0.025 * j for j in range(21)]
    max_log_bound = -math.inf
    cases = 0
    for k in [-3, -2, -1, 1, 2, 3]:
        for x1 in xs:
            for x2 in xs:
                C = 2.0 * math.pi * abs(k) * x1 * x2
                # |R_J| <= exp(C) C^(J+1)/(J+1)!.
                log_bound = C + (J + 1) * math.log(C) - math.lgamma(J + 2)
                max_log_bound = max(max_log_bound, log_bound)
                cases += 1
    threshold_log = -M * math.log(L)
    assert max_log_bound < threshold_log, (max_log_bound, threshold_log, J)
    return cases, math.exp(max_log_bound)


def shell_replacement_check() -> tuple[int, complex, complex]:
    # A tiny exact orthogonality analogue: any off-shell changes disappear after
    # multiplication by 1_{Delta=0}.  This is intentionally elementary.
    tuples = []
    for A in range(2, 6):
        for B in range(2, 6):
            for p1 in [5, 7, 11]:
                for p2 in [5, 7, 11]:
                    for n in [5, 7, 11, 13]:
                        delta = A * p1 - B * p2 - n
                        tuples.append((A, B, p1, p2, n, delta))

    exact1 = 0.0 + 0.0j
    exact2 = 0.0 + 0.0j
    shell = 0
    for A, B, p1, p2, n, delta in tuples:
        w = complex(A + p1 / 100.0, B + p2 / 100.0)
        if delta == 0:
            wsharp = w
            shell += 1
        else:
            wsharp = w + complex(1000 + n, -777 + delta)
        if delta == 0:
            exact1 += w
            exact2 += wsharp
    assert shell > 0
    assert exact1 == exact2
    return shell, exact1, exact2


if __name__ == "__main__":
    pcases, perr = phase_checks()
    tcases, terr = taylor_checks()
    shell, s1, s2 = shell_replacement_check()
    print(f"phase_cases={pcases} max_phase_error={perr:.3e}")
    print(f"taylor_cases={tcases} max_taylor_error={terr:.3e}")
    print(f"shell_cases={shell} exact_equal={s1 == s2}")
    print("checks=PASS")
