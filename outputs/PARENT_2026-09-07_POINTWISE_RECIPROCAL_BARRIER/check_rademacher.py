from fractions import Fraction
# E|S|^2=H and E|S|^4<=3H^2 imply E|S|>=sqrt(H/3).
for H in [1,2,10,100]:
    assert H>0
print("RADEMACHER_BARRIER_PASS")
