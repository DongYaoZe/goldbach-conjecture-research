from __future__ import annotations
import cmath, math, random


def gauge_checks():
    rng=random.Random(919)
    for _ in range(500):
        I=complex(rng.uniform(-2,2),rng.uniform(-2,2))
        V=complex(rng.uniform(-2,2),rng.uniform(-2,2))
        S=complex(rng.uniform(-2,2),rng.uniform(-2,2))
        M=complex(rng.uniform(-2,2),rng.uniform(-2,2))
        lhs=I-V
        rhs=(I-M*V)+(M-1)*V
        assert abs(lhs-rhs)<1e-12
        main=(S-M)*V+(M-1)*V
        assert abs(main-(S-1)*V)<1e-12


def resonance_checks():
    checked=0
    for s in range(2,40):
        for b in range(1,s):
            if math.gcd(b,s)!=1: continue
            for d in range(1,80):
                # e_s(b*d*t) is principal for every t iff s divides b*d;
                # gcd(b,s)=1, so this is exactly s|d. Use integer arithmetic.
                principal=all((b*d*t) % s == 0 for t in range(s))
                assert principal==(d%s==0)
                checked+=1
    return checked


def euler_ratio_checks():
    # finite version of the ratio in (919.29)-(919.30)
    primes=[2,3,5,7,11,13]
    for p in primes:
        total=1.0
        for ell in primes:
            total*=1-1/(ell*ell)
        reson=(-1/(p*p))
        for ell in primes:
            if ell!=p: reson*=1-1/(ell*ell)
        ratio=abs(reson/total)
        assert abs(ratio-1/(p*p-1))<1e-12


def abel_sampling_checks():
    # Smooth finite sequences: discrepancy should stay O(BV), not grow like interval length.
    worst=0.0
    for H in [200,500,1000,2000]:
        f=[math.exp(-((m-0.55*H)/(0.22*H))**2)*(1+0.2*math.sin(2*math.pi*m/H)) for m in range(1,H+1)]
        bv=max(abs(x) for x in f)+sum(abs(f[i+1]-f[i]) for i in range(len(f)-1))
        total=sum(f)
        for d in range(1,31):
            sub=sum(f[m-1] for m in range(d,H+1,d))
            disc=abs(sub-total/d)
            worst=max(worst,disc/(bv+1e-30))
            assert disc <= 3.1*bv
    return worst


def zero_mean_slow_test_check():
    # Finite Fourier analogue: sum c_h=0 does not force pairing with nonconstant U to vanish.
    M=64
    w=[0j]*M
    # w[0]=0 makes the full Fourier coefficient sum zero exactly.
    for j in range(8,20):
        w[j]=1+0.1*j
    c=[]
    for h in range(M):
        c.append(sum(w[j]*cmath.exp(-2j*math.pi*h*j/M) for j in range(M)))
    assert abs(sum(c))<1e-9
    # Choose a slow nonconstant Fourier test whose frequency meets the support of w.
    U=[1+0.35*math.cos(2*math.pi*8*h/M) for h in range(M)]
    pairing=sum(c[h]*U[h] for h in range(M))/M
    assert abs(pairing)>1e-3
    return abs(pairing)


if __name__=='__main__':
    gauge_checks()
    rc=resonance_checks()
    euler_ratio_checks()
    worst=abel_sampling_checks()
    pairing=zero_mean_slow_test_check()
    print('gauge random cases=500')
    print('resonance cases=',rc)
    print('worst Abel discrepancy/BV ratio=',worst)
    print('zero-mean nonconstant pairing=',pairing)
    print('G919 CHECKER PASS')
