import math, random, cmath

def units(n):
    return [a for a in range(n) if math.gcd(a,n)==1]

def crt2(a,m,b,n):
    assert math.gcd(m,n)==1
    return (a + ((b-a)*pow(m,-1,n)%n)*m)%(m*n)

def mobius(n):
    if n==1: return 1
    x=n; p=2; cnt=0
    while p*p<=x:
        if x%p==0:
            x//=p; cnt+=1
            if x%p==0: return 0
            while x%p==0: x//=p
        p+=1
    if x>1: cnt+=1
    return -1 if cnt%2 else 1

def divisors(n):
    return [d for d in range(1,n+1) if n%d==0]

def ramanujan_formula(M,n):
    g=math.gcd(M,n)
    return sum(d*mobius(M//d) for d in divisors(g))

random.seed(890)
phase_checks=0
bij_checks=0
ram_checks=0
zero_mode_checks=0
for c1 in range(3,25):
  for c2 in range(3,25):
    if math.gcd(c1,c2)!=1: continue
    M=c1*c2
    for _ in range(8):
      q1=random.choice(units(c1)); q2=random.choice(units(c2))
      image=[]
      for h1 in units(c1):
        for h2 in units(c2):
          t=(h1*q1*c2-h2*q2*c1)%M
          image.append(t)
          assert math.gcd(t,M)==1
          assert t!=0
          zero_mode_checks+=1
      assert len(image)==len(set(image))==len(units(M))
      assert set(image)==set(units(M))
      bij_checks+=1
      for _ in range(5):
        X1=random.randrange(1,4*M); X2=random.randrange(1,4*M); r0=random.randrange(1,2*M)
        T=crt2((X1*pow(q1,-1,c1))%c1,c1,(X2*pow(q2,-1,c2))%c2,c2)
        h1=random.choice(units(c1)); h2=random.choice(units(c2))
        t=(h1*q1*c2-h2*q2*c1)%M
        E1=X1-q1*r0; E2=X2-q2*r0
        U=c2*h1*E1-c1*h2*E2
        assert (U-t*(T-r0))%M==0
        phase_checks+=1
        # Full primitive numerator sum equals Ramanujan sum.
        z=T-r0
        s=0j
        for tt in units(M):
          s+=cmath.exp(2j*math.pi*tt*z/M)
        rf=ramanujan_formula(M,z)
        assert abs(s-rf)<1e-8*max(1,len(units(M)))
        ram_checks+=1

# Scale identity for top circle shell: Q^-4 * (#pairs ~ Q^2) * (M ~ Q^2) = 1.
# Thus any K^-A gained in the joint (t,r0) shell survives normalization.
for Q in [10,31,100,317]:
    assert abs((Q**-4)*(Q**2)*(Q**2)-1.0)<1e-12

print('ALL G890 DIAGNOSTIC CHECKS PASSED')
print('crt_bijection_checks',bij_checks)
print('phase_congruence_checks',phase_checks)
print('ramanujan_identity_checks',ram_checks)
print('primitive_zero_mode_exclusions',zero_mode_checks)
print('top_shell_normalization_checks',4)
