from math import gcd


def mobius(n):
    if n <= 0:
        raise ValueError(n)
    x=n; cnt=0; p=2
    while p*p <= x:
        if x%p==0:
            x//=p; cnt+=1
            if x%p==0:
                return 0
            while x%p==0:
                x//=p
        p += 1 if p==2 else 2
    if x>1: cnt+=1
    return -1 if cnt%2 else 1


def liouville(n):
    if n <= 0:
        raise ValueError(n)
    x=n; cnt=0; p=2
    while p*p <= x:
        while x%p==0:
            x//=p; cnt+=1
        p += 1 if p==2 else 2
    if x>1: cnt+=1
    return -1 if cnt%2 else 1


def crt_residue(alpha,beta,p,q,X0,Y0,first=True):
    mod=p*q
    if mod==1: return 0
    for r in range(mod):
        X=X0+beta*r; Y=Y0-alpha*r
        if first:
            if X%p==0 and Y%q==0: return r
        else:
            if X%q==0 and Y%p==0: return r
    raise AssertionError(('no residue',alpha,beta,p,q,X0,Y0,first))

cases=0
lightcone=0
residue_checks=0
sign_checks=0
max_cases=35000

for a in range(1,6):
  for k in range(1,8):
    for g in range(1,5):
      for h in range(1,5):
        alpha=k*g; beta=a*h
        if gcd(alpha,beta)!=1: continue
        for c2 in range(12,181):
            pts=[]
            for X in range(1,c2//alpha+1):
                rem=c2-alpha*X
                if rem<=0 or rem%beta: continue
                Y=rem//beta
                E=g*X; n=h*Y
                if mobius(E)==0 or mobius(n)==0: continue
                if gcd(E,n)!=1: continue
                pts.append((X,Y))
            if len(pts)<2: continue
            X0,Y0=pts[0]
            for i,(X,Y) in enumerate(pts):
              for Xp,Yp in pts[i+1:]:
                E=g*X; Ep=g*Xp; n=h*Y; np=h*Yp
                if any(mobius(z)==0 for z in (E,Ep,n,np)): continue
                if gcd(E,Ep)!=g or gcd(n,np)!=h: continue
                if gcd(E,n)!=1 or gcd(Ep,np)!=1: continue
                p=gcd(E,np); q=gcd(Ep,n)
                if gcd(p,q)!=1 or gcd(g,h)!=1: continue
                if any(gcd(u,v)!=1 for u,v in ((g,p),(g,q),(h,p),(h,q))): continue
                if gcd(p*q,alpha*beta*c2)!=1: continue
                if E%(g*p) or Ep%(g*q) or n%(h*q) or np%(h*p): continue
                A=E//(g*p); B=Ep//(g*q); C=n//(h*q); D=np//(h*p)
                if any(mobius(z)==0 for z in (A,B,C,D)): continue
                vals=(A,B,C,D)
                if any(gcd(vals[ii],vals[jj])!=1 for ii in range(4) for jj in range(ii+1,4)): continue

                # two swapped fixed-target representations
                assert alpha*p*A + beta*q*C == c2
                assert alpha*q*B + beta*p*D == c2
                dx=q*B-p*A; dy=p*D-q*C
                assert dx%beta==0 and dy%alpha==0
                s=dx//beta
                assert dy == -alpha*s
                assert Xp-X == beta*s
                assert Yp-Y == -alpha*s
                assert X*Yp-Xp*Y == -c2*s
                assert p*p*A*D-q*q*B*C == -c2*s

                # sign tensorization and primitive Liouville packet
                lhs=mobius(E)*mobius(Ep)*mobius(n)*mobius(np)
                rhs=mobius(A)*mobius(C)*mobius(B)*mobius(D)
                assert lhs==rhs
                M=X*Yp
                assert M==p*p*A*D
                assert M+c2*s==Xp*Y==q*q*B*C
                assert liouville(M)*liouville(M+c2*s)==rhs
                sign_checks += 1

                # common target-line coordinates: determinant=difference, root=sum
                assert (X-X0)%beta==0 and (Y0-Y)%alpha==0
                assert (Xp-X0)%beta==0 and (Y0-Yp)%alpha==0
                v=(X-X0)//beta; vp=(Xp-X0)//beta
                assert Y==Y0-alpha*v and Yp==Y0-alpha*vp
                assert s==vp-v
                P=alpha*beta
                z=alpha*X-beta*Yp
                zbase=alpha*X0-beta*Y0
                assert z==zbase+P*(v+vp)
                Cminus=c2-P*s
                assert Cminus==alpha*X+beta*Yp
                assert Cminus*Cminus-4*P*M==z*z
                lightcone += 1

                # C4 divisibility chooses one residue class mod pq at each endpoint
                r0=crt_residue(alpha,beta,p,q,X0,Y0,True)
                r1=crt_residue(alpha,beta,p,q,X0,Y0,False)
                mod=p*q
                assert (v-r0)%mod==0 and (vp-r1)%mod==0
                t=(v-r0)//mod; u=(vp-r1)//mod
                A0=(X0+beta*r0)//p; C0=(Y0-alpha*r0)//q
                B0=(X0+beta*r1)//q; D0=(Y0-alpha*r1)//p
                assert A==A0+beta*q*t
                assert C==C0-alpha*p*t
                assert B==B0+beta*p*u
                assert D==D0-alpha*q*u
                assert s==(r1-r0)+mod*(u-t)
                assert z==(zbase+P*(r0+r1))+P*mod*(t+u)
                residue_checks += 1

                cases += 1
                if cases>=max_cases: break
              if cases>=max_cases: break
            if cases>=max_cases: break
        if cases>=max_cases: break
      if cases>=max_cases: break
    if cases>=max_cases: break
  if cases>=max_cases: break

assert cases>1000, cases
print(f'PASS C4 swapped-target factorization cases={cases}')
print(f'PASS sign tensorization cases={sign_checks}')
print(f'PASS light-cone sum/difference coordinate cases={lightcone}')
print(f'PASS endpoint residue-class linearization cases={residue_checks}')
print('ALL_G836_DIAGNOSTIC_CHECKS_PASSED')