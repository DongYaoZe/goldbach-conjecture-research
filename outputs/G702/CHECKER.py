from pathlib import Path
from fractions import Fraction
import re

ROOT = Path(__file__).resolve().parents[2]
pt = (Path(__file__).resolve().parent / "sources" / "V4_PascadiThorner_LargeSieve.tex").read_text(encoding="utf-8")

# 1. The primary source literally has the genuinely two-moving proposition.
assert r"\label{prop:inequality-RS-covers}" in pt
assert r"\mS_1, \mS_2" in pt
assert r"\pi_1 \in \mS_1" in pt and r"\pi_2 \in \mS_2" in pt
assert r"\lambda^+_{\pi_1 \times \tilde\pi_1'}" in pt
assert r"\lambda^+_{\tilde\pi_2' \times \pi_2}" in pt

# 2. Route319 raw/target deficit exponent is exactly 1/2+2 delta.
# 6 - (11/2 - 2d) = 1/2 + 2d.
for d in [Fraction(1,100), Fraction(1,20), Fraction(1,10), Fraction(1,5)]:
    assert Fraction(6) - (Fraction(11,2) - 2*d) == Fraction(1,2) + 2*d

# 3. The clean unramified p^2 Hecke-product is not the GL4 tensor coefficient.
# Trivial central characters: lambda_pi(p^2)=a^2-1, lambda_sigma(p^2)=b^2-1.
# The GL4 tensor coefficient is a^2*b^2-a^2-b^2+2, one larger.
for a in range(-5,6):
    for b in range(-5,6):
        hecke_product = (a*a-1)*(b*b-1)
        gl4_tensor_p2 = a*a*b*b-a*a-b*b+2
        assert gl4_tensor_p2 - hecke_product == 1

# 4. PT idealized continuous gain envelope algebra.
# gain=min(mu/h, 1-4*kappa/h), continuous crossing at h=4*kappa+mu.
for mu in [Fraction(1,2), Fraction(1), Fraction(2), Fraction(5)]:
    for kap in [Fraction(1,2), Fraction(1), Fraction(3)]:
        h = 4*kap + mu
        g1 = mu/h
        g2 = 1 - 4*kap/h
        assert g1 == g2 == mu/(4*kap+mu)
        for d in [Fraction(0), Fraction(1,100), Fraction(1,20)]:
            if d < Fraction(1,4):
                lhs = mu/(4*kap+mu) > Fraction(1,2)+2*d
                rhs = mu > 4*kap*(1+4*d)/(1-4*d)
                assert lhs == rhs

# 5. Route344 width factors can be polynomially large, so they cannot be silently
# swallowed as logarithmic normalization before compensation is proved.
# Full conductor example: S is p^0 and d_chi=p^e, hence w_chi=p^e.
for p in [2,3,5,7]:
    for e in [2,4,8,10]:
        S_exp = 0
        dchi_exp = e
        g_exp = min(S_exp, dchi_exp)
        w_exp = dchi_exp-g_exp
        assert w_exp == e
        # sqrt(w) has exponent e/2 > 0.
        assert Fraction(w_exp,2) > 0

print("CHECK=PASS: PT two-moving proposition present; deficit algebra, p^2 mismatch, PT envelope, and Route344 width guardrail verified")
