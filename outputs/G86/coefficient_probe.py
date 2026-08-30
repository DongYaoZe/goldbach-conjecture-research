from itertools import combinations

terms = {
    'H[d=m,k=1]': (1,1,1),
    'H[d=p2p3,k=p1]': (0,-1,-1),
    'H[d=p1p3,k=p2]': (-1,0,-1),
    'H[d=p1p2,k=p3]': (-1,-1,0),
    'H[d=p3,k=p1p2]': (0,0,1),
}
low_names = {'H[d=m,k=1]','H[d=p2p3,k=p1]','H[d=p1p3,k=p2]'}
mut_names = {'H[d=p1p2,k=p3]','H[d=p3,k=p1p2]'}
s1 = {'S1[d=p1]': (1,0,0), 'S1[d=p2]': (0,1,0)}

def add(vs):
    vs=list(vs)
    return tuple(sum(x[i] for x in vs) for i in range(3))

def show(v):
    names=('L1','L2','L3')
    return ' '.join(f'{c:+d}{n}' for c,n in zip(v,names) if c) or '0'

Htot=add(terms.values()); lowk=add(terms[n] for n in low_names); mut=add(terms[n] for n in mut_names); s1tot=add(s1.values())
print('High terms (Li=log pi):')
for k,v in terms.items(): print(f'  {k:24s} {v} = {show(v)}')
print('H_total:', Htot, '=', show(Htot))
print('Route053 low-complement:', lowk, '=', show(lowk))
print('Route053 mutual-high:', mut, '=', show(mut))
print('S1 low-divisors:', s1tot, '=', show(s1tot))

single_p3=terms['H[d=p3,k=p1p2]']
semi=terms['H[d=p1p2,k=p3]']
print('\nNEW HIGH-SIDE CROSS-SECTOR CANCELLATION:')
print('  low-complement + H[d=p3,k=p1p2] =', add([lowk,single_p3]), '=', show(add([lowk,single_p3])))
print('  sole remaining high term = H[d=p1p2,k=p3] =', semi, '=', show(semi))
print('  hence H_total remains', Htot, '=', show(Htot))
print('\nRoute053 alternative partition:')
print('  mutual-high =', mut, '=', show(mut), '; low-complement =', lowk, '=', show(lowk))
print('  their sum is again', add([mut,lowk]), '=', show(add([mut,lowk])))
print('The +L3 vertex can be spent either in reciprocal pairing or in cancelling low-complement, not both.')

print('\nFull S1 reconstruction check (circular if used as closure):')
print('  H_total + S1 =', add([Htot,s1tot]), '=', show(add([Htot,s1tot])))
print('  mutual + S1 =', add([mut,s1tot]), '=', show(add([mut,s1tot])), 'which also cancels low-complement only by completing the full divisor identity.')

print('\nAll high-only +L3 subsets:')
items=list(terms.items())
for r in range(1,len(items)+1):
    for comb in combinations(items,r):
        if add(v for _,v in comb)==(0,0,1):
            print(' ', [k for k,_ in comb])
