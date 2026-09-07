from decimal import Decimal, getcontext
from fractions import Fraction
getcontext().prec=80

C=Decimal('1.9728')
root_lo=Decimal('1.7510558011')
root_hi=Decimal('1.7510558012')
K752_lo=Decimal('1.96418486414285710125078651078618646384368391925585156053534360474228613298')
K752_hi=Decimal('1.96418486414301920473768272805640403503313464728822664797537259936548075906')
margin_lo=C-K752_hi
margin_hi=C-K752_lo
assert margin_lo > Decimal('0.00861513585698')
assert Decimal('0.0086') < margin_lo

# Maintained root obstruction targets.
for a in [Decimal('1.751'), Decimal('1.7509'), Decimal('1.7510548')]:
    assert a < root_lo

# Exact shape/rho coordinates.
def tau_frac(s):
    a=Fraction(s)
    return (a-1)/a
for s in ['1.751','1.7509','1.752']:
    t=tau_frac(s)
    print('TAU',s,f'{t.numerator}/{t.denominator}',float(t))
print('RHO_WIDTH_1.751_TO_1.752', float(tau_frac('1.752')-tau_frac('1.751')))
print('RHO_WIDTH_1.7509_TO_1.752', float(tau_frac('1.752')-tau_frac('1.7509')))

# Classical local-shell benchmark K0(a0)-K0(b), diagnostic only.
def D(s): return Decimal(s)
def K0(a): return Decimal(4)*(Decimal(2)-a-(a-Decimal(1)).ln())
for a0 in [D('1.751'),D('1.7509')]:
    b=D('1.752')
    shell=K0(a0)-K0(b)
    frac_exact=Decimal(1)-margin_lo/shell
    frac_safe=Decimal(1)-Decimal('0.0086')/shell
    print('CLASSICAL_SHELL',a0,'to',b,'=',shell)
    print('REQUIRED_REDUCTION_USING_CERTIFIED_CRITICAL_MARGIN',frac_exact)
    print('REQUIRED_REDUCTION_FOR_CLEAN_0.0086_TARGET',frac_safe)

# Finite diagnostic for the nested-row minimax algebra.
# For any decreasing positive K and t_j>=0, if cumulative mass on thresholds <=a0 is >=1,
# then sum t_j K(a_j)>=K(a0).  Test many deterministic grids with a monotone proxy K=2-a/10.
cases=0
a0=Decimal('1.751')
thresholds=[Decimal('1.73'),Decimal('1.74'),Decimal('1.75'),a0,Decimal('1.76'),Decimal('1.80')]
for m0 in range(1,8):
  for m1 in range(0,5):
    ts=[Decimal(m0)/7,Decimal(m1)/7,Decimal(0),Decimal(1)-Decimal(m0)/7+Decimal(1)/7,Decimal('0.2'),Decimal('0.1')]
    if any(t<0 for t in ts): continue
    mass=sum(t for a,t in zip(thresholds,ts) if a<=a0)
    if mass<1: continue
    def Kproxy(a): return Decimal(2)-a/Decimal(10)
    cost=sum(t*Kproxy(a) for a,t in zip(thresholds,ts))
    assert cost >= Kproxy(a0)
    cases+=1
print('MINIMAX_DIAGNOSTIC_CASES',cases)
print('CERTIFIED_K752_MARGIN_LO',margin_lo)
print('CERTIFIED_K752_MARGIN_HI',margin_hi)
print('G970_DIAGNOSTICS_PASS')
print('finite computations are diagnostic only')
