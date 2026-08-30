from math import gcd

# Finite audit of the reduced-ratio diagonal mechanism used in G490.
# If r exceeds every cross-product s_i h_j, then
# s1*h2 == s2*h1 (mod r) implies integer equality; if both fractions
# s_i/h_i are reduced, uniqueness forces the same pair.

def diagonal_test(S,H):
    pairs=[(s,h) for s in range(S,2*S) for h in range(H,2*H) if gcd(s,h)==1]
    r=max(s*h for s,h in pairs)+1
    bad=[]
    for s1,h1 in pairs:
        for s2,h2 in pairs:
            if (s1*h2-s2*h1)%r==0 and (s1,h1)!=(s2,h2):
                bad.append(((s1,h1),(s2,h2),r))
                return bad
    return bad

for S,H in [(3,4),(5,6),(8,5),(10,9),(12,7)]:
    bad=diagonal_test(S,H)
    print(f"S={S} H={H}: {'PASS' if not bad else 'FAIL'} {bad[:1]}")

# Show why (s,h)=1 is structurally necessary.
found=None
for s1 in range(2,10):
    for h1 in range(2,10):
        for s2 in range(2,10):
            for h2 in range(2,10):
                if (s1,h1)!=(s2,h2) and s1*h2==s2*h1:
                    if gcd(s1,h1)>1 or gcd(s2,h2)>1:
                        found=((s1,h1),(s2,h2))
                        break
            if found: break
        if found: break
    if found: break
print("nonreduced equality collision:",found)

# Show why a genuine size margin is necessary: once products wrap modulo r,
# reduced off-diagonal pairs can collide.
found=None
for S in range(2,12):
    for H in range(2,12):
        pairs=[(s,h) for s in range(S,2*S) for h in range(H,2*H) if gcd(s,h)==1]
        for r in range(3,80):
            for i,(s1,h1) in enumerate(pairs):
                for s2,h2 in pairs[i+1:]:
                    if gcd(s1*h1*s2*h2,r)==1 and (s1*h2-s2*h1)%r==0 and s1*h2!=s2*h1:
                        found=(S,H,r,(s1,h1),(s2,h2),s1*h2,s2*h1)
                        break
                if found: break
            if found: break
        if found: break
    if found: break
print("modular off-diagonal without size barrier:",found)
