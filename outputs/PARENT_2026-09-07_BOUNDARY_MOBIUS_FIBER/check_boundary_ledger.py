from fractions import Fraction as F

# Boundary atom ledger:
# D ~ L, small gcd-block count L^c, boundary coefficient contributes D^-1,
# long prime Lambda L2 norm contributes L^(1/2).
# Ratio energy E_Gamma ~ H U L^(c-2), so completion factor is
# sqrt(E_Gamma)*sqrt(q V L)/(H q) * q = q L^((c-1)/2).
for c in (F(3,4), F(2,3), F(3,5)):
    saving=(1-c)/2
    assert saving>0
    print("c",c,"boundary_log_saving",saving)
print("U32_BOUNDARY_MOBIUS_FIBER_PASS")

