from fractions import Fraction as F

THETA=F(7,32)
NU=F(1,5)
C3=F(2)-THETA-NU

# Q2 trivial: a<1/5, c<3/10.
case_q2=NU+(F(1)-2*NU)/2
assert case_q2 == F(1,2)

# Q3 trivial: T < C3/5 + 4*NU/5.
case_q3=C3/F(5)+F(4,5)*NU
assert case_q3 == F(381,800) < F(1,2)

# Q1 trivial.  If T>=1/2 and b+2c<3/5, then c<1/10 and b>2/5,
# so 5b+2c>2, contradicting the MainProp bound 5b+2c<C3=253/160<2.
assert C3 == F(253,160) < F(2)

print('theta=',THETA,'nu=',NU)
print('Q2 trivial: T <',case_q2,'(strict, hence T<1/2)')
print('Q3 trivial: T <',case_q3,float(case_q3))
print('Q1 trivial: T>=1/2 forces 5b+2c>2 but MainProp requires <',C3)
print('PASS: every direct two-factor slot placement at nu=1/5 forces T<1/2')
