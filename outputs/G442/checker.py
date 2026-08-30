from fractions import Fraction as F

# Exact G442 exponent checker.
# beta in (9/16, 7/12), sigma=2 beta, Q=N^(1/2), P=N^beta=Q^sigma.

def theta_low(beta):
    # k=2 Irving Lemma 3.1 first Type-II term at L=P^(1-theta), M=P^theta.
    return F(3) - F(3,2)/beta

def theta_hi_typeI(beta):
    # Irving Lemma 3.4: Q^(3/2) P^theta < Q^2.
    return F(1,4)/beta

def theta_hi_typeII2(beta):
    # k=2 Irving Lemma 3.1 second term.
    return F(2)/beta - F(3)

def theta_star(beta):
    return (theta_low(beta)+theta_hi_typeI(beta))/2

def E_typeI(beta,theta):
    return F(3,4)+beta*theta

def E_typeII1(beta,theta):
    return F(5,8)+beta*(F(3,4)-theta/F(4))

def E_typeII2(beta,theta):
    return F(1,2)+beta*(F(3,4)+theta/F(4))

def fkm_delta_max(beta):
    rho=F(1,2)/beta
    return rho/F(6)-F(1,8)

def signed_needed(beta):
    rho=F(1,2)/beta
    return F(1)-rho

pts=[F(9,16),F(23,40),F(7,12)]
print('G442 exact checks')
for b in pts:
    lo=theta_low(b); hi=theta_hi_typeI(b); hi2=theta_hi_typeII2(b); th=theta_star(b)
    print('beta=',b,'sigma=',2*b)
    print('  theta window:',lo,'< theta <',hi,'; II2 upper',hi2,'; width',hi-lo)
    print('  midpoint theta*=',th)
    print('  exponents I,II1,II2=',E_typeI(b,th),E_typeII1(b,th),E_typeII2(b,th))
    print('  margins=',1-E_typeI(b,th),1-E_typeII1(b,th),1-E_typeII2(b,th))
    print('  FKM max signed-q saving=',fkm_delta_max(b),'needed direct signed saving=',signed_needed(b))

# Symbolic endpoint identities checked at representative rationals.
assert theta_low(F(9,16)) == F(1,3)
assert theta_hi_typeI(F(9,16)) == F(4,9)
assert theta_low(F(7,12)) == F(3,7)
assert theta_hi_typeI(F(7,12)) == F(3,7)
assert theta_hi_typeII2(F(7,12)) == F(3,7)
assert fkm_delta_max(F(9,16)) == F(5,216)
assert fkm_delta_max(F(7,12)) == F(1,56)
assert signed_needed(F(7,12)) == F(1,7)

# Dense exact rational scan: strict beta range has a nonempty proposed balance window,
# Type I is the tighter upper condition, and midpoint makes all three exponents <1.
for n in range(1,500):
    b=F(9,16)+(F(7,12)-F(9,16))*F(n,500)
    lo=theta_low(b); hi=theta_hi_typeI(b); hi2=theta_hi_typeII2(b); th=theta_star(b)
    assert lo < hi
    assert hi < hi2
    assert E_typeI(b,th) < 1
    assert E_typeII1(b,th) < 1
    assert E_typeII2(b,th) < 1
    # FKM's explicit pointwise Möbius-trace saving is far below what direct p-summation needs.
    assert fkm_delta_max(b) < signed_needed(b)

print('PASS')
