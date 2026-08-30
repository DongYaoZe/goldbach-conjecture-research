from pathlib import Path
import math
root=Path(r'D:\Documents\董耀择\dyz电子资料\2.1数学\5数论\Goldbach conjecture\outputs\G26')

def legendre(a,p):
    a%=p
    if a==0: return 0
    return 1 if pow(a,(p-1)//2,p)==1 else -1

def omega(n):
    c=0; d=2
    while d*d<=n:
        while n%d==0:
            c+=1; n//=d
        d += 1 if d==2 else 2
    if n>1: c+=1
    return c

def isprime(n):
    if n<2: return False
    if n%2==0: return n==2
    d=3
    while d*d<=n:
        if n%d==0:return False
        d+=2
    return True

lines=[]
# Character/Jacobi sanity checks for quadratic character mod p.
for p in [3,5,7,11,13,17,19]:
    chi_minus1=legendre(-1,p)
    for N in range(1,2*p+1):
        J=sum(legendre(a,p)*legendre(N-a,p) for a in range(p))
        if N%p==0:
            expected=chi_minus1*(p-1)
        else:
            # J(chi,chi)=-chi(-1), chi(N)^2=1.
            expected=-chi_minus1
        assert J==expected,(p,N,J,expected)
    lines.append(f'p={p}: character identity verified for N=1..{2*p}')

# Coefficient extraction: [zw] C_N = count of n with Omega(n)=Omega(N-n)=1 = ordered prime pairs.
for N in range(4,201,2):
    coeff=sum(1 for n in range(1,N) if omega(n)==1 and omega(N-n)==1)
    gold=sum(1 for n in range(1,N) if isprime(n) and isprime(N-n))
    assert coeff==gold,(N,coeff,gold)
lines.append('f_z coefficient identity verified for every even N=4..200')
lines.append('These are finite sanity checks only; the identities are proved algebraically in TRACE/RESULT.')
(root/'sanity_check.py').write_text(Path(__file__).read_text(encoding='utf-8'),encoding='utf-8')
(root/'sanity_check.txt').write_text('\n'.join(lines)+'\n',encoding='utf-8')
print('\n'.join(lines))