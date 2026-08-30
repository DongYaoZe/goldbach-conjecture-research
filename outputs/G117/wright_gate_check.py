from fractions import Fraction

root = Fraction(1, 2)
case_i_short_at_root = Fraction(17, 28) - Fraction(33, 28) * root
case_ii_q_cap = Fraction(45, 89)
case_ii_root_slack = case_ii_q_cap - root
trunc_i_q_floor = Fraction(529, 630)
trunc_ii_q_floor = Fraction(83, 90)
trunc_iii_q_floor_delta0 = Fraction(55, 56)

assert case_i_short_at_root == Fraction(1, 56)
assert case_ii_root_slack == Fraction(1, 178)
assert Fraction(1, 100) < Fraction(1, 56)
assert Fraction(1, 100) < Fraction(7, 90)
assert trunc_i_q_floor > root
assert trunc_ii_q_floor > root
assert trunc_iii_q_floor_delta0 > root

print(f"case_i_short_at_root={case_i_short_at_root}={float(case_i_short_at_root):.12f}")
print(f"case_ii_q_cap={case_ii_q_cap}={float(case_ii_q_cap):.12f}")
print(f"case_ii_root_slack={case_ii_root_slack}={float(case_ii_root_slack):.12f}")
print(f"case_ii_short_cap={Fraction(7,90)}={float(Fraction(7,90)):.12f}")
print(f"trunc_i_q_floor={trunc_i_q_floor}={float(trunc_i_q_floor):.12f}")
print(f"trunc_ii_q_floor={trunc_ii_q_floor}={float(trunc_ii_q_floor):.12f}")
print(f"trunc_iii_q_floor_delta0={trunc_iii_q_floor_delta0}={float(trunc_iii_q_floor_delta0):.12f}")
print("status=PASS")
