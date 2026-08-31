from fractions import Fraction

# G627 exact logarithmic restoration bookkeeping.
# All exponents below are powers of L=log N.

# Shared FULL linear restoration transported from the hostile-certified Route275 implementation:
# Route125 lift +1, two global arithmetic dyad families +2.
# Equality-specific best hard-prime n reassembly, smooth/Abel, weighted material/frequency,
# bounded-shift and binding gcd restoration all cost 0 in the certified ledger.
B_linear = Fraction(1) + Fraction(2)
assert B_linear == 3

# G617's B_eq is an ENERGY-level overhead. Linear restoration is squared in the energy interface.
B_eq = 2 * B_linear
assert B_eq == 6

# Route275's C0=9/2 is NOT B_eq: it is a linear transition exponent mixing
# transition-only source/residual factors and a giant-prime density credit.
C0_transition = Fraction(9, 2)
assert C0_transition != B_eq
assert 2 * C0_transition != B_eq

# Full proportional zero-shift centering.
# Raw prescribed-J nonzero equality energy: L^(-2-2J).
# Fully restored energy: L^(-2-2J+B_eq).
# To beat the Route253 energy target L^(-2-2eta) for some eta>0,
# equivalently to obtain o(N/L) after the square root, require 2J>B_eq.
full_centered_ok = []
for J in range(1, 12):
    e_energy = -2 - 2 * J + B_eq
    e_linear = e_energy / 2
    ok = e_linear < -1
    assert ok == (2 * J > B_eq)
    full_centered_ok.append((J, e_energy, e_linear, ok))
assert min(J for J, _, _, ok in full_centered_ok if ok) == 4
assert dict((J, e_linear) for J, _, e_linear, _ in full_centered_ok)[3] == -1  # exact boundary
assert dict((J, e_linear) for J, _, e_linear, _ in full_centered_ok)[4] == -2

# Literal diagonal only.
# A surviving proportional D-face of size d has raw energy L^(-1-J-d).
# After restoration require J+d-1>B_eq.
def literal_linear_exponent(J, d):
    return Fraction(-1 - J - d + B_eq, 2)

for J in range(3, 12):
    # G617 proves generic prescribed J>=3 has d0=1.
    d0 = 1
    e = literal_linear_exponent(J, d0)
    assert (e < -1) == (J + d0 - 1 > B_eq)
assert min(J for J in range(3, 20) if literal_linear_exponent(J, 1) < -1) == 7
assert literal_linear_exponent(6, 1) == -1  # exact boundary
assert literal_linear_exponent(7, 1) == Fraction(-3, 2)

# Small J cannot beat the global restored threshold even if ratio-rigid.
# J=1: no off-diagonal zero shift, but nonzero energy is still insufficient globally.
assert dict((J, ok) for J, _, _, ok in full_centered_ok)[1] is False
# J=2: even the optimistic ratio-rigid/balanced case fails nonzero restoration.
assert dict((J, ok) for J, _, _, ok in full_centered_ok)[2] is False

# Fixed arithmetic-scale cell comparison: no +2 global dyad restoration.
B_eq_cell = 2 * Fraction(1)  # Route125 lift only
assert B_eq_cell == 2
cell_ok = []
for J in range(1, 8):
    e_linear = Fraction(-2 - 2 * J + B_eq_cell, 2)
    cell_ok.append((J, e_linear, e_linear < -1))
assert min(J for J, _, ok in cell_ok if ok) == 2
assert dict((J, e) for J, e, _ in cell_ok)[1] == -1  # Route276 prime residual borderline

# Exponent geometry behind generic d0=1 for J>=3:
# prescribed positive exponents alpha_j sum to 2h; hence some alpha_j <= 2h/J < h.
for J in range(3, 20):
    assert Fraction(2, J) < 1

print('CHECK=PASS')
print('B_linear_full=3')
print('B_eq_energy=6')
print('J_min_full_proportional_centering=4')
print('J_min_literal_diagonal_only_generic=7')
print('fixed_cell_B_eq=2; fixed_cell_J_min_full_centering=2')
print('boundary checks: full J=3 -> N/L; literal J=6,d0=1 -> N/L')
