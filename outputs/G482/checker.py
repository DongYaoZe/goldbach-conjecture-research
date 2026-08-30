from fractions import Fraction as F

# G482 exact rational checker for the factorable-modulus Irving orientation.
# beta is the physical exponent P=N^beta; original q has exponent 1/2.

count = 0
for den in range(24, 401):
    for num in range(1, den):
        beta = F(num, den)
        if not (F(9,16) < beta < F(7,12)):
            continue
        count += 1
        u = 2*beta - 1
        v = F(3,2) - 2*beta
        assert F(0) < u < F(1,4) < v < F(1,2)
        assert u + v == F(1,2)
        assert 2*u < v
        assert v - 2*u == F(7,2) - 6*beta

        # Irving Lemma 3.2 after reciprocity: A=N^x, B=N^(1/2-x), modulus n=N^beta.
        # E1 = beta + 1/4 + x/2; E2 = beta/2 + 3/4 - x/4.
        # Exact saving window should be u < x < v.
        xstar = 2*(1-beta)/3
        assert u < xstar < v
        E1 = beta + F(1,4) + xstar/2
        E2 = beta/2 + F(3,4) - xstar/4
        assert E1 == E2
        assert 1-E1 == (5-8*beta)/12
        assert 1-E1 > 0

        # Boundary identities.
        assert beta + F(1,4) + v/2 == 1
        assert beta/2 + F(3,4) - u/4 == 1

# Finite exact complement-anatomy checks on rational exponent partitions.
# For each beta grid, enumerate integer partitions of total exponent 1/2 on a denominator D,
# interpreted as prime-factor exponent multisets. Verify:
# no subset sum in (u,v) iff exactly one part >=v and the rest sum <=u.
def parts(total, maxpart=None):
    if total == 0:
        yield []
        return
    if maxpart is None or maxpart > total:
        maxpart = total
    for first in range(maxpart, 0, -1):
        for rest in parts(total-first, first):
            yield [first]+rest

for beta in [F(113,200), F(23,40), F(7,12)-F(1,600)]:
    assert F(9,16) < beta < F(7,12)
    u = 2*beta-1
    v = F(3,2)-2*beta
    D = 24
    total = D//2
    for ps in parts(total):
        fr = [F(p,D) for p in ps]
        # all subset sums corresponding to divisors
        sums = {F(0)}
        for z in fr:
            sums |= {s+z for s in list(sums)}
        no_good = all(not (u < s < v) for s in sums)
        large = [z for z in fr if z >= v]
        anatomy = (len(large) == 1 and sum(z for z in fr if z != large[0]) <= u)
        # Avoid duplicate-value ambiguity in the residual sum by using total-large directly.
        anatomy = (len(large) == 1 and F(1,2)-large[0] <= u)
        assert no_good == anatomy, (beta, fr, u, v, no_good, anatomy)

print(f'G482 beta cells checked: {count}')
print('Irving divisor window and optimized restored exponents: PASS')
print('Exact no-window complement anatomy q=p*r: PASS')
print('Top-collar gap v-2u = 7/2-6beta: PASS')
