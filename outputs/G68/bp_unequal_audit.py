from fractions import Fraction as F

def bp52(nu):
 C=nu+F(1,4); A=F(1,4); Y=2*nu-F(1,4); out=[]
 for M,N in [(A,Y),(Y,A)]:
  t0=max(M,N)+M+N-2*C
  t1=M/2+(max(C,M+N)+max(C,2*N))/4-C+min(C-M,C/2)/4
  t2=max(2*N-2*C,N/2+M+max(C,2*N)-F(5,2)*C)/4
  out.append((M,N,max(t0,t1,t2)/4,[t0,t1,t2]))
 return min(out,key=lambda z:z[2])

def bp55(nu):
 C=nu+F(1,4); A=F(1,4); Y=2*nu-F(1,4); out=[]
 for M,N in [(A,Y),(Y,A)]:
  es=[M/8+(max(C,M+N)+max(C,2*N))/16-C/4+min(C-M,C/2)/16,
      max(2*N-2*C,N/2+M+max(C,2*N)-F(5,2)*C)/16,
      max(M,N)/3-C/5,
      max(M/2+N/6,M/6+N/2)-F(7,18)*C,
      max(M,N)/15-C/15]
  out.append((M,N,max(es),es))
 return min(out,key=lambda z:z[2])

def bp57(nu):
 C=nu+F(1,4); A=F(1,4); Y=2*nu-F(1,4); out=[]
 for M,N in [(A,Y),(Y,A)]:
  es=[(M+N)/2-F(3,4)*C,N/2-C/2,M/2-C/4]
  out.append((M,N,max(es),es))
 return min(out,key=lambda z:z[2])

for nu in [F(9,32),F(3,10),F(319,1000),F(8,25)]:
 print('nu',nu,float(nu),'required saving',F(3,2)*nu-F(1,4),float(F(3,2)*nu-F(1,4)))
 for name,fn in [('BP5.2 squarefree',bp52),('BP5.5 general',bp55),('BP5.7',bp57)]:
  r=fn(nu); print(' ',name,'best factor exponent',r[2],float(r[2]),'orientation M,N',r[0],r[1])
 print()
