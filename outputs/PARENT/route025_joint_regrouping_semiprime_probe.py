from fractions import Fraction as F
from itertools import product
th=F(7,32)
def ok(nu,a,b,ass):
 u=[F(0),F(0),F(0)];u[ass[0]]+=a;u[ass[1]]+=b;u1,u2,u3=u
 return (u1<=nu and 2*nu+u2+2*u3<=1 and th+nu+u1+5*u2+2*u3<=2 and 2*th*(nu+u3-u2)+nu+u1+5*u2+2*u3<=2)
for nu in (F(1,5),F(2,5)):
 assert not any(ok(nu,F(1,4),F(1,4),a) for a in product(range(3),repeat=2))
for i in range(1001):
 a=F(i,4000); b=F(1,2)-a
 if a>b: break
 got=any(ok(F(2,5),a,b,z) for z in product(range(3),repeat=2))
 assert got==(F(1,10)<=a<=F(1,5)),(a,got)
print('PASS')
print('nu=2/5,T=1/2 feasible smaller-factor interval [1/10,1/5]')
print('balanced a=b=1/4 fails all 9 assignments at nu=1/5 and 2/5')
