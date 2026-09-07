from __future__ import annotations

from fractions import Fraction
import contextlib
import importlib.util
import io

# G965 finite diagnostic / interval certificate.
# Run with an environment containing sympy and mpmath, e.g.
#   D:\Program Files\anaconda\python.exe outputs/G965/checker.py
# It imports the already-persisted G856/G898/G901 certificate code and does not
# modify any predecessor artifact.


def load_quiet(path: str, name: str):
    spec = importlib.util.spec_from_file_location(name, path)
    mod = importlib.util.module_from_spec(spec)
    assert spec.loader is not None
    with contextlib.redirect_stdout(io.StringIO()):
        spec.loader.exec_module(mod)
    return mod


g856 = load_quiet(r"outputs/G856/verify_full.py", "g856_for_g965")
g898 = load_quiet(r"outputs/G898/CHECKER.py", "g898_for_g965")
g901 = load_quiet(r"outputs/G901/cert_u5_rect.py", "g901_for_g965")

A = Fraction(17509, 10000)  # 1.7509
AREF = Fraction(4377637, 2500000)  # 1.7510548, G901 explicit point
TARGET = Fraction(1233, 625)  # 1.9728

# Re-run the repaired one-Buchstab coefficient at target and reference point.
old_A = g856.full_eval(A, panels=256)
old_R = g856.full_eval(AREF, panels=256)
def_A = old_A[-1]
def_R = old_R[-1]

# G901's persisted, explicitly retained 8x8 rational core.
save_901, area_901 = g901.certify(8, 8)

# G898's disjoint near-top-s rectangle.  C(a)=-log(a-1) is the outer L weight.
def outer_weight(a: Fraction):
    aa = g898.qiv(a)
    u = 1 / aa
    return g898.iv.log(u / (1 - u))

C_A = outer_weight(A)
C_R = outer_weight(AREF)
save_898_A = g898.C2 * C_A
save_898_R = g898.C2 * C_R

res_898 = def_A - save_898_A
res_901 = def_A - save_901
res_union = def_A - save_898_A - save_901
margin_ref_union = save_898_R + save_901 - def_R

# Exact physical collar created by lowering a from 1.7510548 to 1.7509.
U_A = Fraction(1, 1) / A
U_R = Fraction(1, 1) / AREF
J_collar = C_A - C_R
save_898_collar = g898.C2 * J_collar
collar_current = (def_A - def_R) - save_898_collar
fraction_collar_needed = res_union / collar_current
uniform_full_local = res_union / C_A
uniform_collar_local = res_union / J_collar

# Geometry / one-count localization checks.
SSTAR_901 = Fraction(147, 1280)
L_MAX_901 = (1 + SSTAR_901) / 2
S0_898 = Fraction(393, 2000)
SIGMA_TARGET = 2 * U_A - 1
TOP_S = Fraction(19, 96)

assert U_R < U_A < Fraction(29, 50)
assert L_MAX_901 < U_R  # G901 small-s core never reaches the new collar.
assert SSTAR_901 < S0_898  # the two retained corrections are disjoint in first-prime s.
assert SIGMA_TARGET == Fraction(2491, 17509)
assert SIGMA_TARGET < Fraction(4, 25) < S0_898 < TOP_S
assert float(def_A.a) > 0
assert float(res_898.a) > 0
assert float(res_901.a) > 0
assert float(res_union.a) > 0
assert float(margin_ref_union.a) > 0
assert 0 < float(fraction_collar_needed.a) < float(fraction_collar_needed.b) < 1

print("G965 a =", A, "=", float(A))
print("reference a =", AREF, "=", float(AREF))
print("Li target coefficient =", TARGET, "=", float(TARGET))
print()
print("G856 K(a)-1.9728 =", def_A)
print("G898 saving at a =", save_898_A)
print("G901 retained 8x8-core saving =", save_901)
print("G898-only residual =", res_898)
print("G901-only residual =", res_901)
print("DISJOINT UNION residual =", res_union)
print("union margin at reference a =", margin_ref_union)
print()
print("new L collar = (", U_R, ",", U_A, "]")
print("new L collar decimals = (", float(U_R), ",", float(U_A), "]")
print("new ratio collar: q^(0.7509) < r <= q^(0.7510548)")
print("collar outer-weight measure =", J_collar)
print("G898 saving restricted to collar =", save_898_collar)
print("current union collar coefficient increment =", collar_current)
print("fraction of collar coefficient needed if correction is collar-only =", fraction_collar_needed)
print("uniform local reduction needed if spread over all bad L =", uniform_full_local)
print("uniform local reduction needed if collar-only =", uniform_collar_local)
print()
print("G901 max outer L =", L_MAX_901, "=", float(L_MAX_901))
print("target collar lower L =", U_R, "=", float(U_R))
print("target sigma(L_max)=2/a-1 =", SIGMA_TARGET, "=", float(SIGMA_TARGET))
print("collar first-Buchstab band: sigma(L)<s<19/96")
print("G898 first-s box starts at", S0_898, "=", float(S0_898))
print("G901/G898 disjointness and collar geometry: PASS")
print("ALL_G965_CHECKS_PASSED")
