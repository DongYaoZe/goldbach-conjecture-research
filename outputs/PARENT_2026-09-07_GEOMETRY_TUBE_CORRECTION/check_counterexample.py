# Explicit check of the counting counterexample
H=10**6
m=10**10
a,b=m,m-1
h1=h2=1
D=b*h1-a*h2
assert D==-1
w=lambda h:(1+h/H)**-3
lhs=w(h1)*w(h2)
assert lhs>0.9
assert H/m<1e-3
print('COUNTEREXAMPLE_PASS',lhs,H/m,D)


from sympy import factorint
a2,b2=29889,29888
assert sum(factorint(a2).values())==7 and sum(factorint(b2).values())==7
assert b2-a2==-1
print("OMEGA7_PASS",factorint(b2),factorint(a2))
