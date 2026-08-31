from fractions import Fraction

# G698 exact exponent ledger for the strict-blind provisional.
eta = Fraction(1, 2)
beta = Fraction(5, 1)
rho = 5 * eta
gamma = Fraction(5, 2) * (1 + eta)
a = (1 - eta) / 1000
kappa = gamma - 200 * a
enlarged_exp = rho + a
margin = kappa - enlarged_exp

assert beta == 5
assert rho == Fraction(5, 2)
assert gamma == Fraction(15, 4)
assert a == Fraction(1, 2000)
assert kappa == Fraction(73, 20)
assert kappa - rho == Fraction(23, 20)
assert enlarged_exp == Fraction(5001, 2000)
assert margin == Fraction(2299, 2000)
assert 0 < rho < gamma < beta
assert rho + a < kappa

print('PASS: G698 exact exponent ledger')
print('beta =', beta)
print('rho =', rho)
print('gamma =', gamma)
print('a =', a)
print('kappa =', kappa)
print('enlarged conductor exponent rho+a =', enlarged_exp)
print('Landau-Page margin kappa-(rho+a) =', margin)
print('Thus R^{-kappa} log Q_plus = R^{-(2299/2000)} -> 0.')
print('For x=N, R=(log N)^(1/5), H_R=exp(R^rho)=exp((log N)^(1/2))=N^o(1).')
