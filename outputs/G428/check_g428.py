from fractions import Fraction as F

# Exact algebraic guardrail for G428.
# Variables: Q=N^(1/2), P=N^tau, R=N^(beta-tau).

b0 = F(13,24)
b1 = F(23,42)
b2 = F(11,20)
b3 = F(21,38)
btop = F(7,12)
assert b0 < b1 < b2 < b3 < btop

def h(beta): return 1-beta
def d(beta): return 6*beta-F(11,4)
def ell(beta): return 2*beta-F(3,4)
def baker_L(beta): return 5*beta-F(9,4)       # Type-I Case-1 lower line
def baker_U(beta): return 3-F(9,2)*beta      # Type-II B-term upper line

def E_A(beta): return F(9,16)+F(3,4)*beta
def E_B(beta,tau): return F(1,2)+F(3,4)*beta+tau/F(6)
def E_C(beta,tau): return F(1,2)+beta-tau/F(8)
def E_D(beta): return F(7,16)+beta
def E_I(beta,tau): return F(11,20)+beta-tau/F(5)

def fs1(beta,tau): return F(13,20)+beta-F(2,5)*tau
def fs2(beta,tau): return F(13,24)+beta-tau/F(6)

def r1_fs1(beta): return F(13,20)+F(3,5)*beta
def r1_fs2(beta): return F(13,24)+F(5,6)*beta

def r1_deficit(beta): return r1_fs2(beta)-1

# Boundary identities for reopened Baker window.
assert baker_L(b0) == h(b0)
assert baker_U(b1) == d(b1)
assert d(b2) == b2
assert baker_L(b3) == baker_U(b3)
assert baker_U(F(6,11)) == F(6,11)

# Baker Type-II/Type-I conditions.
# A is safe beta<7/12, D safe beta<9/16; C lower line is weaker than Type-I lower line.
assert E_A(btop) == 1
assert E_D(F(9,16)) == 1
for beta in [b0, b1, b2, b3, btop]:
    assert baker_L(beta) - (8*beta-4) == F(7,4)-3*beta

# Nonempty Baker window iff beta<21/38.
assert baker_L(b3) == baker_U(b3)

# Exact claimed interval orderings at representative rational cells.
samples = [
    (F(544,1000), 'A'),  # 13/24 < beta < 23/42
    (F(548,1000), 'B'), # 23/42 < beta < 11/20
    (F(551,1000), 'C'), # 11/20 < beta < 21/38
]
for beta, region in samples:
    L,U=baker_L(beta),baker_U(beta)
    assert beta < b3
    if region=='A':
        assert h(beta) < L < d(beta) < U
    elif region=='B':
        assert h(beta) < L < U < d(beta)
    else:
        assert h(beta) < L < U < beta
    # every interior midpoint is power saving in all reopened Baker pieces
    top = d(beta) if region=='A' else U
    tau=(L+top)/2
    assert E_A(beta)<1 and E_B(beta,tau)<1 and E_C(beta,tau)<1 and E_D(beta)<1 and E_I(beta,tau)<1
    # Type-II source lengths: V<=P^(2/3)<Q; U<=R P^(1/2)<Q.
    assert F(2,3)*tau < F(1,2)
    assert beta-tau/F(2) < F(1,2)
    # Claimed Type-I cells all fall in Baker Case 1: P^(2/3)>Q^(2/5)P^(1/5).
    assert tau > F(3,7)

# Fouvry-Shparlinski Theorem 3.3 fixed-r application: second term is exactly critical at tau=d.
for beta in [F(544,1000), F(548,1000), F(551,1000), F(29,50)]:
    assert fs2(beta,d(beta)) == 1
# Hence physical upper U1 tau<=d has no strict FS3.3 coverage.

# r=1 atom: exists for beta>11/20. Current FS average second term fails immediately there.
assert r1_fs2(b2) == 1
assert r1_deficit(btop) == F(1,36)
# Uniform P^{-1/21} exactly matches the limiting normalized deficit at beta=7/12.
assert F(1,21)*btop == F(1,36)
# First FS term stays saving up to beta=7/12.
assert r1_fs1(btop) == 1

# Baker r=1 Type-II B term threshold beta=6/11, below r=1 onset 11/20.
def r1_baker_B(beta): return F(1,2)+F(11,12)*beta
assert r1_baker_B(F(6,11)) == 1
assert F(6,11) < b2

# BC arbitrary-coefficient map at r=1: first term threshold beta=10/19.
def r1_bc1(beta): return F(1,2)+F(19,20)*beta
assert r1_bc1(F(10,19)) == 1

# Prime powers after Lambda replacement are harmless on the upper collar.
def pp(beta,tau): return F(1,2)+beta-tau/F(2)
for beta in [b0,F(11,20),F(29,50),F(7,12)-F(1,10000)]:
    assert pp(beta,h(beta)) == F(3,2)*beta < 1

print('G428 EXACT CHECKS PASS')
print('Baker new beta ceiling = 21/38 =', float(b3))
print('Baker lower line tau > 5 beta - 9/4')
print('Baker upper line tau < 3 - 9 beta/2')
print('transition U=d at beta=23/42 =', float(b1))
print('r=1 FS deficit at beta->7/12 = 1/36')
print('uniform r=1 sufficient prime gain = P^(-1/21-epsilon)')
