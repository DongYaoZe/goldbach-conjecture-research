from math import prod, log, sqrt

def primes_below(n):
    ps=[]
    for x in range(2,n):
        ok=True
        for p in ps:
            if p*p>x: break
            if x%p==0:
                ok=False; break
        if ok: ps.append(x)
    return ps

def spectrum(P):
    ps=primes_below(P)
    vals=[(1,1.0)]
    for p in ps:
        vals += [(q*p,w/(p-1)) for q,w in vals.copy()]
    total=sum(w for q,w in vals)
    cp=prod(p/(p-1) for p in ps)
    elog=sum(log(p)/p for p in ps)
    varlog=sum((1/p)*(1-1/p)*(log(p)**2) for p in ps)
    rows=[]
    for a in (0.5,1,2,4):
        Q=P**a
        e=sum(w for q,w in vals if q<=Q)
        rows.append((a,Q,e/total))
    return ps,total,cp,elog,varlog,rows

print('Exact denominator-energy distribution for periodic Cramer model')
for P in (11,17,23,31,43,47):
    ps,total,cp,elog,varlog,rows=spectrum(P)
    print(f'P={P:2d}, #primes={len(ps):2d}, total_energy={total:.8f}, C_P={cp:.8f}, E(log q)={elog:.4f}, sd(log q)={sqrt(varlog):.4f}')
    print('  cumulative energy fractions:', ', '.join(f'q<=P^{a:g}: {frac:.4f}' for a,Q,frac in rows))
