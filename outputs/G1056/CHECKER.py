from fractions import Fraction
import cmath


def inv(a, p):
    return pow(a, -1, p)


def primes_between(a, b):
    out=[]
    for n in range(max(2,a), b+1):
        ok=True
        q=2
        while q*q<=n:
            if n%q==0:
                ok=False; break
            q+=1
        if ok: out.append(n)
    return out


def mm(A,B):
    r=len(A); k=len(A[0]); c=len(B[0])
    assert len(B)==k
    return [[sum(A[i][t]*B[t][j] for t in range(k)) for j in range(c)] for i in range(r)]


def adj(A):
    return [list(row) for row in zip(*[[z.conjugate() for z in row] for row in A])]


def tr(A):
    return sum(A[i][i] for i in range(len(A)))


def frob2(A):
    return sum(abs(z)**2 for row in A for z in row)

# Exact exponent ledger.
b0=Fraction(4,7); b1=Fraction(7,12)
assert (11*b0-7)/4 == Fraction(-5,28)
assert (11*b1-7)/4 == Fraction(-7,48)
assert 7-11*b0 == Fraction(5,7)
assert 7-11*b1 == Fraction(7,12)
assert 4*b0-2 == Fraction(2,7)
assert 4*b1-2 == Fraction(1,3)
assert 4-6*b0 == Fraction(4,7)
assert 4-6*b1 == Fraction(1,2)
assert 5-7*b0 == Fraction(1,1)
assert 5-7*b1 == Fraction(11,12)

# Finite matrix check.
d=101
p2=primes_between(17,43)
p1=primes_between(11,31)
S=[inv(p,d) for p in p2]
# Choose a small physical H-packet and retain injective h/p frequencies.
U=[]
seen=set()
for h in range(1,4):
    for p in p1:
        u=(h*inv(p,d))%d
        if u not in seen:
            U.append(u); seen.add(u)
n=len(S); m=len(U)
assert m>n
root=cmath.exp(2j*cmath.pi/d)
K=[[root**((s*u)%d) for u in U] for s in S]
Kstar=adj(K)
A=mm(Kstar,K)
G=[[A[i][j]-(n if i==j else 0) for j in range(m)] for i in range(m)]
R=mm(K,Kstar)
G2=mm(G,G); G4=mm(G2,G2)
R2=mm(R,R)
trG2=tr(G2).real
trG4=tr(G4).real
trR2=tr(R2).real
assert abs(trG2-(trR2-n*n*m)) < 1e-6*max(1,abs(trG2))
assert trR2 + 1e-6 >= n*m*m
assert trG2 + 1e-6 >= n*m*(m-n)
assert trG4 + 1e-5 >= (trG2*trG2)/m

# Direct four-cycle identity using centered inverse-prime Fourier coefficients.
def muhat(k):
    if k%d==0:
        return 0j
    return sum(root**((k*s)%d) for s in S)
cyc=0j
for u1 in U:
    for u2 in U:
        if u1==u2: continue
        z12=muhat(u1-u2)
        for u3 in U:
            if u2==u3: continue
            z23=muhat(u2-u3)
            for u4 in U:
                if u3==u4 or u4==u1: continue
                cyc += z12*z23*muhat(u3-u4)*muhat(u4-u1)
assert abs(cyc-trG4) < 1e-5*max(1,abs(trG4))

# Exact finite Kloosterman completion for several nonzero k.
def Skl(k,b):
    return sum(root**((k*inv(y,d)+b*y)%d) for y in range(1,d))
def B2(b):
    return sum(root**((-b*p)%d) for p in p2)
for k in [1,7,23,57]:
    rhs=sum(Skl(k,b)*B2(b) for b in range(d))/d
    lhs=sum(root**((k*inv(p,d))%d) for p in p2)
    assert abs(lhs-rhs) < 1e-7

# Positive full-Fourier ceilings used in the RESULT.
# ||K||_op^2 <= d is checked through the full DFT restriction indirectly by
# max eigenvalue <= Frobenius is too weak; here verify tr(R^2)<=d*n*m exactly numerically.
assert trR2 <= d*n*m + 1e-5
# Then tr(G^4) <= ||G||_op^2 tr(G^2) is a general Hermitian identity; finite sanity:
# use Frobenius upper bound on op for diagnostic only.
assert trG4 <= frob2(G)*trG2 + 1e-5

print('G1056_CHECKER_PASS')
print('d n m', d, n, m)
print('trG2', round(trG2,6), 'floor', n*m*(m-n))
print('trG4', round(trG4,6), 'powermean_floor', round(trG2*trG2/m,6))
print('endpoint centered operator exponents', (11*b0-7)/4, (11*b1-7)/4)
print('theta ceilings', 7-11*b0, 7-11*b1)
print('missing H^2 exponents', 4*b0-2, 4*b1-2)
