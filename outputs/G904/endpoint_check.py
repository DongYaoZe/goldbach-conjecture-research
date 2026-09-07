from decimal import Decimal, getcontext
getcontext().prec = 60
alo=Decimal('1.7510558011')
ahi=Decimal('1.7510558012')
wallL=Decimal(29)/Decimal(50)
wallrho=Decimal(21)/Decimal(50)
sup=Decimal(19)/Decimal(96)
Llo=Decimal(1)/ahi
Lhi=Decimal(1)/alo
rholo=Decimal(1)-Lhi
rhohi=Decimal(1)-Llo
marginL=wallL-Lhi
marginrho=rholo-wallrho
sig_hi=Decimal(2)*Lhi-Decimal(1)
s_width=sup-sig_hi
asafe=Decimal('1.752')
Lsafe=Decimal(1)/asafe
rhosafe=Decimal(1)-Lsafe
print('a* bracket:', alo, ahi)
print('L*=1/a* bracket:', Llo, Lhi)
print('rho_min*=1-1/a* bracket:', rholo, rhohi)
print('support L wall 29/50 =', wallL)
print('rigorous root L-wall margin >', marginL)
print('support rho wall 21/50 =', wallrho)
print('rigorous root rho-wall margin >', marginrho)
print('worst sigma(L*)=2L-1 <', sig_hi)
print('s upper 19/96 =', sup)
print('root s-corridor width >', s_width)
print('a=1.752: Lmax=',Lsafe,'rho_min=',rhosafe,'L margin=',wallL-Lsafe,'rho margin=',rhosafe-wallrho)
Dmax=(Decimal(75)/Decimal(19))*Decimal(3).ln()
weightmax=Decimal(1)/(wallrho*(Decimal(1)-Decimal('0.5')))
print('Delta crude bound=',Dmax)
print('rho weight crude bound=',weightmax)
print('correction-integrand crude bound=',Dmax*weightmax)
msafe=Decimal('0.0086151358569807952')
M=Dmax*weightmax
print('safe epsilon_rho ensuring loss < margin/4:', msafe/(Decimal(4)*M))
