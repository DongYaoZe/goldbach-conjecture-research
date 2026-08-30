from fractions import Fraction

# Exact Route205 exponents.
def E1(beta, theta):
    return beta + Fraction(1, 4) + theta / 2

def E2(beta, theta):
    return beta / 2 + Fraction(3, 4) - theta / 4

for beta in [Fraction(9,16), Fraction(23,40), Fraction(7,12)]:
    lam = 2*beta - 1
    nu = Fraction(3,2) - 2*beta
    assert E2(beta, lam) == 1
    assert E1(beta, nu) == 1
    assert E1(beta, lam) < 1
    assert E2(beta, nu) < 1
    print(f"beta={beta}: lambda={lam}, nu={nu}, lower=({E1(beta,lam)},{E2(beta,lam)}), upper=({E1(beta,nu)},{E2(beta,nu)})")

# Collar slopes, checked at several exact rational deltas:
# theta=lambda+d_- => 1-E2=d_-/4
# theta=nu-d_+     => 1-E1=d_+/2
for beta in [Fraction(9,16), Fraction(23,40), Fraction(7,12)]:
    lam = 2*beta - 1
    nu = Fraction(3,2) - 2*beta
    for d in [Fraction(1,100), Fraction(1,1000)]:
        assert 1-E2(beta, lam+d) == d/4
        assert 1-E1(beta, nu-d) == d/2

# Intrinsic log budgets if every auxiliary theorem loss were polylog-free:
# Full Route125 lift costs one log, while target o(N/log N) costs another.
# Generic collar therefore needs Z_-^(1/4) >> L^2 and Z_+^(1/2) >> L^2.
# With one optimistic giant-prime density factor L^-1, the RHS becomes L.
print("generic polylog-free thresholds: lower Z >> L^8, upper Z >> L^4")
print("with one optimistic prime-density log: lower Z >> L^4, upper Z >> L^2")
print("printed Irving Lemma 3.2 has (aQ)^epsilon loss, so no Z=N^o(1) collar follows directly")
print("proof-level explicit divisor loss exp(C*logN/loglogN) requires delta_- >~ 4C/loglogN and delta_+ >~ 2C/loglogN")
