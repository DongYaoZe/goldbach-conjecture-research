from fractions import Fraction

# Exact endpoint guardrail for the strict-M1 factor-size lemma.
beta_top = Fraction(7, 12)

# Using tau < 4 beta - 2 and epsilon > 0:
# log_N(P/K^2) = 4 - 6 beta - tau + 2 epsilon > 6 - 10 beta.
p_over_k2 = Fraction(6, 1) - 10 * beta_top

# log_N(T1/K^2) = 5/2 - 3 beta - 2 tau + epsilon
#                    > 13/2 - 11 beta.
t1_over_k2 = Fraction(13, 2) - 11 * beta_top

# Weaker one-dimensional margins used in the incidence argument.
p_over_k = Fraction(2, 1) - 3 * beta_top
t1_over_k = Fraction(5, 2) - 4 * beta_top

assert p_over_k2 == Fraction(1, 6)
assert t1_over_k2 == Fraction(1, 12)
assert p_over_k == Fraction(1, 4)
assert t1_over_k == Fraction(1, 6)

print(f"P/K^2 lower boundary exponent: {p_over_k2}")
print(f"T1/K^2 lower boundary exponent: {t1_over_k2}")
print(f"P/K lower boundary: {p_over_k} T1/K lower boundary: {t1_over_k}")
print("G563 strict-M1 factor-vs-K^2 exponent checks: PASS")
