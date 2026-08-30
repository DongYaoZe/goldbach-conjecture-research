import math, platform

N=10**12
eps=0.01
z=N**(0.25-eps)
ps=[761,769,773,787]

def isprime(n):
    if n<2: return False
    d=2
    while d*d<=n:
        if n%d==0: return False
        d += 1 if d==2 else 2
    return True

a=math.prod(ps)

def Lambda(r):
    return r+1-math.log(4/(1+3**(-r)))/math.log(3)

print('python', platform.python_version())
print('N',N,'eps',eps,'z',repr(z))
print('primes',ps,'prime_checks',[isprime(p) for p in ps])
print('a',a,'a<N',a<N,'all_p>z',all(p>z for p in ps),'Omega(a)=4')
print('plain_s_at_z=N^(1/4-eps), level exponent 1/2:',0.5/(0.25-eps))
print('s_target_z=N^(1/2), BV exponent 1/2:',0.5/0.5)
print('s_target_z=N^(1/2), full exponent 1:',1/0.5)
for r in (2,3,4):
    lam=Lambda(r)
    print(f'Lambda_{r}={lam:.12f}, reciprocal={1/lam:.12f}')
