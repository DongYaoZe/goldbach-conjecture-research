from fractions import Fraction
from itertools import combinations

WINDOWS=[(Fraction(0),Fraction(1,32)),(Fraction(1,4),Fraction(9,32))]

def oriented(s):
    return min(s,1-s)

def audit(label, vals):
    names=list(vals)
    print(f'[{label}] sum =', sum(vals.values()))
    seen=[]
    for r in range(1,len(names)):
        for S in combinations(names,r):
            s=sum(vals[n] for n in S)
            o=oriented(s)
            if o<=Fraction(1,2):
                seen.append((S,s,o))
    uniq=sorted(set(o for _,_,o in seen))
    print('oriented subset exponents:', [float(x) for x in uniq])
    for x in uniq:
        hit=any(lo<x<hi for lo,hi in WINDOWS)
        print(' ',x,float(x),'MainPropHit=',hit)
    print('2+2 pairings (canonical complements):')
    done=set()
    for S in combinations(names,2):
        T=tuple(n for n in names if n not in S)
        key=tuple(sorted((tuple(sorted(S)),tuple(sorted(T)))))
        if key in done: continue
        done.add(key)
        s=sum(vals[n] for n in S)
        print(' ',S,'|',T,'=',float(s),'|',float(1-s),'root distance=',float(abs(s-Fraction(1,2))))
    print()

center={'L':Fraction(9,50),'H1':Fraction(9,50),'H2':Fraction(8,25),'H3':Fraction(8,25)}
# interior certificate inside G63 box, chosen off every root-pairing hyperplane
witness={'L':Fraction(179,1000),'H1':Fraction(182,1000),'H2':Fraction(319,1000),'H3':Fraction(320,1000)}
audit('center',center)
audit('off-root witness',witness)

print('[Maynard Triple at separated balanced root] residual threshold < 1/8 (before log^-C).')
print('center Lambda =',float(center['L']),'witness Lambda =',float(witness['L']))
print('[DoubleDivisor] best legal choice displays two H slots; residual Lambda + smallest remaining H')
for label,vals in [('center',center),('witness',witness)]:
    hs=[vals['H1'],vals['H2'],vals['H3']]
    best=vals['L']+min(hs)
    print(label,'best residual=',float(best),'vs root zero-slack ceiling 1/4')

print('\n[2+2 character-Cauchy optimistic log budget]')
print('Let delta_gap ~ L^(eta-1). Lambda-H energy diagonal >= Q*L*delta_gap; H-H energy diagonal >= Q*delta_gap^2.')
print('Per-q Cauchy scale >= Q*L^(1/2)*delta_gap^(3/2) = Q*L^(-1+3eta/2).')
print('# balanced semiprime q ~ Q/L^2; Route006 log q contributes L.')
print('Total endpoint scale = x*L^(-2+3eta/2).')
for eta in [Fraction(1,10),Fraction(1,100),Fraction(0)]:
    e=-2+Fraction(3,2)*eta
    print(' eta=',float(eta),'L exponent=',float(e),e)
print('For polylog y=L^C, delta_gap~(log L)/L, giving x*(log L)^(3/2)/L^2.')
print('Even ideal constant lower cutoff delta_gap~1/L gives only O(x/L^2), not little-o, before any cross-energy losses.')

print('\n[G59 restored fixed-modulus Kloosterman comparison]')
need=Fraction(1,5); pas=Fraction(1,60); headline=Fraction(11,240); bp=Fraction(11,640)
for name,d in [('Pascadi actual optimistic',pas),('grant c^-1/12 headline',headline),('grant c^-1/32 headline',bp)]:
    print(name,'saving=',float(d),'remaining gap=',float(need-d),need-d)
