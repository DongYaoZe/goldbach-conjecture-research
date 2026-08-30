from fractions import Fraction

# Route125: A=X^alpha, M=X^beta, H=AM/X=X^(alpha+beta-1).
# The original Poisson prefactor is 1/H.  We suppress X^eps and logarithms.


def std_bc(alpha, beta):
    s = alpha + beta
    mx = max(alpha, beta)
    return (
        Fraction(7,10)*s + Fraction(1,4)*mx + Fraction(3,20),
        Fraction(7,8)*s + Fraction(1,8)*mx,
    )


def wright_direct(alpha, beta):
    # Wright Thm BCimprovement at R=1, direct map:
    # M_w=M, N_w=A, A_w=H.
    eta = alpha + beta - 1
    s = alpha + beta
    return (
        s - alpha/Fraction(8,1),
        s + alpha/Fraction(8,1) - beta/Fraction(4,1),
        s + beta/Fraction(10,1) - eta/Fraction(20,1) - 3*alpha/Fraction(20,1),
        s + 3*alpha/Fraction(20,1) - 3*eta/Fraction(20,1) - beta/Fraction(5,1),
        s + 3*alpha/Fraction(8,1) - beta/Fraction(2,1),
    )


def wright_recip(alpha, beta):
    # After reciprocity, inverse and denominator lengths swap:
    # M_w=A, N_w=M, A_w=H.
    eta = alpha + beta - 1
    s = alpha + beta
    return (
        s - beta/Fraction(8,1),
        s + beta/Fraction(8,1) - alpha/Fraction(4,1),
        s + alpha/Fraction(10,1) - eta/Fraction(20,1) - 3*beta/Fraction(20,1),
        s + 3*beta/Fraction(20,1) - 3*eta/Fraction(20,1) - alpha/Fraction(5,1),
        s + 3*beta/Fraction(8,1) - alpha/Fraction(2,1),
    )


def mqw_completion_bracket(alpha, beta):
    # Complete the long inverse variable modulo c=A and apply
    # Milicevic-Qin-Wu Thm 1.1 with M_K=H, N_K=c=A, q=c.
    eta = alpha + beta - 1
    return (
        -eta/Fraction(2,1) + alpha/Fraction(6,1),
        -3*eta/Fraction(25,1) - alpha/Fraction(10,1),
        -3*eta/Fraction(16,1) - alpha/Fraction(64,1),
    )


def all_lt_one(vals):
    return max(vals) < 1


alpha = Fraction(1,2)
route125_endpoint = Fraction(10,19)
print(f"alpha = {alpha}")
print(f"Route125 standard-BC endpoint beta < {route125_endpoint} = {float(route125_endpoint):.12f}")

# Exact thresholds at alpha=1/2 for each family of inequalities.
# Standard BC E1 is binding in beta >= alpha.
std_threshold = Fraction(10,19)
wright_direct_thresholds = [
    Fraction(9,16), Fraction(7,12), Fraction(11,21), Fraction(7,13), Fraction(5,8)
]
wright_recip_thresholds = [
    Fraction(4,7), Fraction(5,9), Fraction(17,32), Fraction(21,40), Fraction(6,11)
]
print("Wright R=1 direct beta thresholds:", ", ".join(f"{x}={float(x):.9f}" for x in wright_direct_thresholds))
print("  binding:", min(wright_direct_thresholds), float(min(wright_direct_thresholds)))
print("Wright R=1 reciprocal beta thresholds:", ", ".join(f"{x}={float(x):.9f}" for x in wright_recip_thresholds))
print("  binding:", min(wright_recip_thresholds), float(min(wright_recip_thresholds)))

# MQW theorem applicability after full completion includes H <= A^(1/4), i.e.
# beta-alpha? at alpha=1/2: beta <= 5/8. Its first bracket term is
# H^(-1/2) A^(1/6), which is non-decaying until beta > 2/3.
# Therefore the applicability range and the range where that term saves are disjoint.
mqw_app_max_beta = Fraction(5,8)
mqw_term1_saves_after = Fraction(2,3)
print(f"MQW completed-map applicability (alpha=1/2): beta <= {mqw_app_max_beta}={float(mqw_app_max_beta):.9f}")
print(f"MQW first bracket term decays only for beta > {mqw_term1_saves_after}={float(mqw_term1_saves_after):.9f}")
print("MQW compatible saving interval is empty:", mqw_app_max_beta <= mqw_term1_saves_after)

# Pascadi 2026 incomplete Kloosterman Cor. 5.14: exact sign-preserving map can put
# r=m, s=a, n=K h, c=d=1, but with only the arbitrary-sequence baseline Y=1.
# Then N_P=RS and I^2 is dominated by R^2 S^2, while
# ||w A_N||_2 ~ (RS H)^(1/2). After the original 1/H prefactor,
# exponent is alpha+beta+1/2, always >1 in the macroscopic Route125 zone.
print("Pascadi incomplete/Y=1 normalized exponent = alpha+beta+1/2")
print("  at beta=10/19:", float(alpha + route125_endpoint + Fraction(1,2)))

# Grid sanity: no Wright R=1 orientation gives a new beta point immediately above 10/19.
for num in range(1000, 1201):
    beta = Fraction(num, 1900)  # spans ~.5263 to .6316
    if beta <= route125_endpoint:
        continue
    if all_lt_one(wright_direct(alpha, beta)) or all_lt_one(wright_recip(alpha, beta)):
        raise AssertionError(("unexpected Wright extension", beta, wright_direct(alpha,beta), wright_recip(alpha,beta)))
print("PASS: no Wright R=1 extension above beta=10/19 at alpha=1/2 on scanned rational grid.")

# Spot-check exact formulas at the old boundary.
b = route125_endpoint
print("standard BC exponents at beta=10/19:", std_bc(alpha,b))
print("Wright direct exponents at beta=10/19:", wright_direct(alpha,b))
print("Wright reciprocal exponents at beta=10/19:", wright_recip(alpha,b))
print("MQW bracket exponents at beta=10/19:", mqw_completion_bracket(alpha,b))
