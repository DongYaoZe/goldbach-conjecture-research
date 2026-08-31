from fractions import Fraction as F

wall = F(15, 8)

# Fixed-modulus critical savings, then naive restoration of ~P moduli.
fixed = {
    "Pascadi_special_composite": F(1, 12),
    "Blomer_Pascadi_all_moduli": F(1, 32),
    "Milicevic_Qin_Wu_all_moduli": F(1, 100),
    "KMS_prime": F(1, 64),
    "FKMS_trace_hypothetical_balanced": F(1, 224),
}
for name, delta in fixed.items():
    aggregate = F(2) - delta
    print(name, "aggregate=", aggregate, "excess_over_15/8=", aggregate-wall)

# Bettin--Chandee after the only direct clean compression of the I30 product inverse:
# inverse-variable product ~P, denominator-family ~P, frequency length 1.
bc_first = F(1) + F(7,10) + F(1,4)  # coefficient norms P, then bracket
bc_second = F(1) + F(3,4) + F(1,8)
print("BC compressed terms", bc_first, bc_second, "max", max(bc_first,bc_second))

# Wright fixed-factor theorem in the same compressed balanced geometry, with R=P^o(1):
# norms times (AMN)^1/2 contribute P^2; bracket savings are 1/8,1/8,1/20,1/20,1/8.
wright = [F(2)-F(1,8), F(2)-F(1,8), F(2)-F(1,20), F(2)-F(1,20), F(2)-F(1,8)]
print("Wright compressed terms", wright, "max", max(wright), "excess", max(wright)-wall)

# FKMS Type-II balanced fixed-prime saving from Theorem 1.3, if it were applicable.
def trace_delta(l):
    return F(l-7, 8*l*l)
best = max((trace_delta(l), l) for l in range(8, 200))
print("FKMS best hypothetical balanced delta", best)

# Necessary fixed-modulus pointwise saving if one restores ~P moduli trivially.
print("pointwise threshold delta >", F(1,8))

# Fixed kappa changes the alpha endpoint alpha < 1/(15/8-kappa).
for k in [F(1,1000), F(1,100), F(1,24), F(1,12)]:
    alpha = 1/(wall-k)
    print("kappa", k, "endpoint", alpha, float(alpha))
