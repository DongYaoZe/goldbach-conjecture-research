from math import comb, factorial
for k in range(2,13):
    for r in range(1,k+2):
        s=sum(((-1)**(j-1))*comb(k,j)*j**(r-1) for j in range(1,k+1))
        if r==1: assert s==1
        elif 2<=r<=k: assert s==0
        elif r==k+1: assert s==((-1)**(k+1))*factorial(k)
print("PASS")
