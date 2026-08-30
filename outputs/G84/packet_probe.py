import math
from itertools import combinations


def factor_distinct(n):
    ps=[]
    p=2
    while p*p<=n:
        if n%p==0:
            e=0
            while n%p==0:
                n//=p; e+=1
            if e>1:
                return None
            ps.append(p)
        p += 1 if p==2 else 2
    if n>1: ps.append(n)
    return ps


def mu(n):
    ps=factor_distinct(n)
    if ps is None: return 0
    return -1 if len(ps)%2 else 1

# 1. Reciprocal-pair identity on squarefree coprime pairs.
checked=0
for k in range(2,80):
    for d in range(k+1,80):
        if math.gcd(k,d)!=1 or mu(k)==0 or mu(d)==0:
            continue
        lhs=-mu(d)*math.log(d)-mu(k)*math.log(k)
        if mu(k)==-mu(d):
            rhs=mu(d)*math.log(k/d)
        else:
            rhs=-mu(d)*math.log(k*d)
        assert abs(lhs-rhs)<1e-12
        checked += 1

# 2. Canonical Omega=3 split: mutual-high + low-complement = full high-divisor coefficient.
p1,p2,p3=101,103,1009
m=p1*p2*p3
alpha=200.0
high=[]
for r in range(1,4):
    for comb in combinations((p1,p2,p3),r):
        d=math.prod(comb)
        if d>alpha:
            k=m//d
            high.append((k,d,-mu(d)*math.log(d)))
full=sum(c for _,_,c in high)
mut=sum(c for k,_,c in high if k>alpha)
low=sum(c for k,_,c in high if k<=alpha)
assert abs(full + math.log(p1*p2))<1e-12
assert abs(mut - math.log(p3/(p1*p2)))<1e-12
assert abs(low + math.log(p3))<1e-12
assert abs(full-(mut+low))<1e-12

# 3. G80 averaging arithmetic (PNT is the theorem; this only checks interval constants).
# Prime counts in p1,p2 intervals: length .01 X^(1/4), log scale ~(1/4)log X => coefficient .04 each.
# Chebyshev-weighted p3 and q sums contribute interval lengths .01 X^(1/2), .01 X.
quadruple_coeff=0.04*0.04*0.01*0.01
N_lo=0.60*0.70*0.45+1.00
N_hi=0.61*0.71*0.46+1.01
even_count_coeff=(N_hi-N_lo)/2
avg_X_coeff=quadruple_coeff/even_count_coeff
avg_N_coeff=avg_X_coeff/N_hi
assert abs(quadruple_coeff-1.6e-7)<1e-18
assert N_lo==1.189
assert abs(N_hi-1.209226)<1e-12
assert avg_N_coeff>1.3e-5

# 4. Stronger same-dyadic mutual-pair PNT construction arithmetic.
# Take X=9*4^j, so sqrt(X)=3*2^j.  A=p1*p2 in [.40,.41]sqrt(X)
# and p3 in [.45,.46]sqrt(X) then lie in the SAME global dyadic block [2^j,2^(j+1)).
a,b=0.240,0.245
# Conservative asymptotic lower coefficient for ordered semiprimes A:
# p2 interval has relative absolute length .01 sqrt(X)/p1 and log p2 <= .261 log X eventually.
A_coeff=(0.01/0.261)*math.log(b/a)
p3_coeff=0.01/0.51       # conservative PNT lower coefficient
q_theta_coeff=0.009       # conservative Chebyshev/PNT weighted interval coefficient
ratio_log=math.log(0.45/0.41)
# Positive construction: A in [.40,.41]sqrtX, p3 in [.45,.46]sqrtX.
# Swapping these two intervals gives the same count and a NEGATIVE paired coefficient <= -ratio_log.
negative_ratio_log=math.log(0.41/0.45)
assert abs(negative_ratio_log+ratio_log)<1e-15
mutual_sum_coeff=A_coeff*p3_coeff*q_theta_coeff*ratio_log
mut_N_lo=1.00+0.40*0.45
mut_N_hi=1.01+0.41*0.46
mut_even_count=(mut_N_hi-mut_N_lo)/2
mut_avg_X=mutual_sum_coeff/mut_even_count
mut_avg_N=mut_avg_X/mut_N_hi
assert A_coeff>7.8e-4
assert ratio_log>0.09
assert mut_avg_N>1e-6

# 5. Root packet combinatorics: J intervals => J(J+1)/2 transpose packets.
# A hyperbola cuts only O(1) dyadic j-boxes for each fixed i, hence O(J) boundary packets.
for J in (1,2,5,10,25):
    packets=J*(J+1)//2
    assert packets>=J

print(f"reciprocal identities checked: {checked}")
print(f"Omega3 full={full:.12f}, mutual={mut:.12f}, low={low:.12f}")
print(f"G80 PNT coefficient before averaging: {quadruple_coeff:.12g}")
print(f"N/X interval: [{N_lo:.6f}, {N_hi:.6f}]")
print(f"even-N count coefficient: {even_count_coeff:.12g}")
print(f"pigeonhole lower coefficient in X units: {avg_X_coeff:.12g}")
print(f"conservative coefficient in N units using N<=N_hi X: {avg_N_coeff:.12g}")
print(f"same-dyadic semiprime-A lower coefficient: {A_coeff:.12g}")
print(f"same-dyadic |log(p3/A)| lower bound: {ratio_log:.12g}")
print(f"swapped-interval negative log(p3/A) upper bound: {negative_ratio_log:.12g}")
print(f"same-dyadic N/X interval: [{mut_N_lo:.6f}, {mut_N_hi:.6f}]")
print(f"same-dyadic mutual paired average coefficient in N units: {mut_avg_N:.12g}")
print("all assertions passed")
