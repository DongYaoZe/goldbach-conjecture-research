from fractions import Fraction as F
# q = x^(1/2+kappa), short S=x^nu, long M=x^(1-nu)
# Full ABL-normalized BC off-diagonal calculation after freezing s1,s2.
# Inner BC exponents include sparse q1,q2 norms and h norm.
k=F(0); nu=F(1,100)
e1_inner=F(39,40)+F(73,20)*k+F(9,5)*nu
e2_inner=F(15,16)+F(31,8)*k+F(15,8)*nu
# outer s1,s2 count x^(2nu), Poisson prefactor M/Q^2=x^(-nu-2k)
r1=e1_inner+nu-2*k
r2=e2_inner+nu-2*k
target=1+nu
g1=r1-target
g2=r2-target
print('nu=',nu,'kappa=',k)
print('BC inner 1=',e1_inner,'inner 2=',e2_inner)
print('full R1 exponent 1=',r1,'full R1 exponent 2=',r2,'target=',target)
print('full gaps=',g1,g2)
print('saving powers=',-g1,-g2)
print('threshold kappa=0 term1 nu <', F(1,72))
print('threshold kappa=0 term2 nu <', F(1,30))
# General full gap formulas:
print('general gap1 = -1/40 + (33/20) kappa + (9/5) nu')
print('general gap2 = -1/16 + (15/8) kappa + (15/8) nu')
# At nu=1/100 maximal fixed-power threshold on kappa from term 1
print('at nu=1/100: kappa term1 threshold=', F(7,1650))
print('at nu=1/100: kappa term2 threshold=', F(7,300))
# At kappa=.004=1/250, nu=.01
k=F(1,250); nu=F(1,100)
g1= -F(1,40)+F(33,20)*k+F(9,5)*nu
g2= -F(1,16)+F(15,8)*k+F(15,8)*nu
print('kappa=1/250, nu=1/100 gaps=',g1,g2,'savings=',-g1,-g2)
