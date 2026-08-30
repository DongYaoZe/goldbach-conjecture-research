#!/usr/bin/env python3
"""Finite-cutoff convex-mixture sanity checks for Goldbach child G129.

Pure stdlib, no external dependencies.  The script works on logarithmic exponents:
if d ~ N^t and the cutoff is alpha=N^eta, then d<=alpha is represented by t<=eta.
For a squarefree r-prime cell with exponent vector x=(x_1,...,x_r), the normalized
physical coefficient W/log N for a sharp cutoff eta is

    sum_{empty != I subset {1,...,r}} (-1)^|I| x_I 1_{x_I <= eta}.

For a convex mixture theta_j of sharp cutoffs eta_j, this equals the same subset
sum with the survival function F(t)=sum_j theta_j 1_{t<=eta_j}.
"""
from __future__ import annotations

import itertools
import random


def survival(t, etas, weights):
    return sum(w for e, w in zip(etas, weights) if t <= e + 1e-14)


def sharp_w(exps, eta):
    ans = 0.0
    r = len(exps)
    for mask in range(1, 1 << r):
        t = sum(exps[i] for i in range(r) if (mask >> i) & 1)
        bits = mask.bit_count()
        if t <= eta + 1e-14:
            ans += (-1.0 if bits % 2 else 1.0) * t
    return ans


def mixed_w_direct(exps, etas, weights):
    return sum(w * sharp_w(exps, e) for e, w in zip(etas, weights))


def mixed_w_via_F(exps, etas, weights):
    ans = 0.0
    r = len(exps)
    for mask in range(1, 1 << r):
        t = sum(exps[i] for i in range(r) if (mask >> i) & 1)
        bits = mask.bit_count()
        ans += (-1.0 if bits % 2 else 1.0) * t * survival(t, etas, weights)
    return ans


def random_weights(n, rng):
    a = [rng.random() for _ in range(n)]
    s = sum(a)
    return [x / s for x in a]


def fmt(v):
    return f"{v:+.12f}"


def main():
    rng = random.Random(129260829)
    eta_min = 0.20
    eta_max = 1.0 / 3.0
    etas = [eta_min, 0.22, 0.24, 0.28, 0.31, eta_max]

    # Exact hostile cells used in RESULT.md.
    # 1) Macroscopic semiprime: rho < eta_min, other factor > eta_max.
    semiprime = (0.19, 0.79)  # total exponent .98; can be shifted to a cN box.
    # 2) Pure-parity Omega_3: two-small core exponent stays below eta_min,
    #    third factor is beyond eta_max.
    parity3 = (0.06, 0.07, 0.85)  # first two sum .13 < .20.
    # 3) Near-cubic Omega_3: useful to show endpoint mass at eta=1/3 worsens sign.
    nearcube3 = (0.331, 0.331, 0.331)

    print("etas:", " ".join(f"{e:.12f}" for e in etas))
    print("semiprime exponents:", semiprime)
    print("parity Omega3 exponents:", parity3)
    print("near-cubic Omega3 exponents:", nearcube3)
    print()

    max_identity_error = 0.0
    for trial in range(12):
        weights = random_weights(len(etas), rng)
        # Force a few structurally different mixtures.
        if trial == 0:
            weights = [1.0, 0, 0, 0, 0, 0]
        elif trial == 1:
            weights = [0, 0, 0, 0, 0, 1.0]
        elif trial == 2:
            weights = [0.5, 0, 0, 0, 0, 0.5]
        elif trial == 3:
            weights = [0.75, 0, 0, 0, 0, 0.25]

        # Verify convex average == F-formula on random squarefree cells.
        for r in (2, 3, 4):
            for _ in range(100):
                exps = [rng.uniform(0.01, 0.55) for _ in range(r)]
                if sum(exps) >= 0.995:
                    continue
                a = mixed_w_direct(exps, etas, weights)
                b = mixed_w_via_F(exps, etas, weights)
                max_identity_error = max(max_identity_error, abs(a - b))

        ws = mixed_w_via_F(semiprime, etas, weights)
        wp = mixed_w_via_F(parity3, etas, weights)
        wc = mixed_w_via_F(nearcube3, etas, weights)
        top_mass = weights[-1]
        print(
            f"trial={trial:02d} top_mass={top_mass:.8f} "
            f"W2/logN={fmt(ws)} W3par/logN={fmt(wp)} "
            f"W3cube/logN={fmt(wc)}"
        )

    print()
    print("max |direct mixture - F formula| =", f"{max_identity_error:.3e}")
    print("expected invariant semiprime W/logN = -0.19")
    print("expected invariant parity Omega3 W/logN = 0")
    print("for the near-cubic cell only cutoff eta=1/3 sees the single primes,")
    print("so W/logN is approximately -0.993 * (mass at eta=1/3).")

    # Analytic minimax floor in the G123 clean boundary regime eta_min in [1/5,1/4).
    print()
    print("semiprime derivative floor over rho<eta_min:")
    for eta0 in (0.20, 0.21, 0.22, 0.23, 0.24, 0.249):
        print(f"  eta_min={eta0:.3f}: sup_rho<eta_min rho = {eta0:.3f} (limit)")
    print("Thus, within [1/5,1/4), the derivative-only floor is minimized at eta_min=1/5.")
    print("This does not cure the invariant parity Omega3 row, whose centered term is -S(N).")


if __name__ == "__main__":
    main()
