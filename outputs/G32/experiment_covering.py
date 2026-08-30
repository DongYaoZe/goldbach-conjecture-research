from math import prod

X = 50_000
Z_BOUNDS = [7, 13, 29, 53, 97]

def sieve(n):
    is_p = bytearray(b'\x01')*(n+1)
    is_p[:2] = b'\x00\x00'
    for p in range(2, int(n**0.5)+1):
        if is_p[p]:
            is_p[p*p:n+1:p] = b'\x00' * (((n-p*p)//p)+1)
    return [i for i in range(2,n+1) if is_p[i]], is_p

primes, is_p = sieve(X)
odd_primes = [p for p in primes if p>2]
q_all = [p for p in primes if 2 < p <= max(Z_BOUNDS)]

def crt_pair(a, m, b, q):
    # m,q coprime
    t = ((b-a) * pow(m, -1, q)) % q
    return a + m*t, m*q

lines=[]
lines.append(f"prime horizon X={X}, odd primes={len(odd_primes)}")
for Z in Z_BOUNDS:
    uncovered=set(odd_primes)
    chosen=[]
    for q in [r for r in q_all if r<=Z]:
        counts={a:0 for a in range(q)}
        for p in uncovered:
            counts[p%q]+=1
        a=max(counts, key=lambda r:(counts[r],-r))
        hit={p for p in uncovered if p%q==a}
        uncovered-=hit
        chosen.append((q,a,len(hit)))
    # CRT N == 0 mod 2 and N == a mod q
    n0,m=0,2
    for q,a,_ in chosen:
        n0,m=crt_pair(n0,m,a,q)
    phi=m//2
    for q,_,_ in chosen:
        phi=phi//q*(q-1)
    A=prod((q-1 if a==0 else q-2) for q,a,_ in chosen)
    surv_frac=A/phi
    lines.append("\nZ=%d, q_count=%d"%(Z,len(chosen)))
    lines.append("chosen="+", ".join(f"{q}:{a}(hit {h})" for q,a,h in chosen))
    lines.append(f"uncovered={len(uncovered)} ({len(uncovered)/len(odd_primes):.6f} of odd primes <=X)")
    lines.append(f"M digits={len(str(m))}, least CRT representative digits={len(str(n0)) if n0 else 1}")
    lines.append(f"avoiding reduced classes A={A}; A/phi(M)={surv_frac:.6e}")
    lines.append(f"M^5 digits={len(str(m**5))}")
    lines.append("first_uncovered="+str(sorted(uncovered)[:20]))

# Verify exact local pair-density identity for small z and several even N.
lines.append("\nExact local-density checks")
for Z in [7,13]:
    qs=[p for p in primes if p<=Z]
    M=prod(qs)
    for N in [100, 102, 110, 126, 130]:
        brute=sum(1 for a in range(M) if all(a%q!=0 and (N-a)%q!=0 for q in qs))
        formula=1
        for q in qs:
            if q==2:
                formula*=1
            elif N%q==0:
                formula*=q-1
            else:
                formula*=q-2
        lines.append(f"Z={Z} N={N} M={M} brute={brute} formula={formula} match={brute==formula}")

open('outputs/G32/experiment_covering.txt','w',encoding='utf-8').write('\n'.join(lines)+'\n')
print('\n'.join(lines))

