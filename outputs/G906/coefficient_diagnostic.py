from __future__ import annotations

from fractions import Fraction
import math

# G906 finite diagnostic only.  The mathematical result in RESULT.md is the
# exact integral target; these floating computations size the gap and test the
# formulas.  No finite computation is used as a proof of Goldbach.

A = Fraction(17, 10)
TAU = Fraction(7, 17)
RHO_REFINED_WALL = Fraction(21, 50)
L_REFINED_WALL = Fraction(29, 50)
L_MAX = Fraction(10, 17)
LI_CONST = Fraction(1233, 625)
RHO_BASELINE_WALL = Fraction(103, 256)


def simpson(f, a: float, b: float, n: int) -> float:
    if b <= a:
        return 0.0
    if n % 2:
        n += 1
    h = (b - a) / n
    total = f(a) + f(b)
    for i in range(1, n):
        total += (4.0 if i & 1 else 2.0) * f(a + i * h)
    return total * h / 3.0


def theta(s: float) -> float:
    return min((1.0 + s) / 2.0, (32.0 - 34.0 * s) / 39.0, 57.0 / 64.0 - 1.5 * s)


def hfun(u: float) -> float:
    if u <= 2.0:
        return 0.0
    return math.log(u - 1.0) / u


def sigma(L: float) -> float:
    return max(1.0 / 9.0, 2.0 * L - 1.0)


def delta(L: float, n: int) -> float:
    lo = sigma(L)
    hi = 19.0 / 96.0
    if lo >= hi:
        return 0.0
    return 4.0 * simpson(
        lambda s: (hfun(theta(s) / s - 1.0) - hfun(L / s - 1.0)) / (s * s),
        lo,
        hi,
        n,
    )


def delta_max_u4(L: float, n: int) -> float:
    # Deliberately over-optimistic one-layer ceiling: replace the improved
    # lower-sieve h-value by its maximum h(4) in the explicit u<=4 formula.
    lo = sigma(L)
    hi = 19.0 / 96.0
    if lo >= hi:
        return 0.0
    h4 = math.log(3.0) / 4.0
    return 4.0 * simpson(
        lambda s: (h4 - hfun(L / s - 1.0)) / (s * s), lo, hi, n
    )


def integrated(A0: float, B0: float, n: int, local) -> float:
    return simpson(lambda L: local(L, n) / (L * (1.0 - L)), A0, B0, n)


def eval_resolution(n: int) -> dict[str, float]:
    e_legal = integrated(0.5, float(L_REFINED_WALL), n, delta)
    e_collar_formal = integrated(float(L_REFINED_WALL), float(L_MAX), n, delta)
    e_max4 = integrated(0.5, float(L_MAX), n, delta_max_u4)
    k0 = 4.0 * (0.3 - math.log(0.7))
    k_hyb = k0 - e_legal
    deficit = k_hyb - float(LI_CONST)
    return {
        "e_legal": e_legal,
        "e_collar_formal": e_collar_formal,
        "e_max4": e_max4,
        "k0": k0,
        "k_hyb": k_hyb,
        "deficit": deficit,
        "k_formal_same_delta": k_hyb - e_collar_formal,
        "formal_same_delta_deficit": deficit - e_collar_formal,
        "k_one_layer_max4": k0 - e_max4,
        "one_layer_max4_deficit": k0 - e_max4 - float(LI_CONST),
    }


print("a=17/10")
print("tau=7/17 =", float(TAU))
print("baseline wall 103/256 =", float(RHO_BASELINE_WALL))
print("tau-baseline wall =", TAU - RHO_BASELINE_WALL, "=", float(TAU - RHO_BASELINE_WALL))
print("refined rho wall 21/50 =", float(RHO_REFINED_WALL))
print("low-rho collar width =", RHO_REFINED_WALL - TAU, "=", float(RHO_REFINED_WALL - TAU))
print("equivalent L collar = [29/50,10/17]")

# Exact total ordinary-baseline coefficient mass of the collar.
m_collar = 4.0 * (
    math.log(210.0 / 203.0) + 50.0 / 29.0 - 17.0 / 10.0
)
print("exact collar baseline formula: 4*(log(210/203)+50/29-17/10)")
print("collar baseline mass =", repr(m_collar))

r400 = eval_resolution(400)
r800 = eval_resolution(800)
for n, r in [(400, r400), (800, r800)]:
    print(f"resolution={n}")
    for key in sorted(r):
        print(f"  {key}={r[key]:.15f}")

print("resolution differences")
for key in sorted(r400):
    print(f"  {key}: {abs(r800[key]-r400[key]):.3e}")

W_full = math.log(10.0 / 7.0)
W_out = math.log(29.0 / 21.0)
W_collar = math.log(210.0 / 203.0)
deficit = r800["deficit"]
print("weight masses")
print("  W_full=log(10/7)=", repr(W_full))
print("  W_out=log(29/21)=", repr(W_out))
print("  W_collar=log(210/203)=", repr(W_collar))
print("average new local saving if spread on full interval =", deficit / W_full)
print("average new local saving if spread on outer band only =", deficit / W_out)
print("residual diagnostic after perfect collar deletion =", deficit - m_collar)
print("outer-band average after perfect collar deletion =", (deficit - m_collar) / W_out)

assert TAU > RHO_BASELINE_WALL
assert TAU < RHO_REFINED_WALL
assert float(RHO_REFINED_WALL - TAU) == float(Fraction(7, 850))
assert r800["deficit"] > 0.47
assert r800["e_collar_formal"] < 0.002
assert r800["deficit"] > m_collar
assert r800["one_layer_max4_deficit"] > 0.10
assert max(abs(r800[k] - r400[k]) for k in r400) < 1e-6
print("G906_COEFFICIENT_DIAGNOSTIC=PASS")
