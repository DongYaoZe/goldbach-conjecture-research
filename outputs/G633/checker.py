from math import gcd
import cmath


def kloosterman(m,n,c):
    z=0j
    for x in range(1,c+1):
        if gcd(x,c)==1:
            z += cmath.exp(2j*cmath.pi*((m*x+n*pow(x,-1,c))%c)/c)
    return z


def close(z,w,tol=1e-8):
    return abs(z-w) <= tol*(1+abs(z)+abs(w))

checked=0
for b in range(2,35):
    for d in range(1,16):
        a=b+d
        if gcd(a,b)!=1:
            continue
        assert gcd(d,a*b)==1
        assert d*d+4*b*(b+d)==(2*b+d)**2
        tr=2*b+d; norm=b*(b+d)
        assert tr*tr-4*norm==d*d
        for A in range(1,8):
            for k in range(1,8):
                # Common-reciprocal shifted-level product = CRT-compressed Kloosterman.
                lhs=(kloosterman(A*pow(d,-1,b),k,b)
                     *kloosterman(A*pow(d,-1,a),k,a))
                rhs=kloosterman(A*d,k,a*b)
                if not close(lhs,rhs):
                    raise AssertionError((a,b,d,A,k,lhs,rhs))
                checked+=1
print('checked common-reciprocal/CRT identities:', checked)
print('selector identity and split-discriminant identity: PASS')
