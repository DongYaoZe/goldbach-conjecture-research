from fractions import Fraction

def preabl(nu):
    # High balanced assignment Q=x^1/4,R=1,S=x^1/4 in Lichtman/G59 notation.
    B=nu
    C=nu+Fraction(1,4)
    Z=Fraction(1,2)
    F=nu-Fraction(1,4)
    H=nu-Fraction(1,4)
    Y=2*nu-Fraction(1,4)
    MK=Fraction(1,4)
    # Pascadi factor-sensitive theorem, optimistic d=f=x^1/4, order M=max(Y,MK),N=min.
    M=max(Y,MK); N=min(Y,MK); d=f=Fraction(1,4)
    terms=[d+3*M+N-3*C, f+2*M-2*C, f-2*d]
    saving=max(Fraction(0), -max(terms)/6)
    restored=Fraction(7,2)*nu+Fraction(1,2)-saving
    target=2*nu+Fraction(3,4)
    needed=Fraction(3,2)*nu-Fraction(1,4)
    return locals()
for nu in [Fraction(9,32),Fraction(3,10),Fraction(8,25),Fraction(319,1000),Fraction(1,3)]:
    z=preabl(nu)
    print('nu=',float(nu),nu)
    print(' B,C,F,H,Y,MK=',*[float(z[k]) for k in ['B','C','F','H','Y','MK']])
    print(' Pascadi term exponents=',z['terms'],'saving=',z['saving'],float(z['saving']))
    print(' required fixed-c saving=',z['needed'],float(z['needed']))
    print(' restored exponent=',z['restored'],float(z['restored']),'target=',z['target'],float(z['target']),'gap=',z['restored']-z['target'])
