# G1074 TRACE

Date: 2026-09-02
Logical session: `s_8aa41ea147bfa9ba75450dbb`

## Task

`tasks/G1074.md` asks for a search of the repaired I30 orbital geometry for a **large genuine physical subfamily with a canonical common ordinary integer discriminant** meeting G951's moving-conductor large-sieve threshold, with exact fiber sizes. If that theorem fails, return the sharpest exact obstruction and weakest sufficient successor theorem.

Hard constraints obeyed:

- one fixed adversarial sufficiently large even target `N`;
- no target averaging;
- no reuse of Möbius/kappa/root-number/orientation signs after positivity;
- no Lean/lake;
- no push;
- writes confined to `outputs/G1074`;
- unfinished sibling results are explicitly marked and not silently promoted.

## Dependency/status gate

Protocol/task:

```text
67fac6d6ac80dd8ba8158a0b240474d182701bcbe4b7fbc4e40ee5d4687e7ad3  00_RESEARCH_PROTOCOL.md
fc32bd9e6f9d355dd9e3db5b026b6bc7047325cf395042e347c12915c737e2ce  tasks/G1074.md
```

Frozen/read-only project inputs used positively:

```text
01ac68604d66a586a18c5d0d99f553868e6923794412924848a25b0625b22493  outputs/G649/RESULT.md
de52267e271b607bfa494ee5a1db74f0af953bb571e27ecc9236f8a1ad5cc3f1  outputs/G792/RESULT.md
8031405dbbefa700a07f460d5320c2698e28ef0d7dfd8dfe114365a7205e09f1  outputs/G838/RESULT.md
b871ee884723054d42eee77839d03057051dd39e31b5e76154f3a50246b629c6  outputs/G886/RESULT.md
c2506e6645501819f123bfe910927d5d2716b08f3862b28d4e40b87daec26439  outputs/G951/RESULT.md
fb30b9da172f7022b6484194eec3b3472e240f220df03d5f80780941d48458a9  outputs/G1009/RESULT.md
95cc65ae605d25b32ad38b78e65382c3890c28abae37dedbb43c5ea0ebe518cf  outputs/G1012/RESULT.md
```

Returned but writable comparison evidence, **not used as positive premises**:

```text
bc5a1fd683d38b6af73e4874dec5f42f24666d15664ec583b00d108bde8efe20  outputs/G1010/RESULT.md
8a37fec8ee8bfca3bb4e0f25a1bca1e42b39ce65018c8218aed5ac0dfbaf936f  synthesis/PARENT_ROUTE_431_I30_wave37_joint_calibration_frontier.md
```

G950 was also observed as writable in the earlier gate and was therefore not required as a positive premise. The negative fixed-`D` dimension theorem proved here is independent of h-weight coherence; it is proved under the stronger favorable assumption that weights could be perfectly flat.

No new external literature theorem is invoked positively by G1074. The only nontrivial counting input in the new proof, `tau(n)=P^{o(1)}` for polynomial-size `n`, is proved elementarily inside `RESULT.md` by separating finitely many small primes from primes with `p^epsilon>=2`. Therefore no new primary-source lookup is needed for the new claim.

## Mathematical trace

### 1. Threshold inherited from G951

Frozen G951 proves a moving-conductor quadratic large-sieve theorem on a block carrying one common ordinary integer discriminant `D`. At top scale `C~P^2`, dual length `H~P`, a relative `C^{-eta}=P^{-2eta}` gain requires weighted effective conductor support

```text
D_cond,eff >= P^(1+2 eta+o(1)).
```

The requested G1074 subfamily must therefore provide **strictly more than one P-length conductor dimension at fixed small D**.

### 2. Most favorable explicit orbital corridor

Frozen G886/G1009 provide the clean equal-slope CRT algebra. For coprime `M1,M2` and

```text
C = M1 M2,
U = M2 (mod M1),
U = M1 (mod M2),
```

one has `U=M1+M2 (mod C)`, and the equal-slope orbit has discriminant class

```text
Delta = 4 U^2 (mod C).
```

G1009 chose the canonical no-wrap lift `D_can=4(M1+M2)^2` and proved fixed `D_can` gives only `O(P)` conductors. The first question in G1074 was whether a **different compatible ordinary representative** of the same residue classes could create a much larger fixed-`D` block.

### 3. New arbitrary-lift congruence reduction

Let one fixed ordinary integer `D` satisfy

```text
D = 4(M1+M2)^2 (mod M1 M2).
```

Reduce modulo each coprime factor. Since `M1+M2=M2 (mod M1)` and `M1+M2=M1 (mod M2)`, exactly

```text
M1 | (4 M2^2 - D),
M2 | (4 M1^2 - D).
```

This step is exact algebra and does not assume the canonical lift.

For fixed `M2~P`, if `4M2^2-D != 0`, every possible `M1~P` divides one polynomial-size integer. For every fixed `B` and `|D|<=P^B`, the elementary divisor bound gives only `P^o(1)` divisors. If `4M2^2-D=0`, fixed positive `D` determines at most one positive `M2`, and that exceptional row has only `O(P)` possible `M1` values. Summing the `O(P)` rows gives

```text
# ordered states at fixed D <= P^(1+o(1)).
```

This is Theorem G1074-A.

### 4. Why polynomial-size D is enough

G1009's inherited lift-size ledger says `|D|=P^rho` requires support exponent

```text
max(2,rho)-1+2 eta.
```

Top conductors have at most `P^(2+o(1))` total distinct values, so sufficiently large `rho` is already unusable by dimension. Every potentially useful G951 fixed-power application therefore lies in a fixed polynomial-size `D` range, exactly the class covered by G1074-A.

### 5. Weighted consequence

For a fixed-`D` block, with G951 notation

```text
D_cond,eff = W_D/(Omega_D mu_D),
Omega_D=max_C W_{D,C},
mu_D>=1,
```

one has

```text
W_D <= (# distinct C) Omega_D,
```

so

```text
D_cond,eff <= # distinct C <= # ordered states <= P^(1+o(1)).
```

This is strictly below `P^(1+2eta)` for every fixed `eta>0`. Thus **all equal-slope fixed-ordinary-D blocks are G951-critical, not just the canonical lift block.**

### 6. Exact canonical fiber

For

```text
Psi(M1,M2)=(M1M2,4(M1+M2)^2),
```

`D` determines the positive sum `S=sqrt(D)/2`, and `M1,M2` are the roots of

```text
X^2-SX+C=0.
```

Hence the unordered pair is unique. The ordered fiber is empty, one point if the roots coincide, or two points if they are distinct. On the clean coprime top image with both factors >1, coincidence is impossible, so every nonempty image fiber has **exactly 2 ordered points**.

### 7. Exact fixed-product four-prime fiber

For `L=p1 p2 p3 p4` squarefree and each conductor constrained to be a product of two primes, an ordered factorization `L=C1C2` is determined by choosing the two primes assigned to `C1`. Therefore the count is exactly

```text
binom(4,2)=6.
```

This matches frozen G1012 and shows again that fixed product modulus has no polynomial factorization entropy.

### 8. Physical attachment attempt

A possible route was to promote the equal-slope CRT corridor from a finite/algebraic clean model to an actual large I30 subfamily. G792 does contain the exact common-base pair pretrace and its physical norm is diagonal in common `k`. However, the one-side test operators and their convolution orbit map are deliberately abstract. G886 correspondingly proves only: once a clean orbital triple `(A,B,C)` is fixed, repaired labels preserve `Delta=4AB mod C` and remove `r,r'` from it. It explicitly does not derive a universal physical map from the original balanced variables to `(A,B,C)` for every `O x O` descendant.

Therefore the diagonal common-base condition is insufficient to certify that a polynomial-mass actual repaired packet is globally equal-slope after all generalized-cusp/width data are coherently recombined.

This lack of attachment cannot weaken the new negative theorem: even granting the whole equal-slope corridor as physical, its fixed-`D` support is still only `P^(1+o(1))`.

### 9. Same-cusp `h^2-4` false lead

G886's repaired same-cusp source diagnostic shows a local square-class model `h^2-4`. This initially looks like a constant ordinary discriminant `D=4` across many conductors. Hostile chronology check rejects that inference:

- at overlap primes, a **fixed cusp numerator** is a restricted affine Ramanujan/root selector, not a full quadratic-character row;
- the unrestricted quadratic discriminant appears only after the complete cusp numerator packet is recombined coherently;
- after recombination the theorem-facing discriminant is the actual orbital `4AB mod C`;
- counting cusp numerators as independent `D=4` conductor rows would therefore count representation labels rather than genuine theorem-facing discriminant states.

No positive common-`D=4` physical family follows.

### 10. Sharp successor

The fixed-`D` branch now needs a source-level **non-equal-slope** orbital block theorem: derive the literal physical map to `(A,B,C)`, exhibit common small ordinary `D`, preserve the low-complexity h-weight class, and prove weighted effective conductor support at least

```text
P^(1+kappa+2 eta+epsilon)
```

when `|D|<=P^(2+kappa+o(1))`.

G1074-A proves that the extra `P^(2eta+)` dimension cannot come from an equal-slope two-modulus family, regardless of which compatible polynomial-size ordinary representative is chosen.

If no such non-equal-slope dimension exists, the honest next theorem is the joint moving-`(C,D)` / moving-product-modulus relative trace isolated by G1012 and reflected in the current Route431 comparison frontier.

## Diagnostics

Created `outputs/G1074/CHECKER.py` using only the Python standard library.

Executed:

```text
python outputs\G1074\CHECKER.py
```

Observed:

```text
PASS equal-slope CRT slope cases= 2580
PASS canonical (C,D) ordered fiber max= 2
PASS fixed-D congruence/divisibility equivalence cases= 4460
PASS four-prime ordered semiprime decompositions= 6
PASS finite arbitrary fixed-D fibers obey divisor envelope; tested D count= 11
PASS G951 threshold exponent strictly exceeds equal-slope exponent for eta>0
G1074 CHECKER PASS
```

These checks are diagnostics only. The proofs are in `RESULT.md`.

## Final mathematical status before acceptance

- New arbitrary fixed-`D` equal-slope divisor-fiber theorem: **proved_lemma**.
- Canonical `(C,D)` ordered fiber: **exactly 2 on clean top image**.
- Four-prime fixed-product ordered semiprime fiber: **exactly 6**.
- Equal-slope fixed-`D` family meets G951 threshold: **NO**.
- Large genuine non-equal-slope physical common-`D` family: **not found / OPEN**.
- I30: **OPEN**.
- Binary Goldbach conjecture: **OPEN**.
