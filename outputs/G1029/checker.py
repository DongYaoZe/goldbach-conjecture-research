from __future__ import annotations

from fractions import Fraction as Q
from pathlib import Path
import contextlib
import hashlib
import importlib.util
import io

ROOT = Path(__file__).resolve().parents[2]

EXPECTED = {
    ROOT / 'outputs' / 'G959' / 'RESULT.md': 'd8aa90ac9d0e78caa78bd653fbae34f8f42906129b7524408b46e7739124f0d4',
    ROOT / 'outputs' / 'G959' / 'interval_certificate.py': '31670b1f943300a6131ea18e6e7ff49f480e8611b335f51dd35e13b8525ac171',
    ROOT / 'outputs' / 'G960' / 'RESULT.md': '988b1620eac3984d4b6335545f518d1c3655785b21f79851dc7edd86d1557d52',
    ROOT / 'outputs' / 'G960' / 'checker.py': '8af629540f177adb7cc3d872394eda14589fd6a78abff4d0368f71b38655e08f',
}


def sha256(path: Path) -> str:
    h = hashlib.sha256()
    with path.open('rb') as f:
        for block in iter(lambda: f.read(1 << 20), b''):
            h.update(block)
    return h.hexdigest()


for p, expected in EXPECTED.items():
    got = sha256(p)
    assert got == expected, (p, got, expected)
    if p.name == 'RESULT.md':
        sidecar = p.with_name('RESULT.sha256')
        assert sidecar.exists(), sidecar
        stored = sidecar.read_text(encoding='ascii').split()[0].lower()
        assert stored == got, (p, stored, got)


def load(path: Path, name: str):
    spec = importlib.util.spec_from_file_location(name, str(path))
    mod = importlib.util.module_from_spec(spec)
    with contextlib.redirect_stdout(io.StringIO()):
        spec.loader.exec_module(mod)
    return mod


g959 = load(ROOT / 'outputs' / 'G959' / 'interval_certificate.py', 'g959_interval')
g960 = load(ROOT / 'outputs' / 'G960' / 'checker.py', 'g960_checker')

iv = g959.iv
qiv = g959.qiv
lower = g959.lower
upper = g959.upper
fmt = g959.fmt

A = Q(1751, 1000)                         # 1.7510
A_REF = Q(4377637, 2500000)               # promoted 1.7510548
LI = Q(1233, 625)                          # 1.9728
S3_CAND = Q(3097359195477, 10**20)         # G962 candidate only; NOT in strict ledger

# Independent frozen Route417/G856 coefficient replay.
K_A, X_A, _ = g959.old_route417(A, panels=384)
K_REF, X_REF, _ = g959.old_route417(A_REF, panels=384)

# Promotion-grade G960 source-shrunk two-Buchstab core.
E2, E2_AREA = g960.core_saving(10, 10)

# Exact source support for the same G960 core at a=1.7510.
assert Q(29, 50) - Q(1, 1) / A > 0
assert Q(2, 1) / A - 1 - g960.SSTAR > 0
assert Q(29, 50) - Q(1, 1) / A_REF > 0
assert Q(2, 1) / A_REF - 1 - g960.SSTAR > 0

STRICT_EXCESS = X_A - E2
REF_EXCESS = X_REF - E2
COLLAR_INCREMENT = K_A - K_REF

assert float(lower(STRICT_EXCESS)) > 0
assert float(upper(REF_EXCESS)) < 0
assert float(lower(COLLAR_INCREMENT)) > 0

# Exact physical shell created by lowering a from the maintained point.
L_REF = Q(1, 1) / A_REF
L_A = Q(1, 1) / A
B_REF = 2 * L_REF - 1
B_A = 2 * L_A - 1
assert L_REF < L_A < Q(29, 50)
assert B_REF < B_A
assert A_REF - A == Q(137, 2500000)

# Outer coefficient measure of the new ratio collar.
# Since L/(1-L)=1/(a-1), integral dL/[L(1-L)] is log((a_ref-1)/(a-1)).
J_COLLAR = iv.log(qiv(A_REF - 1) / qiv(A - 1))
J_TOTAL = -iv.log(qiv(A - 1))
assert float(lower(J_COLLAR)) > 0
assert float(lower(J_TOTAL)) > 0

# Safe ratios: how much of the newly exposed collar would have to be removed
# if a successor correction were forced to live only there.
frac_lo = lower(STRICT_EXCESS) / upper(COLLAR_INCREMENT)
frac_hi = upper(STRICT_EXCESS) / lower(COLLAR_INCREMENT)
local_collar_need_lo = lower(STRICT_EXCESS) / upper(J_COLLAR)
local_collar_need_hi = upper(STRICT_EXCESS) / lower(J_COLLAR)
local_global_need_lo = lower(STRICT_EXCESS) / upper(J_TOTAL)
local_global_need_hi = upper(STRICT_EXCESS) / lower(J_TOTAL)

# Candidate-only comparison; not used in the strict maintained answer.
AFTER_G962_CAND = STRICT_EXCESS - qiv(S3_CAND)

print('G1029 exact maintained-ledger certificate')
print('a =', A, '=', float(A))
print('maintained reference a_ref =', A_REF, '=', float(A_REF))
print('G959 old Route417 K(a) = [', fmt(lower(K_A), 50), ',', fmt(upper(K_A), 50), ']')
print('G959 old excess K(a)-1.9728 = [', fmt(lower(X_A), 50), ',', fmt(upper(X_A), 50), ']')
print('G960 promotion-grade E2 core = [', fmt(lower(E2), 50), ',', fmt(upper(E2), 50), ']')
print('G960 retained area =', E2_AREA, '=', float(E2_AREA))
print('STRICT maintained excess after E2 = [', fmt(lower(STRICT_EXCESS), 50), ',', fmt(upper(STRICT_EXCESS), 50), ']')
print('reference corrected excess at 1.7510548 = [', fmt(lower(REF_EXCESS), 50), ',', fmt(upper(REF_EXCESS), 50), ']')
print('new ratio collar exponent width =', A_REF-A, '=', float(A_REF-A))
print('L collar = (', L_REF, ',', L_A, ']')
print('L width =', L_A-L_REF, '=', float(L_A-L_REF))
print('sigma=2L-1 collar = (', B_REF, ',', B_A, ']')
print('collar coefficient increment K(a)-K(a_ref) = [', fmt(lower(COLLAR_INCREMENT), 50), ',', fmt(upper(COLLAR_INCREMENT), 50), ']')
print('collar outer measure J = [', fmt(lower(J_COLLAR), 50), ',', fmt(upper(J_COLLAR), 50), ']')
print('collar-only required fraction interval = [', frac_lo, ',', frac_hi, ']')
print('collar-only constant local reduction interval = [', local_collar_need_lo, ',', local_collar_need_hi, ']')
print('whole-band constant local reduction interval = [', local_global_need_lo, ',', local_global_need_hi, ']')
print('G962 candidate S3 (NOT COUNTED) =', S3_CAND, '=', float(S3_CAND))
print('if G962 later validates, excess would be [', fmt(lower(AFTER_G962_CAND), 50), ',', fmt(upper(AFTER_G962_CAND), 50), ']')

# Clean sufficient main-order target: fixed exact rational strictly above the
# maintained-deficit interval upper endpoint. This avoids deriving a proof
# threshold through ordinary floating-point rounding.
CLEAN_TARGET = Q(499204885249, 10**15)
CLEAN_GAP = qiv(CLEAN_TARGET) - STRICT_EXCESS
assert float(lower(CLEAN_GAP)) > 0
print('clean sufficient new global saving >', CLEAN_TARGET, '=', float(CLEAN_TARGET))
print('clean target minus strict deficit interval = [', fmt(lower(CLEAN_GAP), 50), ',', fmt(upper(CLEAN_GAP), 50), ']')

# Candidate third layer is tiny relative to the strict remaining deficit.
assert float(lower(AFTER_G962_CAND)) > 0

print('G1029_CHECKER_PASS')
