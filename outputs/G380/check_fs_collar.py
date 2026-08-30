from fractions import Fraction as F

# Q = N^(1/2), L=P=N^tau, M=R=N^(beta-tau).
# Exact exponents after summing FS Lemma 2.4 over q~Q via Lemma 2.3.

def exponents(beta, tau):
    rho = beta - tau
    # Lemma 2.4 second min branch:
    # Q^(5/4)L^(3/4)M^(1/2) + Q L^(3/4) M
    b2a = F(5,8) + F(3,4)*tau + F(1,2)*rho
    b2b = F(1,2) + F(3,4)*tau + rho
    # Lemma 2.4 third min branch / Cor. 2.6 orientation:
    # Q^(5/4)M^(3/4)L^(1/2) + Q M^(3/4) L
    b3a = F(5,8) + F(3,4)*rho + F(1,2)*tau
    b3b = F(1,2) + F(3,4)*rho + tau
    # First min branch expanded after Holder and Lemma 2.3.
    b1 = (
        F(9,16) + F(3,4)*beta,
        F(1,2) + F(3,4)*beta + F(1,4)*tau,
        F(1,2) + beta - F(1,4)*tau,
        F(7,16) + beta,
    )
    return (b2a,b2b),(b3a,b3b),b1

def windows(beta):
    I3=(3*beta-F(3,2), F(2,1)-3*beta)
    I2=(4*beta-F(2,1), F(3,2)-2*beta)
    return I3,I2

for beta in [F(10,19),F(13,24),F(4,7),F(7,12)-F(1,1200)]:
    I3,I2=windows(beta)
    print('beta=',beta,float(beta),'I3=',I3,tuple(map(float,I3)),'I2=',I2,tuple(map(float,I2)))
    assert I3[0] < I3[1]
    assert I2[0] < I2[1]

# Algebraic identities: each window is exactly equivalent to both exponents <1.
for bnum in range(601,700):
    beta=F(bnum,1200) # just above 1/2 up to <7/12
    if not (F(1,2)<beta<F(7,12)):
        continue
    I3,I2=windows(beta)
    for I,idx in [(I3,1),(I2,0)]:
        tau=(I[0]+I[1])/2
        B2,B3,B1=exponents(beta,tau)
        chosen=B3 if idx==1 else B2
        assert max(chosen)<1,(beta,tau,chosen)
        # Structural L,M<=Q and p|r correction margin.
        assert tau<F(1,2)
        assert beta-tau<F(1,2)
        assert tau>beta-F(1,2)

# First branch never extends beyond the union of the two candidate windows.
for bnum in range(601,700):
    beta=F(bnum,1200)
    if not (F(1,2)<beta<F(7,12)):
        continue
    for tnum in range(1,600):
        tau=F(tnum,1200)
        B2,B3,B1=exponents(beta,tau)
        first_ok=max(B1)<1
        I3,I2=windows(beta)
        union_ok=(I3[0]<tau<I3[1]) or (I2[0]<tau<I2[1])
        if first_ok:
            assert union_ok,(beta,tau,B1,I3,I2)

# Example beyond the old 13/24 component endpoint.
beta=F(23,40) # 0.575, < 7/12 but > 13/24
for tau in [F(19,80),F(13,40)]:
    B2,B3,B1=exponents(beta,tau)
    print('witness beta,tau=',beta,tau,'branch2=',B2,'branch3=',B3)
print('PASS exact FS collar exponent algebra')
