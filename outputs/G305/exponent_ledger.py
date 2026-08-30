from fractions import Fraction as Q

# Exact rational audit of the fatal completed-Kloosterman terms in G305.
# alpha = log_N C (post-BV: alpha >= 1/2)
# beta  = log_N U
# delta is Pascadi's parameter, 0 <= delta <= 1/24.

def pascadi_term3(alpha, beta, delta, u_le_c=True):
    if u_le_c:
        # C * sqrt(CU) times C^((2-delta)/12) H^(-1/2), H=N^(alpha+beta-1)
        return Q(7,6)*alpha - delta*alpha/Q(12,1) + Q(1,2)
    # C*U times the same theorem factor
    return Q(2,3)*alpha + Q(1,2)*beta + Q(1,2) - delta*alpha/Q(12,1)

def mqw_term1(alpha, beta, u_le_c=True):
    if u_le_c:
        # C * sqrt(CU) times C^(1/6) H^(-1/2)
        return Q(7,6)*alpha + Q(1,2)
    # C*U times C^(1/6) H^(-1/2)
    return Q(2,3)*alpha + Q(1,2)*beta + Q(1,2)

alpha = Q(1,2)
beta = Q(1,2)
delta = Q(1,24)

print('Pascadi 7.8(i), U<=C, best post-BV corner:', pascadi_term3(alpha,beta,delta,True), float(pascadi_term3(alpha,beta,delta,True)))
print('Pascadi 7.8(i), U>=C, best post-BV corner:', pascadi_term3(alpha,beta,delta,False), float(pascadi_term3(alpha,beta,delta,False)))
print('MQW Thm 1.1, U<=C, best post-BV corner:', mqw_term1(alpha,beta,True), float(mqw_term1(alpha,beta,True)))
print('MQW Thm 1.1, U>=C, best post-BV corner:', mqw_term1(alpha,beta,False), float(mqw_term1(alpha,beta,False)))

assert pascadi_term3(alpha,beta,delta,True) > 1
assert pascadi_term3(alpha,beta,delta,False) > 1
assert mqw_term1(alpha,beta,True) > 1
assert mqw_term1(alpha,beta,False) > 1
print('All fatal terms are > 1 at the most favorable alpha=beta=1/2 corner; monotonicity gives the post-BV no-gain ledger stated in RESULT.md.')
