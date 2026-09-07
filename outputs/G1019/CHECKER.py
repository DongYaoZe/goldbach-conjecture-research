from fractions import Fraction
import random

def sparse_center_witness(weights, S):
    M=sum(weights)
    m=sum(weights[i] for i in S)
    if not (0 < m < M):
        raise ValueError('need nonempty proper subset')
    c=Fraction(-m, M-m)
    gamma=[Fraction(1,1) if i in S else c for i in range(len(weights))]
    mean=sum(Fraction(weights[i])*gamma[i] for i in range(len(weights)))
    energy=sum(Fraction(weights[i])*gamma[i]*gamma[i] for i in range(len(weights)))
    expected=Fraction(m*M, M-m)
    return M,m,gamma,mean,energy,expected

def main():
    rng=random.Random(1019)
    witness_checks=0
    sup_checks=0
    energy_checks=0
    for _ in range(5000):
        n=rng.randint(8,80)
        weights=[rng.randint(1,9) for _ in range(n)]
        # choose a sparse subset, retry until weighted mass <= half
        ids=list(range(n)); rng.shuffle(ids)
        k=rng.randint(1,max(1,n//5))
        S=set(ids[:k])
        M,m,gamma,mean,energy,expected=sparse_center_witness(weights,S)
        if m*2>M:
            continue
        assert mean == 0
        witness_checks += 1
        assert max(abs(x) for x in gamma) <= 1
        sup_checks += 1
        assert energy == expected and energy <= 2*m
        energy_checks += 1
        for i in S:
            assert gamma[i] == 1
    # exact coherent-centering expansion over rationals
    algebra_checks=0
    for _ in range(5000):
        b1=Fraction(rng.randint(-20,20),rng.randint(1,9))
        b2=Fraction(rng.randint(-20,20),rng.randint(1,9))
        l1=Fraction(rng.randint(-20,20),rng.randint(1,9))
        l2=Fraction(rng.randint(-20,20),rng.randint(1,9))
        lhs=(b1-l1)*(b2-l2)
        rhs=b1*b2-l1*b2-b1*l2+l1*l2
        assert lhs==rhs
        algebra_checks += 1
    print('weighted_center_witness_checks', witness_checks)
    print('supnorm_checks', sup_checks)
    print('energy_formula_checks', energy_checks)
    print('coherent_centering_algebra_checks', algebra_checks)
    print('G1019_DIAGNOSTICS_PASS')

if __name__=='__main__':
    main()
