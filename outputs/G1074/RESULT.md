# G1074 RESULT — actual common-integer-discriminant I30 subfamily search

Date: 2026-09-02
Logical session: `s_8aa41ea147bfa9ba75450dbb`

## Verdict

\[
\boxed{
\begin{array}{c}
\textbf{NO G951-THRESHOLD GENUINE PHYSICAL COMMON-}D\textbf{ SUBFAMILY IS CURRENTLY CERTIFIED;}\\[1mm]
\textbf{NEW: EVERY POLYNOMIAL-SIZE FIXED-}D\textbf{ EQUAL-SLOPE CRT FAMILY HAS ONLY }P^{1+o(1)}\textbf{ STATES;}\\[1mm]
\textbf{HENCE THAT ENTIRE CORRIDOR IS DIMENSIONALLY CRITICAL AND CANNOT GIVE ANY FIXED }C^{-\eta}\textbf{ GAIN.}
\end{array}}
\]

The requested search was carried out on one fixed adversarial sufficiently large even target `N`. No target averaging is introduced, and no Möbius, `kappa`, root-number, orientation, or other sign erased by the inherited positive I30 energy is reused.

The clean repaired orbital discriminant is, on each genuine `O x O` cell,

\[
\Delta_z\equiv 4A_zB_z\pmod{C_z}
\tag{0.1}
\]

by frozen G886. Frozen G951 proves that a moving-conductor block with one ordinary integer discriminant `D` can gain a relative factor `C^{-\eta}=P^{-2\eta}` only when its weighted effective conductor support satisfies, at the hostile top scale,

\[
\boxed{D_{\rm cond,eff}\ge P^{1+2\eta+o(1)}}.
\tag{0.2}
\]

G1009 found the strongest explicit small ordinary lift then available: on the clean equal-slope CRT corridor,

\[
C=M_1M_2,
\qquad
U\equiv M_2\pmod{M_1},
\qquad
U\equiv M_1\pmod{M_2},
\tag{0.3}
\]

with `M_1,M_2\asymp P`, `(M_1,M_2)=1`, one has

\[
U\equiv M_1+M_2\pmod C.
\tag{0.4}
\]

The canonical no-wrap lift is therefore

\[
D_{\rm can}=4(M_1+M_2)^2,
\tag{0.5}
\]

and fixing `D_can` leaves only `O(P)` conductors. G1074 strengthens this substantially: **the same critical bound holds for every fixed polynomial-size ordinary integer `D` compatible with the equal-slope discriminant congruence, not only for the canonical lift (0.5).**

### Theorem G1074-A — arbitrary fixed-`D` divisor-fiber bound

Fix a dyadic interval `I_P=[P,2P]\cap\mathbf Z` and one integer `D` with

\[
|D|\le P^B
\tag{0.6}
\]

for some fixed `B`. Let `F_D(P)` be the set of ordered coprime pairs `(M_1,M_2) in I_P^2` satisfying

\[
D\equiv 4(M_1+M_2)^2\pmod{M_1M_2}.
\tag{0.7}
\]

Then

\[
\boxed{|F_D(P)|\le P^{1+o(1)}}
\tag{0.8}
\]

uniformly for such `D`.

Indeed, reducing (0.7) modulo the two coprime factors gives exactly

\[
\boxed{
M_1\mid 4M_2^2-D,
\qquad
M_2\mid 4M_1^2-D.
}
\tag{0.9}
\]

For a fixed `M_2`, if `4M_2^2-D\ne0`, every admissible `M_1` is a divisor of the polynomial-size integer `4M_2^2-D`; hence there are `P^{o(1)}` possibilities. If `4M_2^2-D=0`, there is at most one positive `M_2` with that property for fixed `D`, and then the entire dyadic interval contributes only `O(P)` possibilities for `M_1`. Summing over the `O(P)` choices of `M_2` proves (0.8).

For completeness, the required divisor bound is elementary. Given any fixed `epsilon>0`, separate the prime factors of a nonzero `n` into the finite set `p<2^{1/epsilon}` and the remaining primes. For every remaining prime and exponent `a>=1`, `a+1<=2^a<=p^{epsilon a}`. The finitely many small primes contribute only a fixed power of `log |n|`, since each exponent is `O(log |n|)`. Hence `tau(n)<<_{epsilon} |n|^epsilon (log |n|)^{O_epsilon(1)}`. For `|n|<=P^{O(1)}`, choosing `epsilon` arbitrarily small gives `tau(n)=P^{o(1)}`. Thus no external analytic theorem is used in G1074-A.

Since the number of distinct conductors `C=M_1M_2` is at most the number of ordered states, every nonnegative weighted fixed-`D` block supported on this corridor satisfies

\[
\boxed{D_{\rm cond,eff}\le P^{1+o(1)}}.
\tag{0.10}
\]

This uses only the definition

\[
D_{\rm cond,eff}=\frac{W_D}{\Omega_D\mu_D},
\qquad
\Omega_D=\max_C W_{D,C},
\tag{0.11}
\]

because `W_D<= (#\{C\})\Omega_D` and `\mu_D>=1`.

Comparing (0.10) with the G951 threshold (0.2), for every fixed `eta>0`,

\[
P^{1+o(1)}<P^{1+2\eta+o(1)}.
\tag{0.12}
\]

Therefore **no fixed polynomial-size integer discriminant on the equal-slope CRT corridor can produce a fixed `C^{-eta}` moving-conductor gain through G951.** This remains true under unrealistically favorable flat weights and square-kernel multiplicity `mu_D=1`.

This is stronger than G1009's canonical fixed-sum obstruction: allowing a different compatible ordinary representative of the discriminant class does not restore the missing transverse dimension.

---

## 1. Exact fiber sizes on the equal-slope corridor

Define

\[
\Psi(M_1,M_2)
:=\left(M_1M_2,\ 4(M_1+M_2)^2\right).
\tag{1.1}
\]

### Lemma G1074-B — exact ordered fiber of the canonical map

For positive integers `M_1,M_2`, the fiber of `Psi` over `(C,D)` is:

- empty unless `D=4S^2` for a positive integer `S` and `X^2-SX+C=0` has positive integer roots;
- of size `1` when those two roots coincide;
- of size `2` when they are distinct, corresponding exactly to the two orders.

Proof: `D` determines `S=M_1+M_2=sqrt(D)/2`; then `M_1,M_2` are precisely the roots of

\[
X^2-SX+C=0.
\tag{1.2}
\]

Thus the unordered pair is unique. On the clean top corridor `(M_1,M_2)=1` with both `M_i>1`, equality `M_1=M_2` is impossible, so every nonempty canonical ordered fiber has size exactly `2`.

### Lemma G1074-C — exact top four-prime factorization fiber

If a squarefree product modulus has exactly four distinct prime factors,

\[
L=p_1p_2p_3p_4,
\tag{1.3}
\]

and each balanced conductor is required to be a product of exactly two of them, then the number of **ordered** decompositions

\[
L=C_1C_2
\tag{1.4}
\]

is exactly

\[
\boxed{\binom42=6}.
\tag{1.5}
\]

This independently matches the fixed-`L` count in frozen G1012. More generally a fixed squarefree `L` with boundedly many prime factors has only `P^{o(1)}` relevant ordered conductor decompositions, so factorization multiplicity at fixed product modulus cannot create polynomial transverse support.

---

## 2. Why the fixed-`D` divisor theorem applies to every G951-useful equal-slope lift

G1009 already recorded the general lift-size ledger. If

\[
|D|=P^{\rho+o(1)},
\tag{2.1}
\]

then the G951 mechanism, relative to pointwise Cauchy, requires

\[
E_D\ge P^{\max(2,\rho)-1+2\eta-o(1)}.
\tag{2.2}
\]

The total possible conductor support is at most `P^{2+o(1)}` because top conductors are `<=P^{2+o(1)}`. Hence a lift whose exponent `rho` is too large is already dimensionally unusable before G1074-A is invoked. All potentially useful fixed-power applications therefore live in a fixed polynomial-size range `|D|<=P^B`, exactly the category covered by Theorem G1074-A.

Thus there is no loophole in choosing a noncanonical but still G951-usable fixed ordinary representative: the divisor-fiber theorem still confines the equal-slope block to the critical `P^{1+o(1)}` scale.

---

## 3. Physical attachment audit: what is genuine and what is still not certified

The task asks for a **genuine physical** I30 subfamily, not merely an algebraic CRT toy model. This distinction remains binding.

### 3.1 What is frozen and genuine

G792 constructs the nonseparable pair pretrace and its exact common-base projector. Its hard geometric term is a correlated `O x O` product with common physical `(q,r,r',d,k,ell)` data. G886 then proves that after the repaired character/cusp packet is inserted coherently, a fixed clean orbital cell has theorem-facing discriminant

\[
\Delta=4AB\pmod C
\tag{3.1}
\]

and that `r,r'` do not move that discriminant on the fixed cell.

G886 also verifies the clean equal-slope CRT algebra: products of clean coprime equal-slope Kloosterman orbits collapse to

\[
S(Uk,Uk;M_1M_2),
\tag{3.2}
\]

with discriminant `4U^2`.

These statements are exact.

### 3.2 Why this still does not certify a large actual equal-slope physical block

Frozen G792 deliberately leaves the one-side test operators and their convolution-orbit arithmetic abstract. Consequently G886 explicitly refuses to manufacture a universal source-level map

\[
(d,u)\longmapsto(A_{d,u},B_{d,u},C_{d,u})
\tag{3.3}
\]

for every physical `O x O` descendant. The fact that the common material-frequency norm is diagonal in the base `k` does not, by itself, prove that every repaired generalized-cusp orbit has equal theorem-facing slopes after the full character/cusp/width recombination.

Therefore G1074 cannot promote the equal-slope CRT checker corridor to a polynomial-mass actual I30 subfamily without a new source-level orbit extraction theorem.

This limitation only strengthens the negative conclusion: **even if** one grants the entire equal-slope corridor as a genuine physical family, Theorem G1074-A proves that no fixed-`D` block inside it reaches G951's threshold.

### 3.3 Same-cusp `h^2-4` geometry does not create free fixed-`D` rows

The repaired same-cusp source arithmetic used by G886 has a striking local square-class normalization: after the exact overlap substitution, the local root polynomial is a unit-square multiple of an `h^2-4` model. But a fixed cusp numerator is not the unrestricted quadratic-character orbit; at primes in the cusp overlap it is only a restricted affine Ramanujan/root selector. G886 proves that the full quadratic discriminant character appears only after the complete repaired cusp packet is recombined coherently.

Hence one may not count individual cusp numerators as separate conductor rows all carrying the same integer discriminant `D=4`. Doing so violates the exact G886 chronology: before coherent cusp recombination those rows are restricted affine selectors rather than independent copies of the full quadratic-character orbit. G1010 reaches the same bookkeeping warning, but its writable status at the G1074 dependency gate means it is comparison evidence only, not a positive premise here.

After coherent recombination the theorem-facing discriminant is again the actual cell value `4AB mod C`, and no large physical family with one common ordinary integer `D` is presently frozen.

---

## 4. Relation to G1012 and the moving-product-modulus branch

G1012 proves an exact coprime cross-conductor CRT identity without assuming a common ordinary integer discriminant. For two conductors `C_1,C_2`, the cross Gram can be represented at product modulus

\[
L=C_1C_2\asymp P^4,
\tag{4.1}
\]

while the physical dual length is only

\[
H\asymp P=L^{1/4+o(1)}.
\tag{4.2}
\]

Freezing `L` before positivity requires effective pair-discriminant support `L/H=P^3` merely to reach the critical scale. Fixed-`L` conductor factorization supplies only subpower multiplicity; in the squarefree four-prime model it is exactly six ordered decompositions by Lemma G1074-C.

Thus G1074's result and G1012 point in the same direction from opposite sides:

1. **fixed ordinary `D` + moving conductor:** the clean equal-slope family has only critical `P^{1+o(1)}` support;
2. **fixed product modulus `L` + moving pair-discriminant:** conductor factorization is only subpower and the required support is `P^3`;
3. therefore any successful transverse mechanism must exploit genuinely moving orbital/product-modulus data **before** those variables are separated into positive fixed-`D` or fixed-`L` blocks, unless a new physical orbit coordinate supplies an additional polynomial family at common small `D`.

This is consistent with maintained Route431: the safest remaining I30 target is one joint physical restriction/relative-trace estimate, not multiplication of separately unearned q and discriminant savings.

---

## 5. Sharpest successor theorem

G1074 does not prove the requested positive theorem. The weakest source-level successor staying within the G951 branch is now sharper than G1009's statement.

> **Physical non-equal-slope common-`D` block theorem.** Derive the actual repaired clean `O x O` orbit map from physical variables to `(A_z,B_z,C_z)`, after coherent cusp recombination and width cancellation, and exhibit blocks `Z_D` such that:
>
> 1. `D` is an ordinary integer defined canonically from the source-level physical/orbital data;
> 2. `D congruent 4A_zB_z (mod C_z)` for all `z in Z_D`;
> 3. `|D|<=P^{2+kappa+o(1)}` for fixed `kappa`;
> 4. the G950/G1013 low-complexity `h`-weight coherence survives on the block;
> 5. after collapsing every nuisance label which leaves `(C,D)` unchanged, the actual squared mass satisfies
>    \[
>    D_{\rm cond,eff}(Z_D)
>    \ge P^{1+\kappa+2\eta+\varepsilon}
>    \tag{5.1}
>    \]
>    for some fixed `epsilon>0`.

Theorem G1074-A proves that **the additional dimension in (5.1) cannot come from any equal-slope two-modulus family, even if one allows arbitrary compatible polynomial-size fixed lifts.** A successful G951 attachment must therefore expose a genuinely non-equal-slope physical orbital dimension at common small `D`.

If no such dimension exists, the fixed-`D` strategy should be abandoned in favor of the joint moving-`(C,D)` / moving-`L` relative-trace theorem of G1012/Route431.

---

## 6. Claim ledger

| Claim | G1074 status |
|---|---|
| fixed adversarial even target; no target averaging | **preserved** |
| erased Möbius/kappa/root-number signs reused | **NO** |
| repaired clean orbital discriminant is `4AB mod C` and independent of `r,r'` on one cell | **frozen G886** |
| G951 fixed-small-`D` threshold is `D_cond,eff >= P^(1+2eta+o(1))` | **frozen G951** |
| equal-slope CRT slope is `U = M1+M2 mod M1M2` | **frozen G1009 / exact** |
| canonical map `(M1,M2)->(C,4(M1+M2)^2)` ordered fiber | **exactly 2 on the clean coprime top image** |
| fixed four-prime product modulus has ordered semiprime decompositions | **exactly 6** |
| arbitrary compatible polynomial-size fixed `D` on equal-slope corridor has `P^(1+o(1))` ordered states | **NEW proved lemma G1074-A** |
| weighted effective conductor support on that fixed-`D` corridor can exceed `P^(1+o(1))` | **NO / exact consequence** |
| any equal-slope fixed-`D` corridor meets G951 for fixed `eta>0` | **NO** |
| individual repaired cusp labels may be counted as independent `D=4` conductor rows | **NO / chronology violation** |
| equal-slope checker corridor is already certified as a polynomial-mass actual physical I30 subfamily | **NO / source-level orbit map still missing** |
| a different genuine non-equal-slope physical common-`D` family meets G951 | **NOT FOUND / OPEN** |
| fixed-`L` conductor factorization supplies polynomial pair entropy | **NO / G1012 + exact six-count model** |
| I30 closed | **NO / OPEN** |
| binary Goldbach conjecture | **OPEN** |

---

## 7. Diagnostics

`outputs/G1074/CHECKER.py` uses only the Python standard library and checks finite instances of:

1. `U = M_1+M_2 mod M_1M_2` on the clean coprime equal-slope CRT corridor;
2. exact canonical `(C,D)` ordered fiber size at most `2`;
3. equivalence of the fixed-`D` congruence with the two divisibility conditions (0.9);
4. the exact count `6` of ordered two-prime/two-prime decompositions of a squarefree four-prime product;
5. finite fixed-`D` fiber sizes versus the divisor-fiber envelope;
6. the top exponent comparison `P^(1+o(1))` versus G951's `P^(1+2eta)` threshold.

The computations are diagnostics only. The proofs are Sections 0--2.

---

## Bottom line

G1074 does not find the requested positive common-integer-discriminant subfamily. It does, however, close an important loophole in the negative analysis.

The most favorable explicit repaired orbital model is the equal-slope CRT family. G1009 had shown that its canonical lift

\[
D=4(M_1+M_2)^2
\]

has only `O(P)` conductors at fixed `D`. G1074 proves that this is not an artifact of choosing that particular representative. If **any** fixed polynomial-size ordinary integer `D` is compatible with the equal-slope discriminant classes, then the exact congruence forces

\[
M_1\mid4M_2^2-D,
\qquad
M_2\mid4M_1^2-D,
\]

and the entire fixed-`D` family still has only

\[
\boxed{P^{1+o(1)}}
\]

ordered states and hence at most that much effective conductor support. This is exactly the critical `C/H` dimension and misses every fixed G951 power.

So the equal-slope/common-small-discriminant branch is exhausted as a source of the missing transverse exponent. The next fixed-`D` attempt must derive a genuinely new non-equal-slope physical orbital dimension with polynomially more weighted support; otherwise the mathematically honest continuation is the joint moving-conductor/product-modulus relative trace already isolated by G1012 and Route431.

\[
\boxed{\textbf{I30 remains OPEN. Goldbach remains OPEN.}}
\]
