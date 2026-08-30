import itertools
import math

# Source-level constants used in G139.
kappa1 = 1 / 11.49
kappa2 = 1 / 6.18
theta_runbo = 19101 / 32000
s_runbo = 3 * theta_runbo
runbo_D12 = 1.9728
runbo_certificate4 = 4 * runbo_D12

# Linear sieve functions in the source range needed here.
def lower_linear_f(s: float) -> float:
    if 0 < s <= 2:
        return 0.0
    if 2 < s <= 4:
        return 2 * math.exp(math.euler_gamma if hasattr(math, 'euler_gamma') else 0.5772156649015329) * math.log(s - 1) / s
    raise ValueError("probe only implements 0<s<=4")

# Exact normalized smooth-core coefficient B_alpha(a)/log N for an exponent tuple.
# alpha=N^(1/3), squarefree a=prod p_i, p_i=N^(u_i+o(1)).
# A divisor indexed by subset J is included iff sum_{j in J} u_j <= 1/3.
def normalized_B(exponents, eps=1e-12):
    total = 0.0
    n = len(exponents)
    included = []
    for mask in range(1, 1 << n):
        u = sum(exponents[i] for i in range(n) if mask & (1 << i))
        if u <= 1 / 3 + eps:
            parity = (mask.bit_count() % 2)
            mu = -1 if parity else 1
            total += mu * u
            included.append((tuple(i for i in range(n) if mask & (1 << i)), u, mu))
    return total, included

examples = [
    (0.20, 0.20),
    (0.12, 0.12, 0.12),
    (0.09, 0.09, 0.09, 0.09),
    (0.08, 0.08, 0.08, 0.08, 0.08),
]

print("SOURCE CONSTANTS")
print(f"kappa1=1/11.49={kappa1:.15f}")
print(f"kappa2=1/6.18={kappa2:.15f}")
print(f"theta_runbo=19101/32000={theta_runbo:.15f}")
print(f"s_runbo=3*theta={s_runbo:.15f}")
print(f"lower_linear_f(s_runbo)={lower_linear_f(s_runbo):.15f}")
print(f"Runbo D_1,2 lower constant={runbo_D12:.4f}")
gamma = math.euler_gamma if hasattr(math, 'euler_gamma') else 0.5772156649015329
print(f"Runbo 4D_1,2 certificate constant={runbo_certificate4:.4f}")
print(f"Route010 sharp reserve constant e^gamma={math.exp(gamma):.12f}")
print(f"MZA equal original/switched level threshold=0.267000000000")
print()

print("BOOLEAN SMOOTH-CORE EXAMPLES")
for exps in examples:
    b, inc = normalized_B(exps)
    print(f"u={exps}, sum={sum(exps):.3f}, B/logN={b:+.6f}, included_nonempty_subsets={len(inc)}")
print()

# Heuristic-only semiprime density calibration used already in G128.
# This is NOT a theorem; it is printed separately.
blind_heur = 2 * math.log(1 / (1 - kappa1))
full_heur = 2 * math.log(3 / 2)
print("HEURISTIC-ONLY DENSITY CALIBRATION")
print(f"blind derivative integral 2*log(1/(1-kappa1))={blind_heur:.12f}")
print(f"full u in (0,1/3) derivative integral 2*log(3/2)={full_heur:.12f}")
print()

# Parametric LP obstruction. Let x_B be the normalized nonnegative mass of a
# compact blind semiprime band p=N^u with u in [u0,u1] subset (0,kappa1).
# If the only legal source constraints are 0 <= x_B <= U_B, with no lower
# coupling to a positive derivative-sized state, the signed objective contains
# at most -u0*x_B on the C(N)N scale (up to lower-order singular-series terms).
# Thus the relaxation minimum is -u0*U_B. The Route010 target, divided by
# C(N)N, is O(1/(C(N) log N)); hence absent a positive cross-state coupling one
# would need U_B=O(1/(C(N) log N)), far below an ordinary sieve-size constant.
print("PARAMETRIC BLIND-DIRECTION LP")
for u0 in (0.02, 0.05, 0.08):
    assert u0 < kappa1
    print(f"band lower exponent u0={u0:.3f}: inf objective contribution = -{u0:.3f}*U_B on normalized C(N)N scale")
print("required for Route010 target on C(N)N scale: U_B must be O(1/(C(N)*log N)) absent a positive cross-state coupling")
