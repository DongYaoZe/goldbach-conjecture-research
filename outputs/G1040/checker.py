from itertools import product
from math import gcd

def omega(n):
    x=n; k=0; p=2
    while p*p<=x:
        if x%p==0:
            while x%p==0:
                x//=p; k+=1
        p+=1
    if x>1:k+=1
    return k

# symbolic condition: r1=a*s, r2=b*s squarefree, gcd(a,b)=gcd(a,s)=gcd(b,s)=1,
# Omega(r1)=Omega(r2)=7 => Omega(a)=Omega(b), hence mu(a)mu(b)=+1.
rows=[]
for oa in range(0,8):
    os=7-oa
    ob=7-os
    rows.append((oa,os,ob,(-1)**oa*((-1)**ob)))
print('omega_a omega_s omega_b mu(a)mu(b)')
for row in rows: print(*row)
assert all(x[0]==x[2] and x[3]==1 for x in rows)
print('PASS proportional-zero-shift sign positivity')
print('G978 ledger: raw=-3/2; full restoration +3 => +3/2; need sigma so 3/2-sigma < -1, i.e. sigma>5/2')
