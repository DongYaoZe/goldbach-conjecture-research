from fractions import Fraction as F

# Independent G56 exponent audit.
# Q=x^(1/2+k), S=x^nu, M=x^(1-nu), H=Q^2/M=x^(nu+2k).

def bc(nu,k):
    q=F(1,2)+k
    h=nu+2*k
    u=nu+q  # m_BC,n_BC geometric exponent
    norm=q+h/F(2) # ||a_m||||b_n||||nu_h||: Q*H^(1/2)
    auv=h+2*u
    e1=norm+F(7,20)*auv+F(1,4)*u
    e2=norm+F(3,8)*auv+F(1,8)*(h+u)
    # restore S^2 and M/Q^2, compare with variance scale M*S^2=x*S
    variance1=e1+2*nu+(F(1)-nu)-2*q
    variance2=e2+2*nu+(F(1)-nu)-2*q
    target=F(1)+nu
    return e1,e2,variance1-target,variance2-target

for nu,k in [(F(1,100),F(0)),(F(1,100),F(7,1650)),(F(1,100),F(1,250)),(F(0),F(0))]:
    e1,e2,g1,g2=bc(nu,k)
    print('nu',nu,'k',k,'inner',e1,e2,'full gaps',g1,g2)

print('symbolic expected:')
print('g1=-1/40+(33/20)k+(9/5)nu')
print('g2=-1/16+(15/8)k+(15/8)nu')
print('term1 iff 66*k+72*nu < 1')
print('term2 iff k+nu < 1/30')
print('fixed-k nu envelope = min((1-66k)/72, 1/30-k), plus application nu<=1/100')

# Easy sectors, now with general kappa.
# Shared-prime pair count Q^(3/2); T_shared <= S^2(M Q^-1/2 + Q^1/2).
def easy(nu,k):
    q=F(1,2)+k
    M=F(1)-nu
    target=F(1)+nu
    diag=F(1)  # T_diag <= x polylogs
    shared1=M-q/F(2)+2*nu
    shared2=q/F(2)+2*nu
    cross=q+2*nu  # coprime hard-mean floor errors <= Q S^2
    mm=2*nu
    print('easy nu',nu,'k',k,'target',target)
    print(' diagonal gap',diag-target,'=> D/x ratio exponent',(diag-target)/2)
    print(' shared gaps',shared1-target,shared2-target,'=> D/x ratios',(shared1-target)/2,(shared2-target)/2)
    print(' coprime floor gaps',cross-target,mm-target)

for nu,k in [(F(1,100),F(0)),(F(1,100),F(7,1650)),(F(1,100),F(1,100))]:
    easy(nu,k)
