from itertools import product

ALPHA = 1.0
THETA = 7/32


def mainprop_conditions(vartheta: float, nu: float, assignment: tuple[int, int]):
    """Assign two balanced prime factors x^(vartheta/2) to Q1,Q2,Q3 slots 0,1,2."""
    t = vartheta / 2
    ex = [0.0, 0.0, 0.0]
    for slot in assignment:
        ex[slot] += t
    a, b, c = ex
    conditions = (
        a < nu,
        2*nu + b + 2*c < 1,
        ALPHA*THETA + nu + a + 5*b + 2*c < 2,
        2*THETA*(nu + c - b) + nu + a + 5*b + 2*c < 2,
    )
    return (a, b, c), conditions


if __name__ == '__main__':
    nu = 1/5
    for vartheta in (0.5001, 0.51, 0.55, 0.59):
        feasible = []
        for ass in product(range(3), repeat=2):
            ex, conds = mainprop_conditions(vartheta, nu, ass)
            if all(conds):
                feasible.append((ass, ex))
        print(f'vartheta={vartheta:.4f}, nu=1/5, feasible={feasible}')
        assert not feasible
    print('PASS: all 9 slot assignments fail at nu=1/5 for each tested vartheta>1/2')
