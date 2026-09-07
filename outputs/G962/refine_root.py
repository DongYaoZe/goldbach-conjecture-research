from __future__ import annotations

"""Rigorous scalar root for G962 using frozen G959's independent Route417
interval engine, a safe rational lower bound for frozen G960's source-shrunk
10x10 two-Buchstab core, and a safe rational lower bound for G962's disjoint
third-layer core.

The G960 retained v-range is <=25/128-s (~0.084 on the relevant s strip),
whereas G962 uses v>=0.0997, so the physical cores are disjoint.
"""

from fractions import Fraction as Q
import importlib.util

spec = importlib.util.spec_from_file_location(
    "g959cert", r"outputs/G959/interval_certificate.py"
)
m = importlib.util.module_from_spec(spec)
spec.loader.exec_module(m)

# Frozen G960 RESULT gives
# E2_eps_core >= 1.0247342540627665...e-5.
# Truncate strictly downward.
S2 = Q("0.0000102473425406276")

# G962 verify_core.py gives
# E3_eps_core >= 3.097359195477753272...e-8.
# Truncate strictly downward.
S3 = Q("0.00000003097359195477")
S = S2 + S3

# Candidate bracket; K_417 is strictly decreasing in a on this neighborhood.
PTS = [
    Q(175105467530, 100_000_000_000),   # 1.75105467530
    Q(175105467531, 100_000_000_000),   # 1.75105467531
]

print("S2_SAFE", S2, float(S2))
print("S3_SAFE", S3, float(S3))
print("S_TOTAL_SAFE", S, float(S))
vals=[]
for a in PTS:
    K, excess, E = m.old_route417(a, panels=384)
    f = excess - m.qiv(S)
    vals.append(f)
    print("a", a, float(a))
    print("f lower", m.fmt(m.lower(f), 55))
    print("f upper", m.fmt(m.upper(f), 55))
    print("support", m.support_checks(a))

assert m.strictly_positive(vals[0])
assert m.strictly_negative(vals[1])
for a in PTS:
    chk=m.support_checks(a)
    assert chk["U_below_29_50"] > 0 and chk["b_above_sstar"] > 0

# G962 outer box remains fully present under the conservative a<=160/89 bound.
assert PTS[1] < Q(160,89)

print("G962_COMBINED_ROOT_BRACKET=PASS")
print("ROOT:", float(PTS[0]), "< a_23 <", float(PTS[1]))
