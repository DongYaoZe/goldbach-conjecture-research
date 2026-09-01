from fractions import Fraction as F


def b(lam, delta, k):
    """Q-exponent of the dominant Bourgain-Garaev A_k bracket."""
    return max(lam*(k-1) - delta/F(2), delta/F(2) - lam*k)


def theta(lam1, lam2, delta, k1, k2):
    return (b(lam1, delta, k1) + b(lam2, delta, k2)) / F(2*k1*k2)


def assert_prime_prime_opt(eta):
    beta = (1+eta)/2
    # A rational mesh across 0<=delta<=1; exhaustive k1,k2 on this mesh.
    for j in range(0, 101):
        delta = F(j,100)
        best = None
        arg = None
        for k1 in range(1, 16):
            for k2 in range(1, 16):
                th = theta(beta,beta,delta,k1,k2)
                if best is None or th < best:
                    best,arg = th,(k1,k2)
        assert arg == (1,1), (eta,delta,best,arg)

    frontier = 1-eta/F(3)
    beta = (1+eta)/2
    e1 = frontier/F(2) + 1 + eta
    e2 = F(3,2)*frontier + beta
    assert e2 == 2
    assert e1 < 2
    top = F(3,2) + beta
    assert top-2 == eta/F(2)
    return frontier, top-2


def assert_marked_prime_component(eta):
    beta=(1+eta)/2
    # Survivor collar 0<xi<=eta/3; marked prime exponent 0<rho<=xi.
    # Check k1,k2 optimization for the prime x (prime*marked-prime) corollary.
    for i in range(1,13):
        xi = eta * F(i,36)  # up to eta/3
        delta = 1-xi
        for j in range(1,13):
            rho = xi * F(j,12)
            gamma = beta+rho
            best=None; arg=None
            for k1 in range(1,10):
                for k2 in range(1,10):
                    th=theta(beta,gamma,delta,k1,k2)
                    if best is None or th<best:
                        best,arg=th,(k1,k2)
            assert arg==(1,1), (eta,xi,rho,best,arg)
            expected = -(eta+xi+rho)/2
            assert best == expected, (eta,xi,rho,best,expected)
            final = 2 + (eta-3*xi-rho)/2
            base = delta+1+eta
            assert base+best == final

    # Prime complement e itself: rho=xi. Critical at xi=eta/4.
    xi=eta/F(4); rho=xi; delta=1-xi
    final=2+(eta-3*xi-rho)/2
    assert final==2
    return 1-eta/F(4)


for eta in (F(1,7),F(1,6)):
    frontier, top_def = assert_prime_prime_opt(eta)
    prime_e_frontier = assert_marked_prime_component(eta)
    print('eta=',eta)
    print('  prime-prime frontier delta <',frontier,'=',float(frontier))
    print('  top exponent deficit =',top_def,'(Q-power), i.e. H^(1/2)')
    print('  prime-complement component frontier delta <',prime_e_frontier,'=',float(prime_e_frontier))

print('general marked-prime criterion: rho > eta - 3 xi')
print('equivalently Pplus(e) > H/E^3 on a fixed dyadic prime-factor component')
print('G873 EXACT EXPONENT / PARAMETER OPTIMIZATION PASS')
