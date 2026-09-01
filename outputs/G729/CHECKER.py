def liouville_sieve(N):
    lam=[1]*(N+1)
    lam[0]=0
    for p in range(2,N+1):
        prime=True
        for q in range(2,int(p**0.5)+1):
            if p%q==0:
                prime=False; break
        if prime:
            for n in range(p,N+1,p):
                m=n; e=0
                while m%p==0:
                    e+=1; m//=p
                if e%2: lam[n]*=-1
    return lam

MAX=20000
LAM=liouville_sieve(MAX)
def L(n):
    assert 1<=n<=MAX, n
    return LAM[n]

def check_common_discriminant(limit=18):
    cases=root_steps=0
    for a in range(1,5):
      for g in range(1,4):
       for h in range(1,4):
        for k in range(1,5):
         P=a*k*g*h
         for X in range(1,limit):
          for Yp in range(1,limit):
           for s in range(1,4):
            Xp=X+a*h*s; Y=Yp+k*g*s
            c2=k*g*Xp+a*h*Yp
            Cminus=c2-P*s; Cplus=c2+P*s
            z=k*g*X-a*h*Yp
            assert Cminus-z==2*a*h*Yp
            assert Cminus+z==2*k*g*X
            assert Cplus-z==2*a*h*Y
            assert Cplus+z==2*k*g*Xp
            M=X*Yp
            assert Cminus*Cminus-z*z==4*P*M
            assert Cplus*Cplus-z*z==4*P*(M+c2*s)
            lhs=L(M)*L(M+c2*s)
            four=L(Cminus-z)*L(Cminus+z)*L(Cplus-z)*L(Cplus+z)
            assert lhs==four
            T=2*c2; x=Cminus-z; H=2*P*s
            R=lambda u: L(u)*L(T-u)
            assert min(x,T-x,x+H,T-x-H)>0
            assert four==R(x)*R(x+H)
            cases+=1
            if X+a*h<limit and Yp-k*g>0:
                z1=k*g*(X+a*h)-a*h*(Yp-k*g)
                assert z1-z==2*P
                root_steps+=1
    return cases,root_steps

def check_nonmultiplicative_reflection():
    cases=0; witness=None
    for T in range(20,100):
      R=lambda u: L(u)*L(T-u)
      for p in (2,3,5,7):
       for n in range(1,(T-1)//p+1):
        assert R(p*n)*R(n)==-L(T-p*n)*L(T-n)
        cases+=1
        if witness is None and R(p*n)!=R(p)*R(n):
            witness=(T,p,n,R(p*n),R(p)*R(n))
    assert witness is not None
    return cases,witness

if __name__=='__main__':
    c,r=check_common_discriminant()
    n,w=check_nonmultiplicative_reflection()
    print(f'PASS common-discriminant reflection-autocorrelation cases={c}')
    print(f'PASS root-lattice Toeplitz step cases={r}')
    print(f'PASS reflection multiplicative-ratio identity cases={n}')
    print('NONMULTIPLICATIVE witness T,p,n,R(pn),R(p)R(n)=',w)
