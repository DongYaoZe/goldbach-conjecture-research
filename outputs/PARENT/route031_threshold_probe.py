from fractions import Fraction as F
v=F(1,1) # symbolic coefficient check below
# DFI fixed-(n1,n2,h) exponent e=95/96+47 nu/48; final adds 2nu, target 1+nu.
# Solve (-1/96)+(95/48)nu < 0.
print("DFI final threshold", F(1,190))
# BC q1,q2,h exponents. Final adds nu and target is 1+nu, so require e_BC<1.
print("BC1 final threshold", (F(1)-F(39,40))/F(9,5))
print("BC2 final threshold", (F(1)-F(15,16))/F(15,8))
# Wright final thresholds from G51 gaps g relative to direct q1q2h (1+nu); require g < -nu.
print("Wright t1", F(1,32))
print("Wright t2", F(1,30))
print("Wright t3", F(1,76))
print("Wright t4", F(1,66))
print("Wright t5", F(1,24))
print("Wright overall", F(1,76))
# Rough-tail log budget: five rough densities, two coefficient logs.
print("rough log exponent after two log weights", 5-2)
