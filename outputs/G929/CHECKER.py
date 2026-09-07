from fractions import Fraction as F
from math import sqrt

etas = [F(1,7), F(1,6)]
alphaK = (29 - 5*sqrt(33))/8
kappa = alphaK/20          # G826/G874 Korolev-Changa shell exponent
DeltaK = kappa/4           # G829/G875 active-shell exponent

print(f"alphaK={alphaK:.15f}")
print(f"kappa={kappa:.15f}")
print(f"DeltaK={DeltaK:.15f}")

for eta in etas:
    ef = float(eta)
    beta = (1+eta)/2
    bf = float(beta)

    # G873 whole-shell frontier D<Q^(1-eta/3), equivalently v>H^(1/3).
    d873 = 1-eta/3

    # Concrete G874/G826 clean coherent shell upper endpoint.
    d874 = (1-ef-DeltaK)/(1-kappa)

    # G875 source threshold X_KC.
    thetaKC = (2*bf/3)*(1+kappa)
    sigmaKC = DeltaK*thetaKC

    # Raw complementary/passive product family exponents:
    # v<=H^(1/3), m=tcwy<=H (or H*x^-DeltaK in source-legal range).
    fam_base = 4*ef/3
    fam_source_edge = fam_base-sigmaKC
    fam_top = fam_base-DeltaK

    print(
        "EDGE",
        f"eta={ef:.12f}",
        f"beta={bf:.12f}",
        f"G873_D_frontier={float(d873):.12f}",
        f"G874_clean_upper={d874:.12f}",
        f"gap873_minus874={float(d873)-d874:.12f}",
        f"thetaKC={thetaKC:.12f}",
        f"sigmaKC={sigmaKC:.12f}",
        f"family_base_exp={fam_base:.12f}",
        f"family_source_edge_exp={fam_source_edge:.12f}",
        f"family_top_exp={fam_top:.12f}",
    )

    # G874 concrete clean range is strictly swallowed by G873 whole-shell deletion.
    assert d874 < float(d873)
    assert 3*bf/4 < float(d873)  # G826 small shell also swallowed.

    # G875 source threshold is below the top x~Q face.
    assert thetaKC < 1

    # Literal clean top face x~Q is outside G789/G829 deletion by a fixed power.
    # G829 deletion at Gamma=1 would require 1-DeltaK <= 1-eta.
    assert ef > DeltaK

    # Conductor-square geometry.
    Jexp = 1-ef
    P2exp = 1+ef
    assert abs(Jexp + P2exp - 2) < 1e-14

    # Surviving raw complementary family is still polynomial, not polylogarithmic.
    assert fam_source_edge > 0
    assert fam_top > 0

# G873 marked-prime geometry: for v<=H^(1/4), P^+(v)<=v<=H/v^3 automatically.
for a_num in range(0, 26):
    a = a_num/100
    if a <= 0.25:
        assert a <= 1-3*a + 1e-15

# G789 and genuinely-new G829 deletion blocks are disjoint by definition.
for gamma_num in range(0, 21):
    gamma = gamma_num/20
    for theta_num in range(1, 21):
        theta = theta_num/20
        for eta in (1/7, 1/6):
            beta = (1+eta)/2
            thetaKC = (2*beta/3)*(1+kappa)
            Jexp = 1-eta
            old = gamma+theta <= Jexp
            new = (
                theta >= thetaKC
                and gamma+theta > Jexp
                and gamma+(1-DeltaK)*theta <= Jexp
            )
            assert not (old and new)

print("PASS G873 smooth-complement condition is automatic for v<=H^(1/4)")
print("PASS G789 / G829-new deletion blocks are disjoint")
print("PASS G873 strictly subsumes explicit clean G874/G826 shell range")
print("PASS literal v=1, full-active x~Q top face survives all three promoted deletions")
print("PASS JP^2=Q^2 conductor-square geometry")
print("PASS surviving raw complementary/passive family remains polynomial in H")
print("G929 CANONICAL SURVIVOR DIAGNOSTICS PASS")
