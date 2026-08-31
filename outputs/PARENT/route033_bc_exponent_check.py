from fractions import Fraction as F
nu=F(1,100)
e1=F(39,40)+F(9,5)*nu
e2=F(15,16)+F(15,8)*nu
print('e1',e1,float(e1),'margin',1-e1,float(1-e1))
print('e2',e2,float(e2),'margin',1-e2,float(1-e2))
print('final D saving from limiting term', (1-e1)/2, float((1-e1)/2))
print('threshold e1<1', (F(1)-F(39,40))/F(9,5))
print('threshold e2<1', (F(1)-F(15,16))/F(15,8))
