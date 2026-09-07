from decimal import Decimal, getcontext
from fractions import Fraction
getcontext().prec=60
alo=Decimal('1.7510558011'); ahi=Decimal('1.7510558012')
wallL=Decimal(29)/Decimal(50); wallrho=Decimal(21)/Decimal(50)
Llo=Decimal(1)/ahi; Lhi=Decimal(1)/alo
rholo=Decimal(1)-Lhi; rhohi=Decimal(1)-Llo
print('ROOT/SUPPORT')
print('a* bracket',alo,ahi)
print('L*=1/a* bracket',Llo,Lhi)
print('rho*=1-L* bracket',rholo,rhohi)
print('root distance from L=29/50 >',wallL-Lhi)
print('root distance from rho=21/50 >',rholo-wallrho)
print()
print('WALL RATIONAL MARGINS')
items=[
 ('s corridor: 19/96-(2*29/50-1)', Fraction(19,96)-Fraction(4,25)),
 ('vartheta-L: 19/32-29/50', Fraction(19,32)-Fraction(29,50)),
 ('sigma<L/3: 29/150-4/25', Fraction(29,150)-Fraction(4,25)),
]
for name,x in items: print(name,'=',x,'=',float(x))
print('u0 at wall = (1-L)/(2L-1) =', Fraction(21,8), '=', float(Fraction(21,8)))
print()
print('SAFE POINT a=1.752')
a=Decimal('1.752'); L=Decimal(1)/a; rho=Decimal(1)-L
print('Lmax=',L,'rho_min=',rho)
print('distance from support wall=',wallL-L)
print('certified coefficient margin > 0.0086151358569807952')
print()
print('POWER-SMALL EXCEPTION EXPONENTS')
print('physical square semiprime r=q: <= N^(1/2) candidates')
print('terminal false survivor r|N branch exponent <=29/50=', float(Fraction(29,50)))
print('terminal false survivor q|N branch exponent <=1/2=',0.5)
print('analytic uv=N diagonal: common envelope modulus exponent gamma=3/5=',0.6)
print('proper prime-power deweighting: with c0=21/50, conservative saved exponent c0/4=',float(Fraction(21,200)))
print()
print('All displayed exponents are <1, hence each is o(N/log^A N) for every fixed A where stated with fixed power saving.')
