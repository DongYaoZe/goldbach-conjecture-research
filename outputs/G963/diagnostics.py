# G963 numerical diagnostic only.  It is not an interval proof and not a finite Goldbach proof.
from decimal import Decimal, getcontext
from fractions import Fraction

getcontext().prec = 60
D = Decimal

def q(p, d=1):
    return D(p) / D(d)

def simpson(f, a, b, n=2048):
    assert n % 2 == 0
    h = (b-a)/D(n)
    total = f(a)+f(b)
    for i in range(1,n):
        total += (D(4) if i & 1 else D(2))*f(a+h*D(i))
    return total*h/D(3)

s0,s1=q(393,2000),q(79,400)
t0,t1=q(389,2000),q(39,200)

def theta_s(s):
    return q(57,64)-D(3)*s/D(2)

def theta_t(t):
    return (D(1)+t)/D(2)

# Exact repair omitted in G898: old-level second-prime transfer for every 0<t<s.
all_second_margin = Fraction(57,64)-Fraction(9,2)*Fraction(79,400)
assert all_second_margin == Fraction(3,1600) > 0
moving_cutoff_power = Fraction(3)*Fraction(79,400)
assert moving_cutoff_power == Fraction(237,400) < 1

# Exact G898 rectangle margins.
gain = Fraction(1,2)+Fraction(389,4000) - (Fraction(57,64)-Fraction(3,2)*Fraction(393,2000))
improved = (Fraction(1,2)+Fraction(39,400)) - 2*Fraction(79,400)-Fraction(39,200)
baseline_R = (Fraction(57,64)-Fraction(3,2)*Fraction(79,400))-Fraction(79,400)-2*Fraction(39,200)
assert gain == Fraction(11,8000)
assert improved == Fraction(3,400)
assert baseline_R == Fraction(11,1600)

def inner_C2(s):
    A=q(57,64)-D(5)*s/D(2)
    C=D(1)-D(2)*s
    return D(4)/s*((D(1)/A)*(t1*(A-t0)/(t0*(A-t1))).ln() - (D(2)/C)*(t1*(C-t0)/(t0*(C-t1))).ln())

C2=simpson(inner_C2,s0,s1)

def K2(a):
    U=D(1)/a
    C=-(a-D(1)).ln()
    C3=C+D(2)-a
    b=D(2)/a-D(1)
    d=D(2)-a
    f1a=lambda x: D(8)*((D(1)-D(3)*x)/(D(2)*x)).ln()*((D(1)+x)/(D(1)-x)).ln()/(x*(D(1)-x))
    f1b=lambda x: D(8)*((D(1)-D(3)*x)/(D(2)*x)).ln()*C/(x*(D(1)-x))
    f1c=lambda x: D(256)*((D(57)-D(224)*x)/(D(64)*x)).ln()*C/(x*(D(57)-D(160)*x))
    g=lambda x: ((D(1)-D(2)*x)/x).ln()/(x*(D(1)-x))
    f0a=lambda x: D(4)*g(x)*(((D(9)*x-D(1))/(D(1)-x)).ln()-D(2)+D(10)*x)
    f0b=lambda x: D(4)*g(x)*(x-(D(1)-x).ln())
    f0c=lambda x: D(4)*g(x)*C3
    ep=simpson(f1a,q(1,9),b)+simpson(f1b,b,q(25,128))+simpson(f1c,q(25,128),q(19,96))
    em=simpson(f0a,q(1,5),q(2,9))+simpson(f0b,q(2,9),d)+simpson(f0c,d,q(1,3))
    K0=D(4)*(D(2)-a-(a-D(1)).ln())
    return K0-(ep-em)-C2*C

print('G963 DIAGNOSTIC ONLY (not an interval proof)')
print('all-second-prime old-level exact margin theta(s)-3s >=',all_second_margin,'=',float(all_second_margin))
print('moving-cutoff exponent bound 3*s <=',moving_cutoff_power,'=',float(moving_cutoff_power))
print('G898 rectangle exact margins gain/improved/baseline_R =',gain,improved,baseline_R)
print('C2 Decimal Simpson =',C2)
for atext in ('1.7510557131','1.7510557132','1.7510548'):
    a=D(atext)
    print('a=',atext,' K2(a)-1.9728 =',K2(a)-D('1.9728'))
print('G898 frozen checker interval: 1.7510557131 < a2 < 1.7510557132')
print('G901 provisional certified point: a=1.7510548; its persisted core-saving certificate is stronger numerically.')
