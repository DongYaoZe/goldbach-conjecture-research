from fractions import Fraction as F
# See j2_open_box_audit.txt. The interval checks and DoubleDivisor ceiling are exact rational arithmetic.
for e in [F(1,10000),F(1,1000)]:
    print(e, (F(1)-18*e)/(F(4)-18*e))
