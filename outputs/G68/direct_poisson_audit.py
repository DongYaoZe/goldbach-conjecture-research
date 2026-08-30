from fractions import Fraction as F
c=F(1,2); N=F(9,25)  # .36, both bilinear lengths after double Poisson collapse
bp=[N/F(8)-3*c/F(32), 5*N/F(16)-3*c/F(16), 2*N/F(3)-7*c/F(18)]
print('direct original-q double-Poisson: c exponent',c,'M=N exponent',N)
print('Blomer-Pascadi balanced theorem factor term exponents:',bp)
print('dominant exponent:',max(bp),float(max(bp)),'=> no saving after taking min with trivial bound')
# Pascadi pq factor-sensitive Theorem 7.1, optimistic d=f=x^.25
# expression (d M^3 N/c^3 + f M^2/c^2 + f/d^2)^(1/6)
d=f=F(1,4); M=N
pa=[d+3*M+N-3*c, f+2*M-2*c, f-2*d]
print('Pascadi factor-sensitive term exponents:',pa,'sixth-root dominant',max(pa)/6,float(max(pa)/6),'=> no saving')
print('Thus even pretending the inverse-support variable were an interval does not make the cited fixed-modulus theorems nontrivial at this .36,.36 length pair.')
