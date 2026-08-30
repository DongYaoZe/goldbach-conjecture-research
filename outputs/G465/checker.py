from fractions import Fraction as F

# G465 exact exponent checker for the balanced Type-III obstruction.
# Global scale: N0; Q=N0^(1/2), P=N0^beta, X=P^(1/3)=Q^theta, theta=2beta/3.

WALL = F(9,16)
TOP = F(7,12)


def wright_exps(beta):
    # Legal strongest fixed-R mapping after additive reciprocity:
    # m=q~Q, n=d*l~P^(2/3), R=k~P^(1/3), a=h~H=P/Q,
    # theta_Wright=-N0; sum fixed-k theorem absolutely over k and restore H^-1.
    return [
        F(1,2) + F(13,12)*beta,
        F(3,8) + F(31,24)*beta,
        F(23,40) + F(29,30)*beta,
        F(19,40) + F(67,60)*beta,
        F(1,4) + F(17,12)*beta,
    ]


def bp_general_H_exps(beta):
    # Optimistic completion test: complete one X-factor modulo q; dual length Z=q/X.
    # Pretend the remaining inverse-product coefficient is supported on an ordinary interval
    # M=X^2=q^(2theta), N=Z=q^(1-theta), although this is not literally true.
    theta = F(2,3)*beta
    m = 2*theta
    n = 1-theta
    # Exact exponents of the five positive pieces of H(M,N,q) in Blomer-Pascadi.
    mn = max(F(1), m+n)
    n2 = max(F(1), 2*n)
    minexp = min(1-m, F(1,2))
    t1 = m/F(8) + (mn+n2)/F(16) - F(1,4) + minexp/F(16)
    t2 = max(2*n-2, n/F(2)+m+n2-F(5,2))/F(16)
    t3 = max(m,n)/F(3) - F(1,5)
    t4 = max(m/F(2)+n/F(6), m/F(6)+n/F(2)) - F(7,18)
    t5 = max(m,n)/F(15) - F(1,15)
    return [t1,t2,t3,t4,t5]


def bp_completion_ratio(beta):
    # Completion contributes X/q; L2 norms and the original two-factor collapse give
    # relative pre-H exponent 1/2 - 3theta/2 against the original X^3 trivial size.
    theta = F(2,3)*beta
    base = F(1,2) - F(3,2)*theta
    hs = bp_general_H_exps(beta)
    return base + max(hs), hs


def required_direct_q_saving(beta):
    # A pointwise trilinear q^{-delta} saving over P, summed over Q moduli, needs:
    # Q P Q^{-delta} < N0, i.e. delta > 2 beta - 1.
    return 2*beta - 1


def beta_reached_by_Psaving(eta):
    # Irving bilinear shadow Q^(5/4) P^(2/3), augmented by P^{-eta}.
    # 5/8 + beta(2/3-eta) < 1.
    return F(9,1) / (F(16,1) - 24*eta)

for b in (WALL, TOP):
    w = wright_exps(b)
    assert all(e > 1 for e in w)
    if b == WALL:
        assert min(w) == F(67,64)
    if b == TOP:
        assert min(w) == F(155,144)

    ratio, hs = bp_completion_ratio(b)
    assert ratio > 0
    if b == WALL:
        assert ratio == F(1,36)
    if b == TOP:
        assert ratio == F(1,54)

assert required_direct_q_saving(WALL) == F(1,8)
assert required_direct_q_saving(TOP) == F(1,6)

assert beta_reached_by_Psaving(F(1,100)) == F(225,394)
assert beta_reached_by_Psaving(F(1,84)) == F(63,110)
assert beta_reached_by_Psaving(F(1,42)) == TOP

# BG arbitrary-modulus bilinear regrouping from G451: N0^(1/2+11 beta/12),
# nontrivial only beta<6/11, strictly below 9/16.
assert F(6,11) < WALL

# Dense-divisibility warning: squarefree-composite does not force a divisor near q^(1/3).
# A semiprime q=p1*p2 with p1,p2~q^(1/2) has divisor exponents only 0,1/2,1.
assert F(1,3) not in {F(0),F(1,2),F(1)}

print('G465 checker: PASS')
print('Wright wall exponents:', ', '.join(str(x) for x in wright_exps(WALL)), 'best=', min(wright_exps(WALL)))
print('Wright top exponents:', ', '.join(str(x) for x in wright_exps(TOP)), 'best=', min(wright_exps(TOP)))
for b in (WALL, TOP):
    ratio, hs = bp_completion_ratio(b)
    print('BP optimistic completion beta=', b, 'H exps=', ','.join(str(x) for x in hs), 'ratio exponent=', ratio)
print('Direct q-saving required: wall', required_direct_q_saving(WALL), 'top', required_direct_q_saving(TOP))
print('P^-eta target reaches beta < 9/(16-24 eta); eta=1/42 reaches 7/12 exactly.')
