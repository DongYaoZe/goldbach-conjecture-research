from math import log

alpha = 4/53
tau0 = 9/19
I_retained = log(tau0/(1-tau0)) - log(alpha/(1-alpha))
I_balanced = log((0.5/(1-0.5))/(tau0/(1-tau0)))
I_total = I_retained + I_balanced

# Average no-go test cell:
# p in [0.2X,0.3X], r in [X^0.1,X^0.4], rq in [X,1.1X].
# Prime Number Theorem predicts/proves asymptotically
# T(X) ~ 0.01 * integral_{0.1}^{0.4} du/[u(1-u)] * X^2/log^2 X.
I_cell = log((0.4/(1-0.4))/(0.1/(1-0.1)))
triple_constant = 0.01 * I_cell
# For even N in [1.2X,1.4X], mean C(N)=1 and
# sum N ~ ((1.4^2-1.2^2)/4) X^2 = 0.13 X^2.
base_constant = (1.4**2 - 1.2**2)/4
limsup_lower_constant = triple_constant/base_constant
threshold = 0.0004

print(f"alpha={alpha:.15f}")
print(f"tau0={tau0:.15f}")
print(f"retained_integral={I_retained:.15f}")
print(f"balanced_integral={I_balanced:.15f}")
print(f"total_integral={I_total:.15f}")
print(f"balanced_fraction={I_balanced/I_total:.15f}")
print(f"LiLiu_G3_upper_constant=8*log(10/9)={8*I_balanced:.15f}")
print(f"heuristic_retained_pair_constant=2*I_retained={2*I_retained:.15f}")
print(f"test_cell_integral={I_cell:.15f}")
print(f"test_cell_triple_constant={triple_constant:.15f}")
print(f"even_target_base_constant={base_constant:.15f}")
print(f"average_nogo_limsup_lower_constant={limsup_lower_constant:.15f}")
print(f"ratio_to_0.0004={limsup_lower_constant/threshold:.15f}")

# Exact local identity behind mean C(N)=1 over even N:
# (1 - 1/(p-1)^2) * (1 + 1/(p*(p-2))) == 1 for odd p.
for p in (3,5,7,11,101):
    lhs=(1-1/(p-1)**2)*(1+1/(p*(p-2)))
    print(f"mean_C_local_identity_p={p}: {lhs:.17f}")
