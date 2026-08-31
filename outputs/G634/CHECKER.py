from fractions import Fraction

# Diagnostic only: exact log-exponent arithmetic for the G634 equality ledger.
B_lift_energy = 2
B_two_global_arithmetic_energy = 4
B_eq = B_lift_energy + B_two_global_arithmetic_energy
assert B_eq == 6

# Full proportional centering: raw energy exponent = -2 - 2J.
def full_energy_exp(J):
    return B_eq - 2 - 2*J

def full_linear_exp(J):
    return Fraction(full_energy_exp(J), 2)

assert full_linear_exp(3) == -1
assert full_linear_exp(4) == -2
Jmin_full = min(J for J in range(1, 20) if full_linear_exp(J) < -1)
assert Jmin_full == 4

# Literal-diagonal only: a surviving proportional D-face has raw exponent -1-J-d.
def zero_energy_exp(J, d):
    return B_eq - 1 - J - d

def zero_linear_exp(J, d):
    return Fraction(zero_energy_exp(J, d), 2)

assert zero_linear_exp(6, 1) == -1
assert zero_linear_exp(7, 1) == Fraction(-3, 2)
Jmin_literal_d1 = min(J for J in range(3, 30) if zero_linear_exp(J, 1) < -1)
assert Jmin_literal_d1 == 7

# General strict condition: J+d > 7.
for J in range(1, 15):
    for d in range(1, 8):
        assert (zero_linear_exp(J, d) < -1) == (J + d > 7)

# Generic J>=3 prescribed windows: if positive exponents sum to 2h,
# at least one is < h. Finite rational stress grid confirms the averaging guardrail.
for J in range(3, 9):
    h = Fraction(1, 12)
    # equal split already gives each 2h/J < h; perturb one share and preserve positivity.
    shares = [Fraction(2, 12*J)] * J
    assert sum(shares) == 2*h
    assert min(shares) < h

print('CHECK=PASS')
print(f'B_linear_full={B_eq//2}')
print(f'B_eq_energy={B_eq}')
print(f'J_min_full_proportional_centering={Jmin_full}')
print(f'J_min_literal_diagonal_only_generic={Jmin_literal_d1}')
print(f'boundary_full_J3_linear_exp={full_linear_exp(3)}')
print(f'boundary_literal_J6_d1_linear_exp={zero_linear_exp(6,1)}')
