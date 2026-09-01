from fractions import Fraction
from math import log

alpha = Fraction(4, 53)
beta = Fraction(4, 33)
gamma = Fraction(3, 11)
one_third = Fraction(1, 3)
tau0 = Fraction(9, 19)  # epsilon -> 0 comparison endpoint


def F(x: float) -> float:
    return log(x / (1.0 - x))

cuts = [alpha, beta, gamma, one_third, tau0]
weights = [1, 2, 3, 4]

# Hardy--Littlewood comparison constants for the physical semiprime corridor.
unit_corridor = 2.0 * (F(float(tau0)) - F(float(alpha)))
weighted_4D = 2.0 * sum(
    w * (F(float(cuts[i + 1])) - F(float(cuts[i])))
    for i, w in enumerate(weights)
)
weighted_D_normalized = weighted_4D / 4.0

# Rigorous target-average no-go box:
# p in [X/2,3X/5], r in [X^(1/10),X^(1/5)],
# q in [X/(2r),3X/(5r)].
box_integral = F(0.2) - F(0.1)  # = log(9/4)
triple_sum_coeff = 0.1 * 0.1 * box_integral
normalized_weighted_coeff = triple_sum_coeff / 4.0
# even N lie in [X,6X/5]; mean C(N) over evens is 1, so
# sum 0.0004*C(N)*N/log^2 N has coefficient
# 0.0004 * (1/2) * int_1^(6/5) t dt.
target_sum_coeff = 0.0004 * 0.5 * (((6.0 / 5.0) ** 2 - 1.0) / 2.0)

print(f"alpha={float(alpha):.15f}")
print(f"beta={float(beta):.15f}")
print(f"gamma={float(gamma):.15f}")
print(f"tau0={float(tau0):.15f}")
print(f"unit corridor HL comparison constant={unit_corridor:.12f}")
print(f"four-base-weight aggregate HL comparison constant={weighted_4D:.12f}")
print(f"D-normalized weighted comparison constant={weighted_D_normalized:.12f}")
print(f"box integral log(9/4)={box_integral:.12f}")
print(f"unweighted selected triple-sum coefficient={triple_sum_coeff:.12f}")
print(f"divide-by-4 selected coefficient={normalized_weighted_coeff:.12f}")
print(f"summed 0.0004 target coefficient={target_sum_coeff:.12f}")
print(f"unweighted average-no-go ratio={triple_sum_coeff/target_sum_coeff:.6f}")
print(f"divide-by-4 average-no-go ratio={normalized_weighted_coeff/target_sum_coeff:.6f}")
