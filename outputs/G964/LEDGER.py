from __future__ import annotations

# G964 exact current-ledger replay using frozen interval implementations.
# Run with an environment containing sympy+mpmath, e.g.
#   "D:\\Program Files\\anaconda\\python.exe" outputs\\G964\\LEDGER.py
# This is a coefficient certificate, not a finite Goldbach verification.

from fractions import Fraction
import contextlib
import hashlib
import importlib.util
import io
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
A0 = Fraction(1751, 1000)
TARGET = Fraction(1233, 625)


def load(rel: str, name: str):
    path = ROOT / rel
    spec = importlib.util.spec_from_file_location(name, path)
    mod = importlib.util.module_from_spec(spec)
    with contextlib.redirect_stdout(io.StringIO()):
        spec.loader.exec_module(mod)
    return mod


def sha256(path: Path) -> str:
    h = hashlib.sha256()
    with path.open('rb') as f:
        for chunk in iter(lambda: f.read(1 << 20), b''):
            h.update(chunk)
    return h.hexdigest()


def verify_sidecar(task: str):
    d = ROOT / 'outputs' / task
    result = d / 'RESULT.md'
    side = d / 'RESULT.sha256'
    assert result.exists() and side.exists(), task
    recorded = side.read_text(encoding='utf-8-sig').split()[0]
    actual = sha256(result)
    assert recorded == actual, (task, recorded, actual)
    return actual


for task in ['G856', 'G898', 'G959', 'G960']:
    print(task, 'RESULT_SHA256', verify_sidecar(task))

old = load(r'outputs/G856/verify_full.py', 'g856_frozen')
g960 = load(r'outputs/G960/checker.py', 'g960_frozen')
g898 = load(r'outputs/G898/CHECKER.py', 'g898_frozen')

# 1. Hostile-certified one-Buchstab coefficient at a=1.7510.
old_excess = old.full_eval(A0, panels=256)[-1]

# 2. Frozen G960 source-shrunk two-Buchstab core.  Its retained outer s-strip
# remains fully available at smaller a=A0 because 2/a-1 only increases.
gain960, area960 = g960.core_saving(10, 10)
assert gain960.a > 0

# 3. Frozen G898 rectangle, with the missing complete-old-family lemma supplied
# independently here.  On its first-prime strip s in [393/2000,79/400] and for
# every physical second exponent 0<t<s, the old-level cover is
# theta(s)-s-2t > theta(s)-3s >= 3/1600.  Thus its local replacement is globally
# consistent.  The exact rectangle has large source margins, so a fixed source
# epsilon can be chosen; shrinking both old/new levels equally only increases
# the explicit F=1/u difference on its [1,3] branch.
smax = Fraction(79, 400)
old_family_margin = Fraction(57,64) - Fraction(3,2)*smax - 3*smax
assert old_family_margin == Fraction(3,1600) > 0

AA = g898.qiv(A0)
C = g898.iv.log((1/AA)/(1-1/AA))  # -log(a-1)
gain898 = g898.C2 * C
assert gain898.a > 0

remaining = old_excess - gain960 - gain898
assert remaining.a > 0

print('a0=', A0, float(A0))
print('old_K417_minus_1.9728=', old_excess)
print('G960_source_shrunk_gain=', gain960)
print('G960_retained_area=', area960)
print('G898_C2=', g898.C2)
print('G898_complete_old_family_margin=', old_family_margin, float(old_family_margin))
print('G898_global_gain_at_a0=', gain898)
print('CURRENT_VALIDATED_TWO_BUCHSTAB_DEFICIT=', remaining)
print('CURRENT_DEFICIT_LOWER=', remaining.a)
print('CURRENT_DEFICIT_UPPER=', remaining.b)
print('G964_LEDGER_PASS')
