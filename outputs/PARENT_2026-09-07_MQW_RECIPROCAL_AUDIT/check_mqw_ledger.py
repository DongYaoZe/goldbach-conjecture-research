from fractions import Fraction as F

# Exponents are powers of N, with 9/16 < beta < 7/12.
# q=Q=N^(1/2), H=N^(beta-1/2), r=R=H^2, pi=G=Q/R.
def ledger(beta):
    q = F(1,2)
    h = beta - F(1,2)
    r = 2*beta - 1
    pi = F(3,2) - 2*beta
    # MQW Theorem 2.1, choose s=1.  The bracket is
    # H^(-1/2)+Q^(-1/4)+Q^(-1/4).
    t21 = [-h/F(2), -q/F(4), -q/F(4)]
    bracket21 = max(t21)
    # Relative to the BP fixed-q scale, normalized-Kl -> S contributes H^(1/2).
    relative21 = h/F(2) + bracket21
    # MQW Theorem 2.2 with q*=pi, rho=r.  The third term is
    # P^(-1/16) Q^(11/64) R^(9/64).
    t22 = [-h/F(2), -pi/F(2), -beta/F(16)+F(11,64)*q+F(9,64)*r]
    bracket22 = max(t22)
    relative22 = h/F(2) + bracket22
    return {
        "t21": t21, "bracket21": bracket21, "relative21": relative21,
        "t22": t22, "bracket22": bracket22, "relative22": relative22,
    }

def main():
    for b in (F(9,16), F(7,12)):
        x = ledger(b)
        print("beta", b, "T21", x["t21"], "rel21", x["relative21"],
              "T22", x["t22"], "rel22", x["relative22"])
        assert x["relative21"] == 0
        assert x["relative22"] > 0
    print("U29_MQW_LEDGER_PASS")

if __name__ == "__main__":
    main()

