from decimal import Decimal, getcontext
from pathlib import Path

getcontext().prec = 70
D = Decimal

ROOT_LO = D('1.7510558011')
ROOT_HI = D('1.7510558012')
LI_CONST = D('1.9728')
WU_TABLE_BEST = D('0.015247971')  # Table 3, Psi_2(2.3), used in Prop. 4.4 implementation.


def tau(a):
    a = D(str(a))
    return (a - 1) / a


def psi_required_to_beat_bado_baseline(a):
    """At rho=tau(a), necessary local Psi saving for direct Wu Prop.4.4
    to beat even the uncorrected Bado local coefficient.
    Derived exactly as 1 - a(2-a)/2.
    """
    a = D(str(a))
    return D(1) - a * (D(2) - a) / D(2)


def direct_wu_to_bado_ratio_at_tau(a, psi):
    """Ratio of the differentiated direct-Wu coefficient to the classical
    Bado local coefficient at rho=tau(a).
    """
    a = D(str(a))
    psi = D(str(psi))
    q = a * (D(2) - a) / D(2)
    return (D(1) - psi) / q


def current_deficit_upper(a):
    """Rigorous upper bound K(a)-1.9728 using only G856 root_hi and
    -K'(x) <= -K0'(x) = 4(1+1/(x-1)) for x below the root.
    """
    a = D(str(a))
    assert a < ROOT_HI
    slope_upper = D(4) * (D(1) + D(1) / (a - D(1)))
    return slope_upper * (ROOT_HI - a)


def j_lower(a):
    """Elementary lower bound for J(a)=4 int_{1/2}^{1/a} dL/[L^2(1-L)].
    On this interval (<2/3), the integrand decreases, so use its value at L=1/a.
    Exact simplification: 2 a^2 (2-a)/(a-1).
    """
    a = D(str(a))
    return D(2) * a * a * (D(2) - a) / (a - D(1))


def uniform_h_sufficient(a):
    return current_deficit_upper(a) / j_lower(a)


# Primary-source presence checks.
src = Path(__file__).parent / 'sources' / 'wu_0709.3764.txt'
text = src.read_text(encoding='utf-8', errors='replace')
assert 'Proposition 4.4' in text
assert '0.015247971' in text
assert 'Chen’s double sieve' in text or "Chen's double sieve" in text

mza = Path(__file__).parent / 'sources' / 'matomaki_zuniga_2405.19063.txt'
mza_text = mza.read_text(encoding='utf-8', errors='replace')
assert '(A4)' in mza_text and '(A5)' in mza_text
assert 'switched problem' in mza_text

# Direct-Wu obstruction at and below 1.751.
req_1751 = psi_required_to_beat_bado_baseline('1.751')
assert req_1751 == D('0.7820005')
assert req_1751 > D('0.78')
assert req_1751 / WU_TABLE_BEST > D(51)
ratio_1751 = direct_wu_to_bado_ratio_at_tau('1.751', WU_TABLE_BEST)
assert ratio_1751 > D('4.5')

# Explicit strictly-below-1.751 successor targets.
for a in ['1.75099', '1.75095', '1.7509']:
    assert D(a) < D('1.751')
    assert j_lower(a) > D(2)

h_175099 = uniform_h_sufficient('1.75099')
h_17509 = uniform_h_sufficient('1.7509')
assert h_175099 < D('0.000302')
assert h_17509 < D('0.000715')

# Clean conditional theorem target: H_B >= 10^-3 uniformly implies a=1.7509.
a = D('1.7509')
deficit = current_deficit_upper(a)
saving = D('0.001') * j_lower(a)
margin = saving - deficit
assert margin > D('0.00058')

print('G900 CHECK PASS')
print('root_bracket', ROOT_LO, ROOT_HI)
print('tau_1.751', tau('1.751'))
print('direct_Wu_Psi_required_at_tau_1.751', req_1751)
print('Wu_Table3_best_explicit_Psi', WU_TABLE_BEST)
print('required/table_ratio', req_1751 / WU_TABLE_BEST)
print('direct_Wu_to_Bado_baseline_ratio_at_tau_1.751', ratio_1751)
print('a_1.75099_deficit_upper', current_deficit_upper('1.75099'))
print('a_1.75099_J_lower', j_lower('1.75099'))
print('a_1.75099_uniform_H_sufficient', h_175099)
print('a_1.7509_deficit_upper', deficit)
print('a_1.7509_J_lower', j_lower(a))
print('a_1.7509_uniform_H_sufficient', h_17509)
print('a_1.7509_margin_if_H=0.001', margin)
