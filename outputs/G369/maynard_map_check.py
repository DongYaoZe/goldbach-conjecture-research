from fractions import Fraction as F

# G369 exact rational exponent guardrails.
# x is the macroscopic product-share scale, x=N0^{1+o(1)}.
# a = exponent of original modulus A; b = exponent of all-small u~M;
# s = exponent of one canonical balanced factor; delta=a-1/2.

def p51_ok(a,s,r):
    d=a-F(1,2)
    return (r >= 6*d and r <= F(1,10)-3*d
            and s > a-r+2*d and s < F(1,2)-3*d)

def p52_ok(a,s,r1,r2,r3):
    d=a-F(1,2)
    if r1+r2+r3 != a: return False
    return (r3 >= r2+6*d and r3 <= F(1,10)-3*d-F(3,5)*r2
            and s > max(r1+2*d, r2+r3+F(1,4)+F(13,2)*d)
            and s < F(1,2)-3*d-r2)

def p53_ok(a,s,r):
    d=a-F(1,2)
    return (12*a-5*r < 4 and s > 2*d+r and s < 1-r)

def p53_elim(a,s):
    return 22*a-5*s < 9 and 12*a+5*s < 9

# Formal selector-free witness beyond Route138 beta=3/5.
a=F(1,2); b=F(13,20); s=F(43,100)
assert F(1,3)*b <= b-s <= F(2,3)*b
assert F(1,3)*b <= s <= F(2,3)*b
assert p51_ok(a,s,F(2,25))                 # R=x^.08
assert p52_ok(a,s,F(21,50),F(0),F(2,25)) # q1=.42,q2=1,q3=.08
assert p53_ok(a,s,F(21,50))               # q1=x^.42
assert p53_elim(a,s)
print('selector-free formal witness: alpha=1/2 beta=13/20 sigma=43/100 passes Props 5.1,5.2,5.3')

# Prop 5.3 eliminated source inequalities.
# 12a-5rho<4; 2a-1+rho<s<1-rho iff:
# 22a-5s<9 and 12a+5s<9.
for ai in range(50,54):
    a0=F(ai,100)
    for si in range(20,71):
        s0=F(si,100)
        exists=False
        for ri in range(0,101):
            r0=F(ri,100)
            if 0<=r0<=a0 and p53_ok(a0,s0,r0):
                exists=True; break
        # Coarse grid implication only: every found witness must satisfy elimination.
        if exists:
            assert p53_elim(a0,s0)
print('Prop 5.3 elimination implication: PASS on rational grid')

# Modulus-swap: use all-small u=de itself as Maynard modulus of exponent beta>1/2.
# G356 only guarantees each of d,e lies in [beta/3, 2beta/3].
# Prop 5.1 demands R <= x^(1/10-3delta_u)=x^(8/5-3beta).
# For beta>1/2, beta/3 > 8/5-3beta (indeed threshold beta>12/25).
assert F(1,2) > F(12,25)
# Prop 5.3 demands 12 beta -5 rho <4. Best possible balanced rho is 2beta/3,
# so it would require (26/3)beta<4, i.e. beta<6/13<1/2.
assert F(6,13) < F(1,2)
# Prop 5.2 upper bound on q3 is at most x^(8/5-3beta), while any nontrivial
# balanced factor used as q3 is >=x^(beta/3), giving the same beta<12/25 contradiction.
# q3=1 is impossible for delta_u>0 because q3 >= q2*x^(6delta_u).
print('modulus-swap no-match thresholds: P5.1/P5.2 beta<12/25; P5.3 beta<6/13, all below 1/2')

# Prop 5.4: total original modulus exponent a. Optimize its allowed arbitrary-factor exponent t:
# t < min(r-4delta, (a-r)/2-2delta); optimum r=(5a-2)/3,
# max t=(4-7a)/3. Every canonical d/e has exponent >=beta/3.
# In H5 beta>a>=1/2, beta > 4-7a, so beta/3 exceeds the optimum allowed t.
def p54_tmax(a): return (4-7*a)/3
for ai in range(50,60):
    a0=F(ai,100)
    assert a0 >= 4-7*a0
print('Prop 5.4 H5 no-match: canonical d/e length >=beta/3 > (4-7alpha)/3, the optimized arbitrary-factor ceiling')

# Exact endpoint values at alpha=1/2.
assert p54_tmax(F(1,2)) == F(1,6)
print('alpha=1/2: P5.3 formal SW window 2/5<sigma<3/5; P5.4 arbitrary factor ceiling 1/6')

print('ALL EXACT RATIONAL CHECKS PASSED')
