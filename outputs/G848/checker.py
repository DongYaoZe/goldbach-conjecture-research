from __future__ import annotations

from decimal import Decimal, getcontext
from fractions import Fraction
from hashlib import sha256
from pathlib import Path

getcontext().prec = 90
ROOT = Path(__file__).resolve().parents[2]
OUT = Path(__file__).resolve().parent
NB = OUT / "sources" / "_Goldbach_II.nb"
PKG = OUT / "sources" / "SieveFunctions.m"

EXPECTED_HASHES = {
    NB: "b100e3ffb6798a25b8e3fe1efd8fd366e191b918daabb0814ea5ea1ac442775b",
    PKG: "d05105ad6dda489b8114bb1c3c0bd1928bc71c783367023125fda198ba85a545",
    ROOT / "tasks" / "G848.md": "0ee9713d7bbd087e6fa2a41262574006b3944a39f6e356bd34b77a6aed7d73da",
    ROOT / "00_RESEARCH_PROTOCOL.md": "67fac6d6ac80dd8ba8158a0b240474d182701bcbe4b7fbc4e40ee5d4687e7ad3",
}

for p, expected in EXPECTED_HASHES.items():
    got = sha256(p.read_bytes()).hexdigest()
    assert got == expected, (p, got, expected)

nb = NB.read_text(encoding="utf-8", errors="replace")
pkg = PKG.read_text(encoding="utf-8", errors="replace")

# Author-notebook outputs, read verbatim from the ancillary notebook.
raw = {
    1: Decimal("12.902021198305567"),
    2: Decimal("6.533916074413712"),
    3: Decimal("10.43652258102573"),
    4: Decimal("3.3113047428125117"),
    5: Decimal("0.27230091024872316"),
    6: Decimal("5.25943291095352"),
    7: Decimal("2.6593129122924477"),
    8: Decimal("2.4214527588254584"),
    9: Decimal("1.382532357898414"),
    10: Decimal("0.9604572683326614"),
    11: Decimal("1.3065591849421172"),
    12: Decimal("3.9124355230893557"),
    13: Decimal("2.8350861016936713"),
    14: Decimal("0.1935019824660735769"),
    15: Decimal("0.1836102905953584272"),
}
for v in raw.values():
    # The notebook is the source of these values, not this table alone.
    assert str(v) in nb
assert "1.9728182870748967`" in nb

# Directed decimals printed in the paper.  The positive-sign terms need lower
# bounds; the negative-sign terms need upper bounds.
printed = {
    1: Decimal("12.902021"),
    2: Decimal("6.533916"),
    3: Decimal("10.436523"),
    4: Decimal("3.311305"),
    5: Decimal("0.272301"),
    6: Decimal("5.259433"),
    7: Decimal("2.659313"),
    8: Decimal("2.421452"),
    9: Decimal("1.382532"),
    10: Decimal("0.960457"),
    11: Decimal("1.30656"),
    12: Decimal("3.912436"),
    13: Decimal("2.835087"),
    14: Decimal("0.193502"),
    15: Decimal("0.183611"),
}
lower = {1, 2, 8, 9, 10}
coef = {1: 3, 2: 1, 3: -2, 4: -1, 5: -1, 6: -1, 7: -1,
        8: 1, 9: 1, 10: 1, 11: -2, 12: -1, 13: -1, 14: -1, 15: -1}

for i in range(1, 16):
    if i in lower:
        assert raw[i] > printed[i], (i, raw[i], printed[i])
    else:
        assert raw[i] < printed[i], (i, raw[i], printed[i])

net_print = sum(Decimal(c) * printed[i] for i, c in coef.items())
net_raw = sum(Decimal(c) * raw[i] for i, c in coef.items())
assert net_print == Decimal("7.891266")
assert net_print / Decimal(4) == Decimal("1.9728165")
assert net_raw == Decimal("7.8912731482995908359")
assert net_raw / Decimal(4) == Decimal("1.972818287074897708975")

cushion = {}
for i in range(1, 16):
    cushion[i] = raw[i] - printed[i] if i in lower else printed[i] - raw[i]
assert min(cushion, key=cushion.get) == 14
assert cushion[14] == Decimal("0.0000000175339264231")

# Notebook numerical-procedure audit.
for marker in ("slwcon", "inumr", "eincr"):
    assert marker in nb
assert "AccuracyGoal" not in nb
assert "PrecisionGoal" not in nb
assert '"WorkingPrecision", "\\[Rule]", "8"' in nb
assert "cannot guarantee the accuracy of any results" in pkg

# G1: the notebook inserts the raw machine number into S11--S15, while the
# paper's safe directed statement is G1 < 6.06932.
g_raw = Decimal("6.069319445274914")
g_safe = Decimal("6.06932")
r = g_safe / g_raw - Decimal(1)
assert r > 0

# For nonnegative A,B and r>=0,
# min(A,(1+r)B) <= (1+r) min(A,B).  Thus the most elementary monotonicity
# repair scales any S11--S15 upper integral by at most g_safe/g_raw.
scaled = {i: raw[i] * (Decimal(1) + r) for i in range(11, 16)}
assert scaled[11] < printed[11]
assert scaled[12] < printed[12]
assert scaled[13] < printed[13]
assert scaled[15] < printed[15]
assert scaled[14] > printed[14]
residual14 = scaled[14] - printed[14]
assert residual14 == Decimal("1.51813276798280701605462696023711407792828311418372278079149548462125588618458886E-10")
threshold14 = printed[14] / (Decimal(1) + r)
shortfall14 = raw[14] - threshold14
assert shortfall14 > 0

# The local S14 termwise miss does not threaten the total printed coefficient.
ledger_s14_safe = dict(printed)
ledger_s14_safe[14] = scaled[14]
net_s14_safe = sum(Decimal(coef[i]) * ledger_s14_safe[i] for i in range(1, 16)) / Decimal(4)
assert net_s14_safe > Decimal("1.9728164999620466808")
assert net_s14_safe > Decimal("1.9728")

# Coarser diagnostic: scale the whole G1-dependent raw block S11--S15.
# This remains conditional on the raw base integral values.
ledger_g1_block = dict(printed)
for i in range(11, 16):
    ledger_g1_block[i] = scaled[i]
net_g1_block = sum(Decimal(coef[i]) * ledger_g1_block[i] for i in range(1, 16)) / Decimal(4)
assert net_g1_block > Decimal("1.9728172105644836931")
assert net_g1_block > Decimal("1.9728")

# On the S14/S15 well-factorable branch, the last Boolean inequality gives
# s>1.  The primary-source maximum distribution level theta<=19101/32000,
# together with all four ti >= 1/k1 and k1=11.49, gives the rational upper
# bound s <= theta_max*k1 - 4 < 3.  Hence the dimension-one linear sieve has
# the exact elementary form F(s)=2 e^gamma/s on this whole branch.
theta_max = Fraction(19101, 32000)
k1 = Fraction(1149, 100)
s_upper = theta_max * k1 - 4
assert s_upper == Fraction(9147049, 3200000)
assert Fraction(1) < s_upper < Fraction(3)

print("G848 exact numerical/source audit: PASS")
print(f"printed net = {net_print}; printed coefficient = {net_print/Decimal(4)}")
print(f"raw notebook net = {net_raw}; raw coefficient = {net_raw/Decimal(4)}")
print(f"printed coefficient margin over 1.9728 = {net_print/Decimal(4)-Decimal('1.9728')}")
print(f"raw coefficient margin over 1.9728 = {net_raw/Decimal(4)-Decimal('1.9728')}")
print(f"smallest directed rounding cushion: S14 = {cushion[14]}")
print(f"G1 raw->paper-safe relative increase = {r}")
print(f"coarse monotone repaired S14 - printed S14 upper bound = {residual14}")
print(f"raw S14 exceeds the crude-safe threshold by = {shortfall14}")
print(f"final coefficient if only S14 is enlarged to coarse G1-safe value = {net_s14_safe}")
print(f"conditional coefficient with whole G1 raw block scaled safely = {net_g1_block}")
print(f"S14/S15 well-branch sieve parameter upper bound = {s_upper} = {float(s_upper)} < 3")
print("No statement here certifies the NIntegrate values themselves; that is the remaining numerical gate.")
