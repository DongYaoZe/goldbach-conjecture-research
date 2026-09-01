from pathlib import Path
import math

# Diagnostic only: verifies the scale algebra used in G784.
# It is not a proof of the asymptotic theorem.

def scales(logN, D=20.0):
    L=logN
    ell=math.log(L)
    # worst global order log q ~ sqrt(L); representative constant 1
    logq=math.sqrt(L)
    logH=D*ell
    Dstar=10*logq+math.log(2.0)+logH+107.0
    delta=L**(-73/100)
    return ell, Dstar, delta*Dstar

samples=[1e6,1e10,1e20,1e40,1e80]
vals=[]
for L in samples:
    ell,Dstar,prod=scales(L)
    vals.append(prod)
    print(f'L={L:.1e} ell={ell:.6g} delta*Dstar={prod:.6g}')

# The asymptotic exponent is -73/100+1/2=-23/100.
assert abs((-73/100+1/2)-(-23/100)) < 1e-12
assert vals[-1] < vals[-2] < vals[-3]

# Algebraic corridor equivalence:
# Delta ~ min(1/ell, ell/D*) => ell/Delta ~ max(ell^2,D*).
for ell,Dstar in [(5,30),(10,500),(20,100),(30,5000)]:
    d=min(1/ell, ell/Dstar)
    lhs=ell/d
    rhs=max(ell**2,Dstar)
    assert abs(lhs-rhs) <= 1e-10*max(1,rhs)
print('PASS corridor algebra ell/Delta=max(ell^2,D*)')

# Euler split diagnostic: with epsilon <= .2/ell and p>L^2,
# p^{-1+epsilon} <= exp(.4)L^{-2}.
for L in [1e3,1e6,1e12,1e30]:
    ell=math.log(L)
    eps=0.2/ell
    bound=(L**2)**(-1+eps)
    ref=math.exp(0.4)*L**-2
    assert bound <= ref*(1+1e-12)
print('PASS large-prime Euler-factor split bound')

print('G784 DIAGNOSTIC PASS')


# Primary-source attachment diagnostics.
from hashlib import sha256
base=Path(__file__).resolve().parent
benli=base/'sources'/'benli_src'/'main-arxiv-v3.tex'
text=benli.read_text(encoding='utf-8')
assert r'c_1 = 10' in text and r'c_2 = 1' in text and r'c_3 = 107' in text
assert r'c_4 = \frac{1}{16}' in text
assert r'\begin{lemma} \label{lem:Phragmen}' in text
assert sha256(benli.read_bytes()).hexdigest().upper() == '01059A1A6BAADF97F740F2DFDF5651B4ADD5A796F35C38AC7484EBDAD4B4012F'
tt=base/'sources'/'tt_sieve.tex'
ttxt=tt.read_text(encoding='utf-8')
assert "\\frac{1}{L'(\\beta,\\chi_\\Siegel)} \\ll 1" in ttxt
assert sha256(tt.read_bytes()).hexdigest().upper() == 'C5D099FA00638E27E4AD3AD6702EE328322E36E5BE392539953BD447E99B2D93'
print('PASS cached primary-source constants and hashes')
