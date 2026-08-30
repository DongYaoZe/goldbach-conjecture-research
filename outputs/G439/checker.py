from fractions import Fraction as F

LOW=F(17,33)
TOP=F(9,17)

def baker(S,T): return T+F(11,12)*S
def d1(S,T): return F(5,4)*T+F(5,8)*S
def d2(S,T): return T+F(9,10)*S
def d3(S,T): return F(7,6)*T+F(13,18)*S
def j1(S,T): return T/F(2,1)+F(11,8)*S
def j2(S,T): return F(7,6)*T+F(2,3)*S

# Exact corner / collar values.
assert j1(TOP,TOP)==F(135,136)
assert j2(TOP,TOP)==F(33,34)
assert j1(LOW,TOP)==F(397,408)
assert j2(LOW,TOP)==F(3235,3366)
assert baker(LOW,TOP)==F(613,612)
assert d2(LOW,TOP)==F(1857,1870)

# Direct Irving equality segment: T+9S/10=1 inside S<=T and T<=TOP.
S0=F(80,153)  # where T=TOP
S1=F(10,19)   # diagonal
assert 1-F(9,10)*S0==TOP
assert 1-F(9,10)*S1==S1
assert j1(S0,TOP)==F(301,306)
assert j1(S1,S1)==F(75,76)
assert j2(S0,TOP)==F(887,918)
assert j2(S1,S1)==F(55,57)

# Baker equality is strictly inside direct Irving region: D2=1-S/60.
for n in range(1,200):
    S=LOW+(TOP-LOW)*F(n,200)
    T=1-F(11,12)*S
    if S<=T<=TOP:
        assert d2(S,T)==1-S/F(60,1)<1

# Rational grid audit of the closed exponent rectangle.
count=0
route119=0
direct_strip=0
hybrid_residual=0
for i in range(0,101):
    S=LOW+(TOP-LOW)*F(i,100)
    for j in range(i,101):
        T=LOW+(TOP-LOW)*F(j,100)
        count+=1
        # D2 dominates direct Irving in this near-balanced rectangle.
        assert d2(S,T)>=d1(S,T)
        assert d2(S,T)>=d3(S,T)
        # Hybrid J1 dominates J2 and is uniformly power-saving even on closure.
        assert j1(S,T)>=j2(S,T)
        assert j1(S,T)<=F(135,136)<1
        assert j2(S,T)<=F(33,34)<1
        if S>LOW and T<TOP and baker(S,T)>=1:
            route119+=1
            if d2(S,T)<1:
                direct_strip+=1
            else:
                hybrid_residual+=1
            # Whether direct Irving works or not, hybrid deletes the cell.
            assert j1(S,T)<1 and j2(S,T)<1

print('PASS')
print('closed rectangle rational cells checked:', count)
print('strict Route119 sample cells:', route119)
print('direct Irving subpolygon sample cells:', direct_strip)
print('post-direct hybrid sample cells:', hybrid_residual)
print('top hybrid exponents:', j1(TOP,TOP), j2(TOP,TOP))
print('low-top hybrid exponents:', j1(LOW,TOP), j2(LOW,TOP))
print('direct equality hybrid endpoint J1:', j1(S0,TOP), j1(S1,S1))
