from __future__ import annotations

"""G1031 diagnostics for Route426 + reverse-sequence double-sieve targets.

This checker does NOT prove a reverse double-sieve theorem. It verifies the
coefficient arithmetic conditional on such a theorem and replays only frozen /
promotion-grade project certificate code:

  * G856: repaired one-Buchstab bad-semiprime coefficient;
  * G960: source-shrunk Route426 two-Buchstab core.

Run with the existing Anaconda environment containing mpmath/sympy.
"""

from fractions import Fraction as Q
import contextlib
import importlib.util
import io
from pathlib import Path

import mpmath as mp

iv = mp.iv
iv.dps = 70
ROOT = Path(__file__).resolve().parents[2]
TARGET = Q(1233, 625)  # 1.9728
A_ROUTE426 = Q(4377637, 2500000)
SSTAR = Q(147, 1280)


def load_quiet(path: Path, name: str):
    spec = importlib.util.spec_from_file_location(name, path)
    mod = importlib.util.module_from_spec(spec)
    assert spec.loader is not None
    with contextlib.redirect_stdout(io.StringIO()):
        spec.loader.exec_module(mod)
    return mod


def qiv(q: Q):
    q = Q(q)
    return iv.mpf(q.numerator) / q.denominator


def fmt(x):
    return f"[{mp.nstr(x.a, 25)}, {mp.nstr(x.b, 25)}]"


g856 = load_quiet(ROOT / "outputs" / "G856" / "verify_full.py", "g856_for_g1031")
g960 = load_quiet(ROOT / "outputs" / "G960" / "checker.py", "g960_for_g1031")

# Promotion-grade source-shrunk core from G960.  Its outer L integral is already
# saturated on the retained s-triangle.  Lowering a below the Route426 point
# increases 1/a, so the same disjoint physical core remains available provided
# 2/a-1 > s_* (with much more room than the source epsilon shrink requires).
E2, AREA = g960.core_saving(10, 10)

assert float(E2.a) > 0
assert AREA == Q(90601, 16220160000)


def k0_iv(a: Q):
    aa = qiv(a)
    return 4 * (2 - aa - iv.log(aa - 1))


def row(a: Q):
    assert a <= A_ROUTE426
    assert 2 / a - 1 > SSTAR
    old = g856.full_eval(a, panels=256)[-1]  # K_856(a)-1.9728
    residual = old - E2                    # K_426-module(a)-1.9728
    J = k0_iv(a)                           # exact reverse uniform-saving multiplier
    hcrit = residual / J
    return old, residual, J, hcrit


print("G1031 Route426 source-shrunk core E2 =", fmt(E2))
print("G1031 retained exact area =", AREA, float(AREA))
print("Route426 support point =", A_ROUTE426, float(A_ROUTE426))
print("sstar =", SSTAR, float(SSTAR))

for a, clean in [(Q(1751, 1000), Q(234, 1_000_000)),
                 (Q(17509, 10000), Q(660, 1_000_000))]:
    old, residual, J, hcrit = row(a)
    print("\na =", a, float(a))
    print("2/a-1-sstar =", 2 / a - 1 - SSTAR, float(2 / a - 1 - SSTAR))
    print("G856 excess =", fmt(old))
    print("Route426 residual deficit =", fmt(residual))
    print("J(a)=K0(a) =", fmt(J))
    print("uniform H_B critical =", fmt(hcrit))
    # If the new reverse saving were confined only to the ratio collar newly
    # exposed below Route426, its available classical upper mass is only
    # K0(a)-K0(a_route426).  This is a useful localization diagnostic.
    J_collar = J - k0_iv(A_ROUTE426)
    hcrit_collar = residual / J_collar
    print("new-collar J =", fmt(J_collar))
    print("collar-only H_B critical =", fmt(hcrit_collar))
    assert float(residual.a) > 0
    assert float(hcrit.a) > 0
    assert float(hcrit_collar.a) > 0.97
    # Clean rational sufficient constants must sit strictly above the full
    # upper endpoint of the certified critical interval.
    assert qiv(clean).a > hcrit.b
    margin = qiv(clean) * J - residual
    assert float(margin.a) > 0
    print("clean H_B =", clean, float(clean))
    print("clean coefficient margin =", fmt(margin))

# At the promoted Route426 point the source-shrunk core already crosses 1.9728.
oldR = g856.full_eval(A_ROUTE426, panels=256)[-1]
resR = oldR - E2
assert float(resR.b) < 0
print("\nRoute426 point residual =", fmt(resR))
print("ALL_G1031_DIAGNOSTICS_PASSED")
print("checks 17")
