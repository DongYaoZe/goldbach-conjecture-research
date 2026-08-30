from fractions import Fraction as F

# Strict interior M1 witness.
beta=F(349,600)
tau=F(13,40)
eps=F(1,1000)
a=3*beta-F(3,2)
mminus=2-3*beta
mplus=4*beta-2
b=F(3,2)-2*beta
sigma1=a-eps
sigma2=b-tau+eps
kappa=tau+sigma1-F(1,2)

assert F(4,7)<beta<F(7,12)
assert 0<a<mminus<mplus<b<beta
assert mminus<tau<mplus
assert 0<sigma1<=a and 0<sigma2<=a
assert tau+sigma1+sigma2==beta
assert 0<kappa<F(1,12)

# Vaughan Basic Mean Value normalized middle-term gaps.
# Printed x^(5/6)D term gives K*P^(-1/6).
# Vaughan notes x^(4/5)D is possible, giving K*P^(-1/5).
assert kappa-tau/F(6)==F(89,6000)>0
assert kappa-tau/F(5)==F(1,250)>0

# Formal hostile-top limiting gaps.
assert F(1,12)-F(1,3)/6==F(1,36)
assert F(1,12)-F(1,3)/5==F(1,60)

# Exact algebra behind the single-character danger threshold:
# X=QK, so X^2/(QX)=K.
Q=F(7,1); K=F(5,1); X=Q*K; d=F(3,1)
u=F(2,5); v=F(3,7)
ratio=(X*X/d*u*u*v*v)/(Q*X)
assert ratio==(K/d)*u*u*v*v

print('strict_witness_beta =', beta)
print('strict_witness_tau =', tau)
print('strict_witness_sigma1 =', sigma1)
print('strict_witness_sigma2 =', sigma2)
print('strict_witness_kappa =', kappa)
print('printed_Vaughan_excess =', kappa-tau/F(6))
print('improved_Vaughan_excess =', kappa-tau/F(5))
print('G513_EXACT_CHECKS=PASS')
