from fractions import Fraction

eta=Fraction(1,100)
print('eta =', float(eta))
print('Route033 prime-side BC at kappa=0, nu=eta:')
g1=-Fraction(1,40)+Fraction(9,5)*eta
g2=-Fraction(1,16)+Fraction(15,8)*eta
print('  g1 =', float(g1), '=', g1, '; post-Cauchy power saving =', float(-g1/2), '=', -g1/2)
print('  g2 =', float(g2), '=', g2)
print('  semantic status: size PASS, side FAIL (p is complement-side, not HB prime-side)')

print('\nRunbo Li Thm 1.1 bilinear modulus geometry q1=u, q2=p:')
for pi in [Fraction(1,1000), Fraction(1,200), Fraction(1,100)]:
    theta=Fraction(1,2)
    ups=theta-pi
    c1=2*ups+pi
    c2=7*ups+12*pi
    theta_max=min((1+pi)/2,(4-5*pi)/7)
    print(f'  pi={float(pi):.4f}, u-exp={float(ups):.4f}: 2u+p={float(c1):.4f}<1, 7u+12p={float(c2):.4f}<4, theta_max={float(theta_max):.6f}')
print('  semantic status: modulus-size PASS for any fixed pi>0 up to .01 at root; theorem fixed residue a and no exact rough/squarefree quotient weight -> target FAIL')

print('\nMaynard III full weak prime theorem, orient q1=p, q2=u at root with pi=.01:')
pi=eta; ups=Fraction(49,100)
print('  q1 exponent',float(pi),'<=0.1 PASS; q2 exponent',float(ups),'<=0.4 FAIL')
print('  Main Type-II alone can take R~p and Q~u for selected HB blocks, but the full prime theorem does not cover all blocks in this factor geometry.')

print('\nWright current unbalanced-convolution short-side threshold at root (G87 audit):')
print('  eta=.01 < 1/56 =',float(Fraction(1,56)),'SIZE PASS; multiplicative-convolution side FAIL for reflected Lambda(N-puv).')
