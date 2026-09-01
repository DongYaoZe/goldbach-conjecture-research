from decimal import Decimal

pos = 3*Decimal('14.87710') + Decimal('9.11587') + Decimal('1.63357') + Decimal('3.79029')
neg = (4*Decimal('0.84289') + Decimal('23.60636') + Decimal('19.51976')
       + 2*Decimal('0.60962') + Decimal('5.27231') + Decimal('5.40996')
       + Decimal('0.10191') + Decimal('0.66821'))
net = pos-neg
print(f'positive={pos}')
print(f'negative={neg}')
print(f'net_4D={net}')
print(f'net_D={net/Decimal(4)}')
assert pos == Decimal('59.17103')
assert neg == Decimal('59.16931')
assert net == Decimal('0.00172')
assert net/Decimal(4) == Decimal('0.00043')
print('LEDGER_CHECK=PASS')
