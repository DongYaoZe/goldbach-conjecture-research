from fractions import Fraction as Q
# Exact rational support checker for G901 safe two-Buchstab core.
peak=Q(25,128)
s0=Q(1,9)
sstar=Q(147,1280)
a=Q(4377637,2500000) # 1.7510548
U=1/a
b=2*U-1
assert s0 > peak/2                    # hence v<peak-s < s
assert sstar < Q(1,5)                  # theta(s)=(1+s)/2 > 3s
assert peak < Q(107,480)               # theta(t)-t >1/3 throughout t<=peak
assert (1-peak)/2 == Q(103,256) > Q(1,3)
assert b > sstar                       # global L integration uses W(s)=log((1+s)/(1-s))
assert U < Q(29,50)                    # inside repaired G856/G894 support
# At v=(1-s)/11, u_new=5. At v=peak-s, u_old>4 for s>=1/9.
# The last inequality is equivalent to peak-s < (1-s)/10.
assert 10*peak-1 < 9*s0
print('peak=',peak,float(peak))
print('sstar=',sstar,float(sstar))
print('theta(peak)=',Q(1,2)+peak/2,'=',float(Q(1,2)+peak/2))
print('theta(peak)-peak=',(1-peak)/2,float((1-peak)/2))
print('b-sstar=',b-sstar,float(b-sstar))
print('29/50-U=',Q(29,50)-U,float(Q(29,50)-U))
print('old-transfer margin at sstar: theta(s)-3s=',(1+sstar)/2-3*sstar,float((1+sstar)/2-3*sstar))
print('u_old>4 endpoint margin algebra=',9*s0-(10*peak-1),float(9*s0-(10*peak-1)))
print('PASS exact rational support checks')

