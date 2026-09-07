from fractions import Fraction as Q
from decimal import Decimal, getcontext

# Dependency-free diagnostics for G969.
getcontext().prec = 80

rho_c = Q(21, 50)
a_support = Q(50, 29)
assert (a_support - 1) / a_support == rho_c

# Antiderivative of 4/[rho(1-rho)^2].
def A(r: Decimal) -> Decimal:
    one = Decimal(1)
    return Decimal(4) * ((r / (one-r)).ln() + one/(one-r))

rhoD = Decimal(21) / Decimal(50)
target = Decimal('1.9728')

def core_coeff(a_text: str) -> Decimal:
    a = Decimal(a_text)
    tau = (a-Decimal(1))/a
    if tau >= rhoD:
        return Decimal(0)
    return A(rhoD) - A(tau)

lo = '1.5345306833081'
hi = '1.5345306833082'
flo = core_coeff(lo) - target
fhi = core_coeff(hi) - target
assert flo > 0 and fhi < 0

# Exact source-budget diagnostic inherited from the current repaired action class.
theta_max = Q(153,256)
s_linear = theta_max / 3
rho_linear = (1-s_linear)/2
a_linear = 1/(1-rho_linear)
assert s_linear == Q(51,256)
assert rho_linear == Q(205,512)
assert a_linear == Q(512,307)

# Promotion-grade and audit-pending upper endpoints recorded in frozen inputs.
a_cert_hi = Decimal('1.7510558012')
a_g898_hi = Decimal('1.7510557132')
assert Decimal(hi) < a_g898_hi < a_cert_hi

# Finite toy check of the sign-aware interval action X0=X1-X2.
# Tighter source intervals must give a tighter parent interval.
L1,U1,L2,U2 = Q(3),Q(8),Q(1),Q(4)
L0,U0 = L1-U2, U1-L2
L1b,U1b,L2b,U2b = Q(4),Q(7),Q(2),Q(3)
L0b,U0b = L1b-U2b, U1b-L2b
assert L0b >= L0 and U0b <= U0

print('rho_core =', rho_c, float(rho_c))
print('support a =', a_support, float(a_support))
print('core root lower test =', lo, 'difference=', flo)
print('core root upper test =', hi, 'difference=', fhi)
print('linear-level diagnostic theta_max =', theta_max, float(theta_max))
print('s=theta/3 =', s_linear, float(s_linear))
print('formal same-geometry a =', a_linear, float(a_linear))
print('strict certified Bellman bracket:')
print(lo, '< a_Bellman <', a_cert_hi)
print('audit-pending G898 upper if admitted:', a_g898_hi)
print('toy sign-aware Bellman tightening:', (L0,U0), '->', (L0b,U0b))
print('G969 CHECKER PASS')
