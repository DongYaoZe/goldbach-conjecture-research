from fractions import Fraction
from math import exp

RUNBO = 1.9728
THETA_BV = Fraction(1,2)
THETA_RUNBO = Fraction(19101,32000)

print(f'Runbo weighted P2 lower in S-normalization: {RUNBO/2:.12f} * S*N/logN')
print(f'Positive centered term after multiplying by S: {RUNBO/2:.12f} * S^2*N/logN')
for name, theta in [('BV', THETA_BV), ('Runbo-level optimistic grant', THETA_RUNBO)]:
    u0 = theta / 3
    u1 = Fraction(1,3)
    if u0 < u1:
        upper_const = Fraction(2,1)/theta
        debit = upper_const*(u1-u0)
        print(name)
        print(' theta =', float(theta))
        print(' high-slice u interval =', float(u0), 'to', float(u1))
        print(' tail upper coefficient =', float(upper_const), '* S*N/logN')
        print(' integrated debit =', float(debit), '* S*N ; exact', debit)
print('e^gamma = %.12f' % exp(0.5772156649015328606))
