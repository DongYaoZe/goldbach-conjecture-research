from __future__ import annotations

from fractions import Fraction as Q
from itertools import product
from pathlib import Path
import importlib.util
import mpmath as mp

iv = mp.iv
iv.dps = 80

# Independent G1021 third-only box, chosen before post-provisional comparison.
S0, S1 = Q(557, 5000), Q(14, 125)       # 0.1114 .. 0.1120
V0, V1 = Q(547, 5000), Q(11, 100)       # 0.1094 .. 0.1100
W0, W1 = Q(169, 2000), Q(17, 200)       # 0.0845 .. 0.0850
MU = Q(25, 128)
EPS = Q(1, 10_000_000_000)
SHRINK = 20 * EPS
A_TARGET = Q(175105467531, 100_000_000_000)  # 1.75105467531
TARGET = Q(1233, 625)                         # 1.9728


def theta(t: Q) -> Q:
    return min((1+t)/2, (Q(32)-34*t)/39, Q(57,64)-Q(3,2)*t)


def qiv(x: Q | int):
    x = Q(x)
    return iv.mpf(x.numerator) / x.denominator


def psi(x: Q, y: Q) -> Q:
    return x if x >= y else Q(0)


def source_w(t1: Q, t2: Q, t3: Q) -> Q:
    # Lichtman, alpha=1 and spectral exponent 7/32.
    a = (Q(66) - 34*t3) / 107
    b = Q(153,256) - Q(3,8)*t3
    c = Q(1) - 2*t2
    return psi(min(a,b,c), (Q(1)+t1)/2)


def h_iv(u):
    # f(u)/(2 e^gamma) on 2<u<=4.
    return iv.log(u-1)/u


def exact_geometry():
    assert S0 > V1 > W1
    assert V0 > W1
    assert S1 < MU
    assert V1 + W1 < MU
    assert S0 + V0 > MU

    # Fixed affine branch certificate on the whole rectangular box. Since each
    # listed source term is affine after these identities are fixed, extrema of
    # every pairwise difference occur at a box corner; the later corner scan is
    # therefore an exact whole-box proof, not a sampling heuristic.
    for s in (S0,S1):
        assert theta(s) == (1+s)/2
    for v in (V0,V1):
        assert theta(v) == (1+v)/2
    for v,w in product((V0,V1),(W0,W1)):
        assert theta(v+w) == (1+v+w)/2
    for s,v in product((S0,S1),(V0,V1)):
        assert theta(s+v) == Q(57,64)-Q(3,2)*(s+v)
    for s,w in product((S0,S1),(W0,W1)):
        assert theta(s+w) == Q(57,64)-Q(3,2)*(s+w)
    for s,v,w in product((S0,S1),(V0,V1),(W0,W1)):
        assert theta(s+v+w) == Q(57,64)-Q(3,2)*(s+v+w)
        # Both w-terms use their second affine branch and their psi gate is on.
        b1 = Q(153,256)-Q(3,8)*w
        b2 = Q(153,256)-Q(3,8)*v
        assert source_w(s,v,w) == b1
        assert source_w(s,w,v) == b2

    # The old two-exposed level really beats the one-exposed level on the whole box.
    two_gain = min(theta(s+v)-theta(s) for s,v in product((S0,S1),(V0,V1)))
    assert two_gain > 0

    # Complete eight-term Lichtman top-three formula: case (iii) wins.
    source_gap = None
    gate_margin = None
    third_gain = None
    for s,v,w in product((S0,S1),(V0,V1),(W0,W1)):
        terms = {
            'theta(s)': theta(s),
            'theta(v)': theta(v),
            'theta(s+v)': theta(s+v),
            'theta(s+v+w)': theta(s+v+w),
            'w(s,v,w)': source_w(s,v,w),
            'w(s,w,v)': source_w(s,w,v),
            'psi(theta(s+w),s+2v+w)': psi(theta(s+w), s+2*v+w),
            'psi(theta(v+w),2s+v+w)': psi(theta(v+w), 2*s+v+w),
        }
        winner = 'psi(theta(v+w),2s+v+w)'
        assert terms[winner] == theta(v+w)
        assert terms[winner] == max(terms.values())
        sg = terms[winner] - max(val for key,val in terms.items() if key != winner)
        source_gap = sg if source_gap is None else min(source_gap, sg)
        gm = theta(v+w) - SHRINK - (2*s+v+w)
        gate_margin = gm if gate_margin is None else min(gate_margin, gm)
        tg = (theta(v+w)-SHRINK) - (theta(s+v)-SHRINK)
        third_gain = tg if third_gain is None else min(third_gain, tg)

    assert source_gap > 0 and gate_margin > 0 and third_gain > 0

    # Old two-prime level covers every physical third q before we improve a subbox.
    old_all_q = min(theta(s+v)-SHRINK-(s+3*v) for s,v in product((S0,S1),(V0,V1)))
    assert old_all_q > 0

    # Lower-sieve arguments. We require a clean separated 2<u0<u1<4 strip.
    u0_vals, u1_vals = [], []
    for s,v,w in product((S0,S1),(V0,V1),(W0,W1)):
        t2 = theta(s+v)-SHRINK
        t3 = theta(v+w)-SHRINK
        u0_vals.append((t2-s-v-w)/w)
        u1_vals.append((t3-s-v-w)/w)
    u0_min,u0_max=min(u0_vals),max(u0_vals)
    u1_min,u1_max=min(u1_vals),max(u1_vals)
    assert Q(2) < u0_min < u0_max < u1_min < u1_max < Q(4)

    # Packet-freezing +1 terms are power-small.
    p_freeze = S1 + 2*V1
    q_freeze = S1 + V1 + 2*W1
    assert p_freeze < 1 and q_freeze < 1

    # Disjoint from frozen G960 retained core v <= MU-s.
    disjoint = V0 + S0 - MU
    assert disjoint > 0

    # Target support keeps the full G960 triangle and this third box.
    U = Q(1)/A_TARGET
    support_29 = Q(29,50)-U
    g960_outer = 2*U-Q(1)-Q(147,1280)
    g1021_outer = U-(Q(1)+S1)/2
    assert support_29 > 0 and g960_outer > 0 and g1021_outer > 0

    return {
        'two_gain': two_gain,
        'source_gap': source_gap,
        'gate_margin': gate_margin,
        'third_gain': third_gain,
        'old_all_q': old_all_q,
        'u0_min': u0_min, 'u0_max': u0_max,
        'u1_min': u1_min, 'u1_max': u1_max,
        'p_freeze': p_freeze, 'q_freeze': q_freeze,
        'disjoint': disjoint,
        'support_29': support_29,
        'g960_outer': g960_outer,
        'g1021_outer': g1021_outer,
    }


def third_saving():
    geo = exact_geometry()
    # h is increasing on 2<=u<=4; the analytic proof is recorded in RESULT.
    dh = h_iv(qiv(geo['u1_min'])) - h_iv(qiv(geo['u0_max']))
    assert float(dh.a) > 0

    # theta_*(s)=(1+s)/2-20eps on our s-strip.
    W_outer = iv.log((1+qiv(S0)-40*qiv(EPS))/(1-qiv(S0)+40*qiv(EPS)))
    I_s = iv.log(qiv(S1)/qiv(S0))
    I_v = iv.log(qiv(V1)/qiv(V0))
    I_w = 1/qiv(W0) - 1/qiv(W1)
    e3 = 4 * W_outer * dh * I_s * I_v * I_w
    assert float(e3.a) > 0
    return e3, dh, W_outer, geo


def load_module(path: Path, name: str):
    spec = importlib.util.spec_from_file_location(name, str(path))
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


def main():
    root = Path(__file__).resolve().parents[2]
    e3, dh, W_outer, geo = third_saving()

    # Frozen dependencies: independent Route417 interval engine and G960 two-core certificate.
    g896 = load_module(root/'outputs'/'G896'/'interval_taylor_certificate.py', 'g896_g1021')
    g960 = load_module(root/'outputs'/'G960'/'checker.py', 'g960_g1021')
    base = g896.evaluate(A_TARGET, 96)
    old_excess = base['diff']
    s2, area2 = g960.core_saving(10,10)

    combined = s2 + e3 - old_excess

    print('G1021_BOX=', S0,S1,V0,V1,W0,W1)
    for k,v in geo.items():
        print(k,'=',v,float(v))
    print('h(u1_min)-h(u0_max)=', dh)
    print('outer_weight=', W_outer)
    print('G1021_E3=', e3)
    print('G896_old_excess_at_target=', old_excess)
    print('G960_two_core=', s2)
    print('G960_area=', area2, float(area2))
    print('COMBINED_SAVING_MINUS_EXCESS=', combined)

    # Stronger than the requested target gate.
    assert float(e3.a) > 4.8e-8
    assert float(combined.a) > 0
    print('G1021_TARGET_1.75105467531=PASS')
    print('G1021_DIAGNOSTICS_PASSED')


if __name__ == '__main__':
    main()
