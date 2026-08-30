from fractions import Fraction
from math import comb
from itertools import combinations

# G67 exact combinatorial + interval geometry audit.
for K in [1,2,5,9,26,40]:
    s=sum(((-1)**(j-1))*comb(K,j) for j in range(1,K+1))
    print(f"K={K}: all-unit HB binomial coefficient sum = {s}")
    assert s==1

# Relative-open box B on a+b1+b2+b3=1.
I=[(0.175,0.185),(0.175,0.185),(0.315,0.325),(0.315,0.325)]
print("\nProper-subset exponent ranges in B:")
for r in range(1,4):
    for J in combinations(range(4),r):
        lo=sum(I[i][0] for i in J); hi=sum(I[i][1] for i in J)
        print(J, f"({lo:.3f},{hi:.3f})")

# Concrete epsilon slack for source inequalities.
eps=1e-4
low=(eps,1/32-15*eps)
high=(1/4+eps,9/32-15*eps)
print(f"\nLichtman balanced-root windows at eps={eps}: low={low}, high={high}")
# All proper subset intervals remain disjoint from both windows.
for r in range(1,4):
    for J in combinations(range(4),r):
        lo=sum(I[i][0] for i in J); hi=sum(I[i][1] for i in J)
        assert hi <= low[0] or lo >= low[1]
        assert hi <= high[0] or lo >= high[1]

# Triple: with only 3 displayed independent unit slots, either whole Lambda macro
# or one outer H macro remains in residual. Thus residual exponent > .175.
print("Triple residual lower bound from macro pigeonhole: >0.175; source ceiling at root: <0.125 (plus log shrink).")
assert 0.175>0.125
# Binary divisor: display any 2 independent slots; largest possible two are the .32 slots.
print("Double-divisor residual lower bound: > 1-0.325-0.325 = 0.350; root ceiling ~0.250.")
assert 1-0.325-0.325>0.25
# Fundamental Type I individual-factor requirement is > root modulus exponent.
print("Largest individual macro exponent <0.325; root Type-I long-slot scale requires >0.5+eps.")
assert 0.325<0.5+eps
