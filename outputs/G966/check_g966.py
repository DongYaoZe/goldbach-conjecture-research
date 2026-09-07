from decimal import Decimal, getcontext

getcontext().prec = 80

gamma = Decimal('0.57721566490153286060651209008240243104215933593992')
G1_source_upper = Decimal('6.06932')
c_source = Decimal(2) / gamma.exp() * G1_source_upper
c_safe = Decimal('6.85')
a = Decimal('1.75')
K_safe = c_safe * (-(a - 1).ln())
margin = Decimal('1.9728') - K_safe
c_max = Decimal('1.9728') / (-(a - 1).ln())
G1_max = c_max * gamma.exp() / Decimal(2)

assert c_source < Decimal('6.816')
assert c_source < c_safe
assert K_safe < Decimal('1.9728')
assert margin > Decimal('0.00217')
assert G1_source_upper < G1_max

print('G966 CHECK PASS')
print('source_G1_upper', G1_source_upper)
print('source_local_coefficient', c_source)
print('sealed_safe_local_coefficient', c_safe)
print('a', a)
print('K_safe', K_safe)
print('margin_vs_1.9728', margin)
print('max_local_coefficient_at_a_1.75', c_max)
print('max_G1_at_a_1.75', G1_max)
