from fractions import Fraction as F
def ledger(beta):
    h=beta-F(1,2); g=F(3,2)-2*beta; r=2*beta-1
    ts=[-g/F(8), r/F(8)+g/F(8)-beta/F(4),
        beta/F(10)-3*r/F(20)-h/F(20)-3*g/F(20),
        3*g/F(20)-3*h/F(20)-beta/F(5),
        3*g/F(8)-beta/F(2)]
    return h,g,r,ts,max(ts),1+r+max(ts),2*g-beta
for b in (F(9,16),F(7,12)):
    h,g,r,ts,dom,rest,margin=ledger(b)
    print("beta",b,"bracket",ts,"dominant",dom,"restored",rest,"M<=N^2",margin)
    assert margin>0 and dom==(b-F(1))/20 and rest>1
print("U31_WRIGHT_FIXED_R_LEDGER_PASS")

