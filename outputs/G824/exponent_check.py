from fractions import Fraction as F

# Q-scale: H=Q^eta, 1/7 < eta < 1/6, P^2=QH.
# Write e~E=Q^rho, d~Q/E (small lift s=Q^o(1) is suppressed in power exponents).
# All displayed values are exponents of Q relative to the pre-H^{-1}
# critical benchmark Q^2 H, equivalently relative to Q^2 after restoring H^{-1}.


def bc_sharp_exponents(eta, rho=F(0)):
    """Primary BC proof-level bound before their final theorem symmetrization.

    For M>=N, BC proves (up to Q^eps and the harmless phase-size factor)
      ||a||||b||||nu|| * [
        A^1/2 M^1/2 N^3/8 + A^1/2 N^7/8
        + A^1/5 M^3/5 N^7/20 + A^7/20 M^3/10 N^13/20].
    With A=H, M=E*Q*H, N=Q/E and the physical 1/phi(e) weight
    grouped into the M-coefficient, the four restored relative exponents are below.
    """
    return {
        "BC1": -F(1, 8) + eta - F(7, 8) * rho,
        "BC2": -F(1, 8) + F(1, 2) * eta - F(15, 8) * rho,
        "BC3": -F(1, 20) + F(4, 5) * eta - F(3, 4) * rho,
        "BC4": -F(1, 20) + F(13, 20) * eta - F(27, 20) * rho,
    }


def bc_headline_exponents(eta, rho=F(0)):
    """Dominant branches from the published symmetric headline theorem.

    G823 used the first of these to obtain its BC-only frontier.
    """
    return {
        "HEAD1": -F(1, 20) + F(19, 20) * eta - F(3, 4) * rho,
        "HEAD2": -F(1, 8) + eta - F(7, 8) * rho,
    }


def rho_bc_sharp(eta):
    # BC3 is the dominant sharp branch throughout the M2 eta interval and rho>=0.
    return F(16, 15) * eta - F(1, 15)


def rho_bc_headline(eta):
    return F(19, 15) * eta - F(1, 15)


def bg_excess(eta, rho=F(0)):
    # Frozen G823 Bourgain--Garaev restored binding branch.
    return F(1, 2) * eta - F(3, 2) * rho


def bg_bc_crossover(eta):
    # Solve BC3 = BG.  Positive only near the lower M2 edge.
    return F(1, 15) - F(2, 5) * eta


def wright_fixed_R_exponents(eta, rho=F(0), sigma=F(0), restore="none"):
    """Wright I theorem-statement exponents for a literal factor d=R*n.

    R=Q^sigma is one fixed integer inside a theorem call.  The physical M-variable
    groups e*p1*p2 and its 1/phi(e) coefficient; n has length Q/(E R).
    Wright's conservative theorem statement uses A^{-1/20} in branch W3.

    restore='l1' adds the legal cost Q^sigma for summing a dyadic family of
    varying fixed factors R.  restore='sqrt' is only an explicitly optimistic,
    unproved comparison showing what a hypothetical cross-R square-root average
    would buy.
    """
    ex = {
        "W1": -F(1, 8) + eta - F(7, 8) * rho - F(5, 8) * sigma,
        "W2": -F(1, 8) + F(3, 4) * eta - F(11, 8) * rho - F(3, 4) * sigma,
        "W3": -F(1, 20) + F(21, 20) * eta - F(3, 4) * rho - F(3, 4) * sigma,
        "W4": -F(1, 20) + F(13, 20) * eta - F(27, 20) * rho - F(9, 10) * sigma,
        "W5": -F(1, 8) + F(1, 2) * eta - F(15, 8) * rho - F(9, 8) * sigma,
    }
    if restore == "l1":
        ex = {k: v + sigma for k, v in ex.items()}
    elif restore == "sqrt":
        ex = {k: v + F(1, 2) * sigma for k, v in ex.items()}
    elif restore != "none":
        raise ValueError(restore)
    return ex


def fmt(x):
    return f"{x} = {float(x):.9f}"


for eta in [F(1, 7), F(1, 6)]:
    print(f"eta: {fmt(eta)}")
    print("  sharp BC top shell E=1:")
    for k, v in bc_sharp_exponents(eta).items():
        print(f"    {k}: {fmt(v)}")
    rho = rho_bc_sharp(eta)
    print(f"  sharp BC deletion threshold rho*: {fmt(rho)}")
    print(f"  headline-BC threshold (G823 comparison): {fmt(rho_bc_headline(eta))}")
    print(f"  BG frontier rho=eta/3: {fmt(eta / 3)}")
    print(f"  BG/BC3 crossover rho: {fmt(bg_bc_crossover(eta))}")
    print(f"  BG top excess: {fmt(bg_excess(eta))}")
    delta = max(bc_sharp_exponents(eta).values())
    print(f"  sharp-BC top residual delta: {fmt(delta)}")
    print(f"  H exponent recovered relative to pointwise H-loss: {fmt(eta - delta)}")
    print("  Wright I d=R*n, E=1, after LEGAL L1 restoration: sigma slopes")
    b0 = wright_fixed_R_exponents(eta, sigma=F(0), restore="l1")
    b1 = wright_fixed_R_exponents(eta, sigma=F(1), restore="l1")
    for k in b0:
        print(f"    {k}: intercept {fmt(b0[k])}; sigma slope {fmt(b1[k]-b0[k])}")
    print()

# Exact endpoint assertions used in RESULT.md.
assert rho_bc_sharp(F(1, 7)) == F(3, 35)
assert rho_bc_sharp(F(1, 6)) == F(1, 9)
assert rho_bc_headline(F(1, 7)) == F(4, 35)
assert rho_bc_headline(F(1, 6)) == F(13, 90)
assert max(bc_sharp_exponents(F(1, 7)).values()) == F(9, 140)
assert max(bc_sharp_exponents(F(1, 6)).values()) == F(1, 12)
assert F(1, 7) - F(9, 140) == F(11, 140)
assert F(1, 6) - F(1, 12) == F(1, 12)
assert bg_bc_crossover(F(1, 7)) == F(1, 105)
assert bg_bc_crossover(F(1, 6)) == 0
# In the hard top shell, every potentially dominant Wright branch W1--W4
# gets no better as a varying R-family is restored legally by L1.
wr0 = wright_fixed_R_exponents(F(1, 7), restore="l1")
wr1 = wright_fixed_R_exponents(F(1, 7), sigma=F(1), restore="l1")
for k in ("W1", "W2", "W3", "W4"):
    assert wr1[k] - wr0[k] >= 0
# Wright's hypothesis M << n^2 becomes 3*rho+2*sigma+eta <= 1 at power scale.
# For the prime top shell, the only nontrivial factor choice R=d gives n=1 and fails.
print("PASS")
