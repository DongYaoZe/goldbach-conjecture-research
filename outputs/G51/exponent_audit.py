from fractions import Fraction as F
v=F(1,5)
norm=F(1,2)+v/F(2)
dfi2=F(1,2)+F(3,8)*(1+2*v)+F(11,48)*(F(1,2)+v)
dfi1b=F(1,2)+(F(1,2)+v)
bc1=norm+F(7,20)*(1+3*v)+F(1,4)*(F(1,2)+v)
bc2=norm+F(3,8)*(1+3*v)+F(1,8)*(F(1,2)+2*v)
print('DFI2',dfi2,'gap',dfi2-1,'threshold',F(1,94))
print('DFI1_second',dfi1b,'gap',dfi1b-1)
print('BC1',bc1,'gap',bc1-(1+v),'threshold',F(1,32))
print('BC2',bc2,'gap',bc2-(1+v),'threshold',F(1,14))
# Wright 2604.25177, mapping m=Cq1,n=q2,R=B,a=h.
common=1+2*v
terms=[
 ('t1',-F(1,16),F(1,16)),
 ('t2',-F(1,16)-v/F(8),F(1,14)),
 ('t3',-F(1,40)-v/F(10),F(1,36)),
 ('t4',-F(1,40)-F(7,20)*v,F(1,26)),
 ('t5',-F(1,16)-v/F(2),F(1,8)),
]
for name,t,thr in terms:
 print('Wright',name,'gap',common+t-(1+v),'threshold',thr)
print('Wright overall threshold',min(x[2] for x in terms))
