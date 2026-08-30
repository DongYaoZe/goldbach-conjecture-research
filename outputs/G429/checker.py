from fractions import Fraction as F

ONE=F(1)

def geom(beta):
    a=3*beta-F(3,2)
    mm=2-3*beta
    mp=4*beta-2
    b=F(3,2)-2*beta
    ell=2*beta-F(3,4)
    h=1-beta
    return a,mm,mp,b,ell,h

def cor26_dom(beta,x):
    e1=F(5,8)+F(3,4)*beta-x/F(4)
    e2=F(1,2)+F(3,4)*beta+x/F(4)
    return max(e1,e2)

def cor26_best(beta,x):
    return min(cor26_dom(beta,x),cor26_dom(beta,beta-x))

def l27_dom(beta,x):
    e1=F(1,2)+beta/F(2)+x/F(2)
    e2=F(5,8)+beta-x/F(2)
    return max(e1,e2)

def l27_best(beta,x):
    return min(l27_dom(beta,x),l27_dom(beta,beta-x))

# Exact benchmark, deliberately inside the full M1/M2 strip.
beta=F(23,40)
a,mm,mp,b,ell,h=geom(beta)
assert F(4,7)<beta<F(7,12)
assert F(9,16)<F(4,7)  # Route169 T0 wall ends before M1/M2 begin.
assert 0<a<mm<mp<b<ell<h<beta

# M2 balanced semiprime hostile cell.
tau1=tau2=beta/F(2)
rho=F(0)
assert mm<tau1<mp
assert tau1+tau2+rho==beta
m2_fs_delta=(7*beta-4)/8
assert m2_fs_delta==F(1,320)

m2={
    'FS_L24_current': m2_fs_delta,
    'Shparlinski_or_BG_fixed_modulus_restored': (2*beta-1)/4,
    'FS_L27': 3*(2*beta-1)/8,
    'Baker_Thm2': 9*(2*beta-1)/20,
    'FS_Thm33': (16*beta-7)/20,
    'BC_product_compression': (44*beta-23)/40,
}
assert m2['Shparlinski_or_BG_fixed_modulus_restored']==F(3,80)
assert m2['FS_L27']==F(9,160)
assert m2['Baker_Thm2']==F(27,400)
assert m2['FS_Thm33']==F(11,100)
assert m2['BC_product_compression']==F(23,400)
assert min(m2.values())==F(1,320)

# M1 exact hostile middle x tiny x tiny cell.
tau=beta/F(2)
rho=beta-tau
eps=(mm-a)/4
s1=a-eps
s2=rho-s1
assert eps==F(1,80)
assert tau==F(23,80)
assert s1==F(17,80)
assert s2==F(3,40)
assert mm<tau<mp
assert 0<s2<s1<a
assert s1+s2==rho

# Three possible two-block splits; all miss strict FS windows.
parts=[tau,s1,s2]
c26=[cor26_best(beta,x)-1 for x in parts]
l27=[l27_best(beta,x)-1 for x in parts]
assert c26==[F(1,320),F(1,320),F(3,80)]
assert l27==[F(9,160),F(3,160),F(3,80)]

m1={
    'FS_Cor26_or_Irving_k2_best_actual_split': min(c26),
    'Irving_k3_best_even_continuous_split': (30*beta-17)/36,
    'BG_general_modulus_best_continuous_split': (9*beta-5)/12,
    'FS_first_Cayley_branch': beta-F(9,16),
    'FS_L27_best_actual_split': min(l27),
    'FS_Cor25': (15*beta-8)/16,
    'BC_after_product_compression': (19*beta-10)/20,
    'Baker_Thm2_with_third_family_restored': 9*(2*beta-1)/20,
}
assert m1['FS_Cor26_or_Irving_k2_best_actual_split']==F(1,320)
assert m1['Irving_k3_best_even_continuous_split']==F(1,144)
assert m1['BG_general_modulus_best_continuous_split']==F(7,480)
assert m1['FS_first_Cayley_branch']==F(1,80)
assert m1['FS_L27_best_actual_split']==F(3,160)
assert m1['FS_Cor25']==F(5,128)
assert m1['BC_after_product_compression']==F(37,800)
assert m1['Baker_Thm2_with_third_family_restored']==F(27,400)
assert min(m1.values())==F(1,320)

# G419 short-frequency target at benchmark.
Qexp=F(1,2)
Hexp=beta-F(1,2)
Mexp=beta
assert Hexp==F(3,40)==s2
trivial_unnormalized=Qexp+Hexp+Mexp
sufficient_unnormalized=Qexp+Mexp
assert trivial_unnormalized==F(23,20)
assert sufficient_unnormalized==F(43,40)
assert trivial_unnormalized-sufficient_unnormalized==Hexp
energy_threshold=1+beta-s2
parseval1=1+beta
parseval2=F(1,2)+2*beta-s2
assert energy_threshold==F(3,2)
assert parseval1==parseval2==F(63,40)
assert parseval1-energy_threshold==F(3,40)==Hexp

# Route175 U1 collars are disjoint from M1/M2 middle scales at benchmark.
assert mp<b<ell<h<beta
assert (mm,mp)==(F(11,40),F(3,10))
assert (b,ell,h)==(F(7,20),F(2,5),F(17,40))

# Check the symbolic ordering throughout rational sample points in M1/M2 strip.
count=0
for den in range(50,251):
    for num in range(1,den):
        be=F(num,den)
        if not (F(4,7)<be<F(7,12)):
            continue
        aa,mn,mx,bb,ll,hh=geom(be)
        assert 0<aa<mn<mx<bb<ll<hh<be
        assert mn<be/2<mx
        assert (7*be-4)/8>0
        assert bb-mx==F(7,2)-6*be>0
        count+=1

print('G429 rational beta cells checked:',count)
print('benchmark beta = 23/40')
print('M2 cell: tau1=tau2=23/80, rho=0, current deficit=1/320')
print('M1 cell: tau=23/80, sigma1=17/80, sigma2=3/40')
print('M1 best current two-block deficit=1/320; BG continuous deficit=7/480')
print('M1 short-frequency missing factor H=T2=N^(3/40)')
print('Route169 wall 9/16 < 4/7, so T0 is live throughout M1/M2 strip')
print('Route175 U1 collars start above b=7/20; middle interval ends at 3/10')
print('ALL ASSERTIONS PASSED')
