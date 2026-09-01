from fractions import Fraction as F

lo, hi = F(4,7), F(7,12)

def lin(a,b,x): return a*x+b

def check_positive_on_interval(a,b,name):
    vals=[lin(a,b,lo),lin(a,b,hi)]
    assert min(vals) >= 0, (name, vals)
    return vals

# G721 Irving Type-I wall (eta omitted): E_I = 7 beta/2 - 1.
assert lin(F(7,2),F(-1),lo) == F(1,1)
assert lin(F(7,2),F(-1),hi) == F(25,24)

# Bettin-Chandee after collapsing k=ell*m (K=N^1/2, q=P=N^beta).
# Two exponents including l2 norms.
E_BC1 = lambda b: F(17,40) + F(11,10)*b
E_BC2 = lambda b: F(7,16) + b
assert E_BC1(lo) > 1 and E_BC2(lo) > 1
assert F(23,44) < lo      # term 1 threshold
assert F(9,16) < lo       # term 2 threshold

# Wright I after additive reciprocity, freezing ell=R and restoring ell by triangle.
# We deliberately DELETE the conductor factor (>=1), making this an optimistic no-go.
# At the worst G721 Type-I dyadic shell r=lambda=2 beta-1, the bracket exponents are:
t1=(F(1,4),F(-3,16))      # -nu/8 = beta/4-3/16
t2=(F(-1,4),F(1,16))
t3=(F(1,10),F(-3,40))
t4=(F(-1,2),F(9,40))
t5=(F(-5,4),F(9,16))
# Verify t3 dominates each other bracket term throughout [4/7,7/12].
for i,t in enumerate([t1,t2,t4,t5],1):
    a=t3[0]-t[0]; b=t3[1]-t[1]
    check_positive_on_interval(a,b,f'Wright t3-t{i}')
E_W = lambda b: F(8,5)*b + F(7,40)
assert E_W(lo) == F(61,56) > 1
assert F(33,64) < lo      # optimistic Wright-I threshold

# Blomer-Pascadi 2026 after smooth completion, under an even more optimistic fiction:
# pretend the inverse-ell support is an honest interval of length L, so the theorem
# can use the actual cardinal L rather than a full residue interval of length P.
# Worst shell: L=N^(2 beta-1), Mlong=N^(3/2-2 beta), B=P/Mlong=N^(3 beta-3/2).
# Exponents of the five displayed H terms (in powers of the Goldbach N):
h1=(F(9,32),F(-3,16))
h2=(F(5,32),F(-1,8))
h3=(F(4,5),F(-1,2))
h4=(F(13,9),F(-11,12))
h5=(F(2,15),F(-1,10))  # = -nu/15
for i,h in enumerate([h1,h2,h3,h4],1):
    a=h5[0]-h[0]; b=h5[1]-h[1]
    check_positive_on_interval(a,b,f'BP h5-h{i}')
E_BP=lambda b: F(49,30)*b + F(3,20)
assert E_BP(lo) == F(13,12) > 1
assert F(51,98) < lo      # optimistic BP threshold

print('G773 exponent audit: PASS')
print('Irving endpoint E(4/7)=', lin(F(7,2),F(-1),lo))
print('BC thresholds:', F(23,44), F(9,16))
print('Wright-I optimistic threshold:', F(33,64), 'E(4/7)=', E_W(lo))
print('BP optimistic threshold:', F(51,98), 'E(4/7)=', E_BP(lo))
print('Certified beyond-4/7 extension from audited theorems: EMPTY')
