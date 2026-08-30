from fractions import Fraction as F

# exact beta breakpoints
b0=F(10,19); b1=F(15,28); b2=F(7,13); b3=F(13,24); b4=F(11,20); b5=F(9,16); b6=F(4,7); b7=F(7,12)
assert b0<b1<b2<b3<b4<b5<b6<b7

def a(b): return 3*b-F(3,2)
def B(b): return F(3,2)-2*b
def c(b): return 12*b-6
def d(b): return 6*b-F(11,4)
def ell(b): return 2*b-F(3,4)
def h(b): return 1-b
def mm(b): return 2-3*b
def mp(b): return 4*b-2

# verify Route170/G404 crossover identities
assert h(b2)==c(b2)
assert h(b3)==F(11,24)
assert c(b3)==F(1,2)
# later U1 crossovers
assert B(b5)==ell(b5)
assert ell(b7)==h(b7)
assert d(b4)==b4
assert d(b3)==F(1,2)

# ordering on each primitive squarefree strip
samples=[
    (F(16,30),'I1'), # 8/15 between 10/19,15/28
    (F(97,180),'I2a'), # between 15/28,7/13
    (F(65,120),'I2b'), # between 7/13,13/24
    (F(131,240),'I3'), # between 13/24,11/20
    (F(89,160),'I4a'), # 0.55625 between 11/20,9/16
    (F(91,160),'I4b'), # 0.56875 between 9/16,4/7
    (F(81,140),'I5'),  # 0.57857 between 4/7,7/12
]
for beta,label in samples:
    assert b0<beta<b7
    if label=='I2b':
        assert B(beta)<h(beta)<c(beta)
    if label=='I3':
        assert B(beta)<h(beta)<d(beta)
    if label=='I4a':
        assert B(beta)<h(beta)<beta
    if label in ('I4b','I5'):
        assert B(beta)<ell(beta)<h(beta)<beta
    if label=='I5':
        assert a(beta)<mm(beta)<mp(beta)<B(beta)<beta
        assert 3*mm(beta)>beta
        assert 2*B(beta)>beta
        assert mm(beta)+B(beta)>beta

# G402 conditional squarepart pure-tiny wedge
# lower function by beta
def L402(beta):
    if beta<=F(7,12): return 2*beta-F(9,8)
    if beta<=F(9,14): return (11*beta-6)/10
    if beta<=F(13,20): return (5*beta-3)/2
    return (20*beta-11)/16

# formulas agree at internal boundaries
assert 2*b7-F(9,8)==(11*b7-6)/10
x=F(9,14); assert (11*x-6)/10==(5*x-3)/2
x=F(13,20); assert (5*x-3)/2==(20*x-11)/16
# squarefree face becomes critical exactly at 9/16
assert L402(b5)==0
# wedge upper nu=beta-1/2; final nonempty iff beta<3/4
for beta in [F(7,12),F(3,5),F(9,14),F(13,20),F(7,10),F(149,200)]:
    assert L402(beta) < beta-F(1,2)
assert L402(F(3,4))==F(1,4)==F(3,4)-F(1,2)

# G405 collar widths / birth at T0 wall
assert ell(b5)-B(b5)==0
assert ell(b7)-B(b7)==F(1,12)
assert h(b7)==ell(b7)

print('G424 H5 map exact checks: PASS')
print('beta breakpoints:', ', '.join(str(x) for x in [b0,b1,b2,b3,b4,b5,b6,b7]))
print('G404 new closure strip:', b2, '< beta <', b3)
print('T0 sharp wall:', b5)
print('M1/M2 birth:', b6, '(but T0 and U1 collars still survive)')
print('G402 pure-tiny projection: beta < 3/4, with squarefree face only beta < 9/16')
