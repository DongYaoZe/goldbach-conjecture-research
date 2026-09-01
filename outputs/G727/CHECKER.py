from math import gcd, sqrt, pi, cos, sin
import cmath


def egcd(a,b):
    if b == 0:
        return (a,1,0)
    g,x,y = egcd(b,a%b)
    return g,y,x-(a//b)*y

def inv(a,m):
    g,x,_=egcd(a%m,m)
    assert g==1
    return x%m

def e_q(x,q):
    return cmath.exp(2j*pi*(x%q)/q)

def leg(a,p):
    a%=p
    if a==0:return 0
    x=pow(a,(p-1)//2,p)
    return 1 if x==1 else -1

def eps(p):
    return 1 if p%4==1 else 1j

# 1. Independent H4 discriminant/root-lattice algebra checks.
cases=0
for a in range(1,7):
  for k in range(1,8):
    if gcd(a,k)!=1: continue
    for g in range(1,5):
      if gcd(a,g)!=1: continue
      for h in range(1,5):
        if gcd(g,h)!=1 or gcd(k,h)!=1: continue
        for X in range(1,9):
          for Y in range(3,12):
            for s in range(1,3):
              Yp=Y-k*g*s
              if Yp<=0: continue
              Xp=X+a*h*s
              c2=k*g*X+a*h*Y
              assert k*g*Xp+a*h*Yp==c2
              P=a*k*g*h
              M=X*Yp
              z=k*g*X-a*h*Yp
              Cminus=c2-P*s
              disc=Cminus*Cminus-4*P*M
              assert disc==z*z
              assert k*g*X*X+(P*s-c2)*X+a*h*M==0
              assert (Cminus+z)==2*k*g*X
              assert (Cminus-z)==2*a*h*Yp
              H=2*P
              # legal z is unique modulo 2P from the two divisibility congruences
              sols=[]
              for zz in range(H):
                if (Cminus+zz)%(2*k*g)==0 and (Cminus-zz)%(2*a*h)==0:
                    sols.append(zz)
              assert len(sols)==1 and z%H==sols[0]
              cases += 1
print('quadratic_discriminant_and_root_lattice=PASS', cases)

# 2. Prime-modulus Poisson/Gauss -> Salie transform identity on the legal lattice.
# K = (1/q) sum_a* e_q(a A) sum_r e_q(a(z0+H r)^2 + nu r)
# equals eps/sqrt(q)*e_q(-nu*z0/H) sum_a* chi(a)e_q(aA - inv(4H^2)*inv(a)*nu^2).
checks=0
for q in [5,7,11,13,17,19,23,29,31]:
  for H in [2,3,4,6,8,10]:
    if gcd(H,q)!=1: continue
    for z0 in [0,1,2,5]:
      for A in [1,2,4,7,11]:
        for nu in [0,1,2,3]:
          lhs=0j
          for aa in range(1,q):
            if gcd(aa,q)!=1: continue
            inner=sum(e_q(aa*(z0+H*r)**2 + nu*r,q) for r in range(q))
            lhs += e_q(aa*A,q)*inner/q
          invH=inv(H,q)
          inv4H2=inv(4*H*H,q)
          sal=0j
          for aa in range(1,q):
            sal += leg(aa,q)*e_q(aa*A - inv(aa,q)*inv4H2*nu*nu,q)
          rhs=eps(q)/sqrt(q)*e_q(-nu*z0*invH,q)*sal
          assert abs(lhs-rhs) < 2e-8, (q,H,z0,A,nu,lhs,rhs)
          checks += 1
print('prime_lattice_poisson_to_salie=PASS', checks)

# 3. Zero dual frequency reduces to a quadratic character for prime q.
zero=0
for q in [5,7,11,13,17,19,23,29,31]:
  for A in range(1,q):
    sal=sum(leg(aa,q)*e_q(aa*A,q) for aa in range(1,q))
    normalized=eps(q)/sqrt(q)*sal
    # tau(chi)=eps(q)*sqrt(q), so eps(q)/sqrt(q)*tau*chi(A)=eps(q)^2 chi(A).
    target=(eps(q)**2)*leg(A,q)
    assert abs(normalized-target)<2e-8
    zero += 1
print('zero_frequency_quadratic_character=PASS', zero)

# 4. C4 radicand is literally a shifted product trace-function argument.
# M=p^2 A D gives Dscr=C_-^2-4P p^2 A D = a0*(A D)+b0.
for P in [2,3,5,7]:
  for p in [1,2,3]:
    for Cm in [5,8,13]:
      for A in [1,2,5]:
        for D in [1,3,7]:
          M=p*p*A*D
          discr=Cm*Cm-4*P*M
          a0=-4*P*p*p; b0=Cm*Cm
          assert discr==a0*A*D+b0
print('C4_shifted_product_radicand=PASS')
print('checks=PASS (diagnostic only)')
