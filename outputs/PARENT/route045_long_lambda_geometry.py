from fractions import Fraction
surv=[]
# grid step .005; a is Lambda exponent, b<=c<=d H exponents
step=Fraction(1,200)
for ia in range(25,101): # .125.. .5
    a=ia*step
    if a>=1: continue
    for ib in range(1,101):
      b=ib*step
      for ic in range(ib,101):
        c=ic*step
        d=Fraction(1)-a-b-c
        if d<c or d<=0: continue
        # mechanisms with zero-slack, leave endpoint as uncovered
        triple = a < Fraction(1,8)
        mainp = (a < Fraction(1,32)) or (Fraction(1,4)<a<Fraction(9,32))
        dd = a+b < Fraction(1,4)
        typeI = d > Fraction(1,2)
        if not (triple or mainp or dd or typeI):
            surv.append((a,b,c,d))
print('survivors',len(surv))
for t in surv[:40]: print(tuple(float(x) for x in t), tuple(str(x) for x in t))
# find near symmetric / widest candidate
for target in [(0.18,0.18,0.32,0.32),(0.2,0.2,0.3,0.3),(0.3,0.2,0.2,0.3),(0.32,0.18,0.18,0.32),(0.125,0.2917,0.2917,0.2916)]:
    best=min(surv,key=lambda t:sum((float(t[i])-target[i])**2 for i in range(4)))
    print('target',target,'best',tuple(float(x) for x in best))
