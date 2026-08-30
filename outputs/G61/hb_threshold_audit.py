from fractions import Fraction
from math import comb

K = 26

print('K =', K)
print('HB fixed constants: sum_j binom(K,j)=', 2**K-1)
print('worst dyadic coordinate count exponent =', 2*K)

# j=2 Maynard individual double-divisor threshold.
# q=x^(1/2+o(1)), residual m exponent <=2/K, X=x/m.
zero_rhs_j2 = Fraction(2,3)*(1-Fraction(2,K))
margin_j2 = zero_rhs_j2-Fraction(1,2)
print('j2 zero-epsilon q ceiling exponent =', zero_rhs_j2, float(zero_rhs_j2))
print('j2 margin over 1/2 =', margin_j2, float(margin_j2))
# General threshold K>8.
for k in range(2, 13):
    rhs=Fraction(2,3)*(1-Fraction(2,k))
    print('j2 K',k,'rhs',rhs,'works',rhs>Fraction(1,2))
# At K=9, (1-2/K)*eps < margin; exact eps threshold.
k=9
eps_threshold=(Fraction(2,3)*(1-Fraction(2,k))-Fraction(1,2))/(1-Fraction(2,k))
print('j2 K=9 theorem-epsilon threshold ignoring root o(1) =',eps_threshold,float(eps_threshold))

# j=3 Triple exact balanced root threshold M<x^(1/8-o(1)).
for k in range(20, 28):
    mu=Fraction(3,k)
    mar=Fraction(1,8)-mu
    print('j3 K',k,'residual exponent',mu,'margin to 1/8',mar,'works',mar>0)
print('K=25 margin',Fraction(1,8)-Fraction(3,25))
print('K=26 margin',Fraction(1,8)-Fraction(3,26))

# Pure-sector compressed coefficients A_{K,s}.
for s in range(1,9):
    A=sum(((-1)**(j-1))*comb(K,j)*comb(j-1,s-1) for j in range(s,K+1))
    print('compressed coefficient s=',s,'A=',A,'expected',(-1)**(s-1))

# Low-effective-factor classification: t positive-power m factors, u positive-power n factors.
print('\nLow-effective factor table r=t+u<=4:')
for r in range(1,5):
    for t in range(0,r+1):
        u=r-t
        if u==0:
            mech='impossible at K=26 if r<=4 (m-mass <=4/26<1)'
        elif u==1:
            max_m=Fraction(t,K)
            # Direct residue count summed over q and residual tuples: exponent <= 1/2 + max_m.
            mech=f'Type-I/direct; max residual exponent {max_m}, q+res={Fraction(1,2)+max_m}'
        elif u==2:
            max_m=Fraction(t,K)
            rhs=Fraction(2,3)*(1-max_m)
            mech=f'binary divisor; max residual {max_m}, q ceiling {rhs}'
        elif u==3:
            max_m=Fraction(t,K)
            mech=f'Triple; max residual {max_m}, margin {Fraction(1,8)-max_m}'
        else:
            mech='pure four-n sector: no positive-power m slots; requires separate four-factor analysis'
        print('r',r,'t',t,'u',u,':',mech)

# Zhang literal balanced semiprime modulus orientations.
print('\nZhang balanced-semiprime orientations:')
# separated Q1=Q2=1/4
print('separated exponent 7/4+12/4 =',Fraction(19,4),'vs 4 -> fail')
# bundled into Q2
print('bundle in Q2 exponent 12*(1/2)=',6,'vs 4 -> fail')
# bundled into Q1: size inequality passes, N interval at delta=0 is (1/2+eps,1/2-eps), empty.
print('bundle in Q1 size exponent 7/2 =',Fraction(7,2),'but N interval empty at root scale')
