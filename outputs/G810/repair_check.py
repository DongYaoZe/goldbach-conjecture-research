from decimal import Decimal, getcontext
getcontext().prec = 40
pos = Decimal('3')*Decimal('14.87710') + Decimal('9.11587') + Decimal('1.63357') + Decimal('3.79029')
neg = Decimal('4')*Decimal('0.84289') + Decimal('23.60636') + Decimal('19.51976') + Decimal('2')*Decimal('0.60962') + Decimal('5.27231') + Decimal('5.40996') + Decimal('0.10191') + Decimal('0.66821')
raw = pos-neg
safe4 = Decimal('4')*Decimal('0.0004')
headroom = raw-safe4
rho_budget = headroom/(Decimal('2')*Decimal('0.60962'))
print('positive ledger =', pos)
print('negative ledger =', neg)
print('raw 4D coefficient =', raw)
print('safe 4D coefficient for D>0.0004 =', safe4)
print('headroom =', headroom)
print('max isolated relative G8 inflation before spending all headroom =', rho_budget)
assert pos == Decimal('59.17103')
assert neg == Decimal('59.16931')
assert raw == Decimal('0.00172')
assert headroom == Decimal('0.00012')
