from fractions import Fraction as F
nu=F(1,5); T=F(1,2)
assert T/2>nu
assert 2*nu+F(3,2)*T>1
ratio=F(1,2)-F(3,4)*T
assert ratio==F(1,8)
print("Q1 balanced prime exponent",T/2,"vs nu",nu)
print("Q2Q3 diagonal lhs",2*nu+F(3,2)*T,">1")
print("naive completion BP/trivial exponent gap at T=1/2",ratio)
print("gap positive iff T<2/3")
print("PASS")
