from fractions import Fraction
from math import log

# Exact exponent ledger for the H5 square-root slice alpha=1/2.
# This is corroboration only; the proofs are in TRACE.md/RESULT.md.

betas = [Fraction(10,19), Fraction(8,15), Fraction(6,11), Fraction(11,20), Fraction(3,5)]

for beta in betas:
    lower = beta - Fraction(1,2)           # Maynard small-divisor lower edge
    upper = Fraction(1,10)                 # Maynard small-divisor upper edge
    assert lower <= upper

    # Wright fixed-R binding term after the Route125 Poisson map.
    # Per fixed cofactor c=N^sigma:
    # E3 = 21 beta/20 + 9/20 - sigma/2.
    # Triangle restoring all c~N^sigma adds sigma.
    # Even an optimistic square-root family gain adds sigma/2 and leaves base below.
    wright_base = Fraction(21,20)*beta + Fraction(9,20)
    fixed_R_threshold = Fraction(21,10)*beta - Fraction(11,10)

    # Broad giant-prime/cofactor density limit as sigma0->0,
    # sigma1->beta-1/2: relative to all squarefree a~A.
    density_limit = log(0.5/(1-float(beta))) if beta < Fraction(1,1) else float('inf')

    print(
        f"beta={beta}={float(beta):.9f}  "
        f"Maynard sigma-window=({lower},{upper})  "
        f"Wright fixed-R needs sigma>{fixed_R_threshold}  "
        f"optimistic-restored base={wright_base}={float(wright_base):.9f}  "
        f"squarefree giant-cofactor density limit={density_limit:.9f}"
    )

# Strict H5 begins above 10/19.  The optimistic restored Wright exponent is already >1
# there because its wall is beta=11/21 < 10/19.
assert Fraction(10,19) > Fraction(11,21)
assert Fraction(21,20)*Fraction(10,19) + Fraction(9,20) == Fraction(381,380)
assert Fraction(381,380) > 1

# At beta=8/15, the exact Maynard window is (1/30,1/10).
beta = Fraction(8,15)
assert beta - Fraction(1,2) == Fraction(1,30)

# For a squarefree a=pc with exponent(c)=sigma < beta-1/2 and p=P+(a),
# divisors not containing p have exponent <=sigma, while divisors containing p
# have exponent >=1/2-sigma > 1-beta > 1/10 (because beta<3/5).
# Thus no divisor can land in the Maynard window.
for beta in [Fraction(8,15), Fraction(11,20), Fraction(59,100)]:
    sigma = (beta-Fraction(1,2))/2
    assert sigma < beta-Fraction(1,2)
    assert Fraction(1,2)-sigma > 1-beta
    assert 1-beta > Fraction(2,5) > Fraction(1,10)

print("ALL EXACT EXPONENT ASSERTIONS PASS")
