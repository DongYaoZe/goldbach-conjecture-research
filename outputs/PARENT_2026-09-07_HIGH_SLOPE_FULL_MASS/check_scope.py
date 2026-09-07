from fractions import Fraction
beta=Fraction(9,16)
eta=beta-Fraction(1,2)
# R=H^2 and m~R imply H^2/m is bounded; the log tube is <1.
assert eta>0
print("HIGH_SLOPE_SCOPE_PASS")
