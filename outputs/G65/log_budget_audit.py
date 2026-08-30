from fractions import Fraction

# P = x^(1/4), L = log P.
# a denotes a one-factor density rho = L^(-a) in the four-factor all-gap sector.
# The Route006 balanced-semiprime coefficient contributes one additional L.
# For a diagonal-sharp separated quadratic/Cauchy treatment:
#   ||C_pair||_2^2 >= P^2 rho^2
#   ||A_pair||_2^2 >= P^2 L^2 rho^2
#   # {q=pr} ~ P^2/L^2.
# Therefore the bare F4 Cauchy scale is P^4 rho^2 / L,
# and after the physical Route006 L it is P^4 rho^2.
# The target is o(P^4/L^2).

def report(a: Fraction) -> None:
    direct_physical_exp = Fraction(2) - 4*a   # P^4 L^(2-4a)
    quad_physical_exp = -2*a                  # P^4 L^(-2a)
    target_exp = Fraction(-2)
    missing = quad_physical_exp - target_exp  # positive means still too large by L^missing
    print(f"a={a} = {float(a):.6f}")
    print(f"  direct absolute physical exponent of L: {direct_physical_exp} = {float(direct_physical_exp):.6f}")
    print(f"  diagonal-sharp quadratic physical exponent: {quad_physical_exp} = {float(quad_physical_exp):.6f}")
    print(f"  target physical exponent: {target_exp}")
    print(f"  remaining logarithmic deficit: L^{missing} = L^{float(missing):.6f}")

print("Route037 current choice: rho = L^(-9/10)")
report(Fraction(9,10))
print()
print("General y=exp((log x)^eta): rho approximately L^(-(1-eta))")
for eta in [Fraction(1,10), Fraction(1,20), Fraction(1,100), Fraction(0)]:
    a = 1-eta
    print(f"eta={eta}")
    report(a)
    print()

print("Unsifted localized tau2 pair energies:")
print("  ||C||_2^2 ~ P^2 L; ||A||_2^2 ~ P^2 L^3")
print("  true-family-size separated Cauchy scale (bare F4): P^4")
print("  after Route006 L: P^4 L; target: o(P^4/L^2)")
print("  deficit relative to the target: L^3")
