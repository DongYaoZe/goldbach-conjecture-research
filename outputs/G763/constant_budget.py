from decimal import Decimal, getcontext

getcontext().prec = 50

# Rounded numerical constants printed in Li--Liu arXiv:2606.05224v2, Section 5.
g1 = Decimal('14.87710')
g2 = Decimal('9.11587')
g4 = Decimal('23.60636')
g5 = Decimal('19.51976')
g6 = Decimal('1.63357')
g7 = Decimal('3.79029')
g8 = Decimal('0.60962')
g9 = Decimal('5.27231')
g10 = Decimal('5.40996')
g11 = Decimal('0.10191')
g12 = Decimal('0.66821')

rho0 = Decimal('0.9')  # r <= q^rho; Proposition (1+1.9)

def ln(x: Decimal) -> Decimal:
    return x.ln()

def exp(x: Decimal) -> Decimal:
    return x.exp()

def tau(rho: Decimal) -> Decimal:
    return rho / (Decimal(1) + rho)

def g3(rho: Decimal) -> Decimal:
    # Li--Liu: g3 = 8 int_tau^(1/2) du/[u(1-u)] = 8 log((1-tau)/tau) = 8 log(1/rho)
    return Decimal(8) * ln(Decimal(1) / rho)

def normalized_four_D_constant(rho: Decimal, extra_gain: Decimal = Decimal(0)) -> Decimal:
    return (
        Decimal(3)*g1 + g2 - Decimal(4)*g3(rho) - g4 - g5 + g6 + g7
        - Decimal(2)*g8 - g9 - g10 - g11 - g12 + extra_gain
    )

base_margin = normalized_four_D_constant(rho0)
# The displayed source rounds the final margin to >= 0.00172.  Use that certified rounded
# margin for the conservative budget formula, and also report the direct arithmetic of the
# displayed rounded g_i constants.
certified_margin = Decimal('0.00172')

rho_fixed_threshold = rho0 * exp(-certified_margin / Decimal(32))
rho_1894 = Decimal('0.894')
required_gain_1894 = Decimal(32)*ln(rho0/rho_1894) - certified_margin
loss_1894 = Decimal(32)*ln(rho0/rho_1894)

print('SOURCE_ROUNDED_CONSTANT_ARITHMETIC')
print(f'g3(rho=0.9)={g3(rho0)}')
print(f'fourD_constant_from_printed_gi={base_margin}')
print(f'certified_source_margin={certified_margin}')
print()
print('FIXED_OTHER_CONSTANTS_EXPONENT_BUDGET')
print(f'rho_threshold={rho_fixed_threshold}')
print(f'a_threshold={Decimal(1)+rho_fixed_threshold}')
print(f'tau_threshold={tau(rho_fixed_threshold)}')
print(f'rho_improvement_from_0.9={rho0-rho_fixed_threshold}')
print()
print('SOURCE_REMARK_TARGET_A_1.894')
print(f'rho_target={rho_1894}')
print(f'tau_target={tau(rho_1894)}')
print(f'g3_target={g3(rho_1894)}')
print(f'g3_increment={g3(rho_1894)-g3(rho0)}')
print(f'fourD_penalty_increment={loss_1894}')
print(f'minimum_net_compensating_gain_for_positive_margin={required_gain_1894}')
print(f'compensation_to_current_margin_ratio={required_gain_1894/certified_margin}')
print()
print('GENERAL_FORMULA')
print('For net improvement J in all non-G3 normalized terms, keeping the same G3 kernel,')
print('positivity requires rho > 0.9*exp(-(0.00172+J)/32).')
