# G801 — Bado one-count and sign chronology audit

Date: 2026-09-01  
Target: fixed adversarial sufficiently large even integer `N` throughout.  
Verdict: **REPAIR / BLOCKING AS WRITTEN**.  
Goldbach status: **OPEN**.

## 1. Executive conclusion

I audited the physical representation count and the complete sign chronology in Idriss Olivier Bado's 19-Aug-2026 preprint *Restricted almost-prime representations in the binary Goldbach problem*, from the definition of the bad semiprime set through the one-step Buchstab decomposition, upper/lower linear-sieve insertions, the fixed-cutoff transfer, the double Heath–Brown decomposition, Lichtman norm bounds, the improved lower-sieve level, and the final comparison with Runbo Li's published `D_{1,2}` lower bound.

The main sign architecture is coherent:

1. every physical bad semiprime `N=p+rq` is oriented uniquely by `r<=q` and is assigned to one `rho=log r/log N` block;
2. the one-step Buchstab identity is an exact **initial term minus positive layers** identity;
3. the initial term is upper-sieved, while every subtracted layer is lower-sieved, so its physical minus sign is retained;
4. restoring the larger anatomy-dependent distribution level enlarges a lower bound for a positive Buchstab layer, hence subtracts a positive correction from the final upper coefficient, exactly as Bado states;
5. Heath–Brown/Mobius signs are carried algebraically into discrepancy sums and are then discarded only when an absolute discrepancy norm is taken; I found no later step that reconstructs or reuses those discarded signs to obtain a main-term saving;
6. the Bado argument itself contains no Chen switching step. Runbo Li's switching is internal to the imported published lower-bound theorem and no switching sign crosses that theorem boundary.

However, under G801's rule that **any ambiguity is blocking**, the preprint cannot receive `PASS` as written. I found two literal count/bookkeeping gaps and one sign-carry convention that must be made explicit:

- Bado defines `D_{1,2}(N)=#{p prime:p<N, Omega(N-p)<=2}`. This includes `N-p=1`, whereas Lemma 3.1 says every counted complement is prime or a product of two primes. There is at most one such exceptional `p=N-1`, so deleting it or replacing the comparison by `B_a(N)+1<D_{1,2}(N)` repairs the statement with `O(1)` cost.
- In Section 5 the sieve product `P_N(z)` omits primes dividing `N`. Therefore `S_rho(N^{1/2})` is not literally equal, modulo only `N-rq=1`, to the prime-complement count: a composite complement can survive when its least prime divisor also divides `N`. Such a divisor must be `r` or `q`. Excising blocks/pairs with `r|N` or `q|N` removes all such false survivors at `o(N/log^2 N)` cost. This is a local repair, but the stated “Consequently” is not literally justified without it.
- Lemma 4.3 has the exact direction
  `S(A_l,Y)-S(A_l,l)=E_freeze>=0` for `Y<l`. Since the Buchstab layer is globally subtracted,
  `-S(A_l,l)=-S(A_l,Y)+E_freeze`.
  Thus the fixed-cutoff replacement must carry an explicit **positive** error. Bado proves an absolute `o(main)` bound for the total change, which is enough once written as `+|E_freeze|`, but a sign-certified rewrite must not silently replace `-S(A_l,l)` by `-S(A_l,Y)`.

After these three local repairs, I find no one-count or sign-chronology obstruction to the claimed bad-semiprime coefficient architecture. This is **not** an independent verification of Bado's full theorem: distribution-range coverage, numerical constants, singular-series normalization, and the source-level correctness of every analytic estimate are assigned to other audits. In particular, G801 does not promote the preprint's claimed Proposition `(1+1.768)` to verified literature.

## 2. Primary sources and status boundary

### Bado

Idriss Olivier Bado, *Restricted almost-prime representations in the binary Goldbach problem*, author-uploaded ResearchGate preprint, dated 19 Aug 2026, DOI `10.13140/RG.2.2.17384.64003`.

Primary copy audited:
`https://www.researchgate.net/publication/412685441_Restricted_almost-prime_representations_in_the_binary_Goldbach_problem`

The source page labels the item a preprint/early-stage work and the author upload date is 19 Aug 2026. A targeted status check on 2026-09-01 did not surface an arXiv version, journal publication, correction, or withdrawal. Therefore Bado is treated here as a recent unrefereed candidate source, not as an established theorem.

### Runbo Li

Runbo Li, *On Chen's theorem, Goldbach's conjecture and almost prime twins II*, **Mathematical Reports** 28(78), no. 1–2 (2026), 39–61, DOI `10.59277/mrar.2026.28.78.1.2.39`.

Official journal PDF audited for the theorem interface:
`https://imar.ro/journals/Mathematical_Reports/Pdfs/2026/1_2/3.pdf`

The published theorem gives the fixed-target lower bound used by Bado,
`D_{1,2}(N) >= 1.9728 C(N)N/(log N)^2`
for sufficiently large even `N`, with `D_{1,2}` a physical almost-prime representation count. A targeted current-status check found no correction/withdrawal. G801 treats this theorem as a black-box lower-bound interface; it does not reuse any internal switching/sieve signs from Li's proof.

### Jared Lichtman

Jared Lichtman, *Primes in arithmetic progressions to large moduli, and Goldbach beyond the square-root barrier*, arXiv:2309.08522v1 (30 Aug 2023).

Primary source:
`https://arxiv.org/abs/2309.08522`

The relevant theorem interfaces are Proposition 3.2 and Proposition 5.2. They allow signed/complex coefficient sequences subject to the stated boundedness/factorization hypotheses and bound discrepancies in absolute norm. Thus Bado does not need to replace the physical signed lower-sieve weight by a positive weight before applying them.

A source-level notation issue is worth recording. In the arXiv-v1 display of Lichtman's Lemma 3.3, the Heath–Brown coefficient appears as `(-1)^j binom(k,j)`. The `k=1` sanity check against the elementary Mobius-log identity forces the standard coefficient `(-1)^(j-1) binom(k,j)`. Bado writes the standard/correct `(-1)^(j-1) binom(3,j)`. Lichtman's subsequent use is termwise inside absolute discrepancy estimates, so this displayed overall-sign issue does not generate Bado's main-term saving and is not a sign resurrection in the audited chain. I found no formal corrigendum during the status check; this observation is therefore recorded as an apparent display/sign typo, not as an official correction.

## 3. Physical one-count ledger

### 3.1 `D_{1,2}` and the bad subset

Bado defines

`D_{1,2}(N)=#{p in P : p<N, Omega(N-p)<=2}`.

For a genuine semiprime complement `N-p=rq`, writing `r<=q` fixes the factor order uniquely, including the square case `r=q`. Hence a fixed `p` contributes to at most one ordered physical pair `(r,q)` in `B_a(N)`. There is no hidden factor `2` from swapping the two semiprime factors.

For `1<a<2`, Bado calls

`N=p+rq,  r<=q`

`a`-bad when `r>q^(a-1)`. Thus `B_a(N)` is a subset of the semiprime part of `D_{1,2}`, with one representation per `p`/product. Prime complements correspond to the good `r=1` branch of Proposition `(1+a)` and are not in `B_a`.

**Literal exception.** Since `Omega(1)=0`, the displayed definition of `D_{1,2}` also counts `N-p=1` when `p=N-1` is prime. Lemma 3.1's sentence “every representation counted by `D_{1,2}` has `N-p` either prime or equal to `rq`” is therefore false in this one case. The correction is harmless but must be stated:

`D^*_{1,2}(N):=#{p:p<N, 1<N-p, Omega(N-p)<=2}`

satisfies `D^*_{1,2}(N)>=D_{1,2}(N)-1`, and `B_a(N)<D^*_{1,2}(N)` has the intended implication. Equivalently, `B_a(N)+1<D_{1,2}(N)` suffices. Since the final coefficient gap is fixed, the `1` is negligible for sufficiently large `N`.

### 3.2 Product and `rho` partitions

Lemma 3.2 removes `rq<N/(log N)^K` by an upper bound `o(N/log^2 N)`. This is an exclusion, not a second count of the retained bad representations.

For the remaining bad representations, Lemma 3.4 assigns `r=N^rho` with a unique real `rho` and puts it above the lower endpoint `tau(a)+o(1)`. Proposition 5.4 partitions the `rho` interval into finitely many sufficiently short blocks and applies the local upper bound once to each block. Using half-open blocks makes the partition literally disjoint; endpoint overlaps are a convention-level zero/prime-boundary issue and the paper separately treats the final diagonal band by Lemma 4.2. Thus every retained physical bad representation enters exactly one local block before the Riemann-sum limit.

Lemma 3.5 supplies the mass of the physical prime-pair set `(r,q)` in a block. It does not introduce a second orientation because `r` is already the smaller factor in the bad-representation definition.

### 3.3 Buchstab one-count

For a fixed prime-pair block Bado defines

`S_rho(z)=sum_{r,q} 1_{(N-rq,P_N(z))=1}`,
`P_N(z)=prod_{p<z, p not| N} p`.

The one-step Buchstab identity is

`S_rho(N^(1/2)) = S_rho(N^sigma) - sum_{N^sigma<=ell<N^(1/2), ell not|N} S_{rho,ell}(ell)`.

This is a physical partition by the first eligible sieve prime `ell`: the condition in `S_{rho,ell}(ell)` excludes smaller eligible prime divisors, so a complement removed between the two cutoffs is assigned to one `ell`. The initial term and the extracted layers are not two separate upper bounds on the same set; they form one exact inclusion/exclusion chronology.

### 3.4 A missing survivor excision in `S_rho(N^{1/2})`

The definition of `P_N` deliberately omits primes dividing `N`. Consequently, the assertion in Section 5 that `S_rho(N^{1/2})` counts prime complements up to only the negligible value `N-rq=1` needs an additional exception.

Let `m=N-rq` be a positive composite survivor. Its least prime divisor `t` satisfies
`t<=sqrt(m)<sqrt(N)`.
If `t` did not divide `N`, then `t` would occur in `P_N(N^{1/2})` and could not divide a survivor. Hence `t|N`. Since also `t|m=N-rq`, we get `t|rq`; with `r,q` prime, `t=r` or `t=q`. Therefore every composite false survivor lies in the exceptional set

`r|N  or  q|N`.

This exceptional set is negligible in the Bado range. There are `N^{o(1)}` prime divisors of `N`. On the transferred range `r>=N^{21/50+o(1)}`, for each `r|N` the number of possible `q` is at most `N/r`, so the total is `N^{29/50+o(1)}`. If `q|N`, then there are `N^{o(1)}` choices of `q` and, because `r<=q` and `rq<N`, at most `N^{1/2}` possible `r`; this gives `N^{1/2+o(1)}`. Both are `o(N/log^2 N)`.

After removing `r|N` and `q|N`, a composite survivor is impossible by the least-prime-factor argument. What remains at the terminal cutoff is the desired prime-complement count plus the already noted `m=1` exception.

This repair is small but **blocking for a literal count certification** because the unamended Section-5 “Consequently” statement is not exact.

## 4. Sign chronology ledger

| Stage | Object | Physical sign before analytic estimate | Operation | Audit result |
|---|---|---:|---|---|
| A | `D_{1,2}(N)` | `+` physical count | import Li lower bound | Safe theorem boundary; no internal Li sign exported. |
| B | `B_a(N)` | `+` physical bad count | restrict to semiprime bad subset | One count after `r<=q`; repair `N-p=1` separately. |
| C | terminal prime-complement count | `+` | identify with `S_rho(N^{1/2})` | Needs `r|N or q|N` false-survivor excision. |
| D | Buchstab decomposition | `+ initial - layers` | exact identity | Correct one-count chronology. |
| E | initial term `S_rho(N^sigma)` | `+` | **upper** linear sieve | Correct direction for an upper bound. |
| F | each `S_{rho,ell}(ell)` | globally `-` | **lower** linear sieve | Correct direction: `S_layer>=LB` implies `-S_layer<=-LB`. |
| G | moving cutoff `ell -> Y` | layer still globally `-` | `S(A_l,Y)=S(A_l,l)+E`, `E>=0` | Must write `-S(A_l,l)=-S(A_l,Y)+E`; absolute `o` controls `+E`. |
| H | modified lower-sieve `lambda^-` | signed internally, physical layer still `-` | exact well-factorable decomposition | Sign retained algebraically; positivity is not required by Lichtman. |
| I | Heath–Brown expansion | coefficients `(-1)^(j-1) binom(3,j)` and Mobius signs | dyadic factorization | Correct standard sign in Bado. |
| J | Type-II / two-large-variable discrepancy | signed/complex coefficients | divisor bound, normalize to 1-bounded, take absolute discrepancy norm | This is the sign firewall: signs are erased only in an **error bound**. |
| K | restored level `theta(s)>L` | physical layer remains `-` | lower-sieve parameter increases | Larger positive lower bound is subtracted, giving `-Delta(L)`, the correct saving sign. |
| L | integrate local bad upper bounds | `+` block masses times an already upper-bounded coefficient | Riemann sum/integral | No analytic sign is re-created; blocks are physically positive and counted once. |
| M | compare with Li | `B_a` upper count vs `D^*_{1,2}` lower count | scalar inequality | Safe after the two count repairs. |

### 4.1 Why lower-sieve negative corrections retain their sign

Write the exact Buchstab identity abstractly as

`S_terminal = U - sum_l L_l`,

where every `U,L_l` is a nonnegative physical count. If an upper sieve gives `U<=UB` and a lower sieve gives `L_l>=LB_l`, then

`S_terminal <= UB - sum_l LB_l`.

There is no legitimate point at which a lower-sieve contribution can become a positive main term. Bado's Section 5 follows exactly this orientation. In Lemma 5.1, equation (34) is explicitly subtracted from (33). In Proposition 5.3, the improved distribution level changes the lower-sieve parameter from `u0` to a larger `u1`; the resulting increase

`4 [h(u1)-h(u0)] ds/s^2 >= 0`

is again subtracted because the underlying Buchstab layer already carries `-`. Hence the final local coefficient is `4/L-Delta(L)`, not `4/L+Delta(L)`.

The phrase “positive correction” in the introduction therefore means a positive *amount saved from the upper coefficient*. It is not a positive physical contribution that has been added to the count.

### 4.2 Fixed-cutoff sign

Lemma 4.3 proves, for `Y<ell`,

`S(A_ell,Y)-S(A_ell,ell)=sum_{Y<=p<ell} S(A_{ell p},p)=E_{ell,Y}>=0`.

Therefore, inside the globally subtracted layer,

`-S(A_ell,ell)=-S(A_ell,Y)+E_{ell,Y}`.

The exact sign of the freezing error is **positive** in the final upper-bound chronology. Bado estimates the total change by `O_B(X (log N)^(-B+O(1)))`, so it can be inserted safely as `+|E_freeze|=o(main)`. The paper's magnitude estimate is sufficient analytically, but the sign-certified version must record this term explicitly. Dropping it would make the purported upper bound too small.

### 4.3 `lambda^-`, Mobius signs, and the norm firewall

The modified lower-sieve weight `lambda^-` is not a positive sequence. Its signed values are part of the exact lower-sieve inequality. In the transfer argument it is factorized algebraically into bounded factors; no step requires replacing `lambda^-_d` by `|lambda^-_d|` in the main term.

After the double Heath–Brown expansion, the terms contain the standard combinatorial coefficients and products of Mobius values. In Type-II boxes, Bado bounds divisor-type coefficients, divides by a logarithmic envelope when needed to reach Lichtman's 1-bounded hypothesis, and applies Proposition 5.2. In the complementary two-large-variable boxes, Proposition 3.2 likewise bounds a discrepancy in absolute norm. These operations destroy individual signs only after the object has become an **error discrepancy**.

Once an estimate has the form

`|Err| <= epsilon_N X`,

G801 treats all pre-norm signs inside `Err` as dead. They may justify cancellation inside the cited theorem, but they may not later be invoked by Bado as a negative physical contribution. I traced the subsequent Section-5 coefficient derivation and found no such reuse: the main negative correction comes solely from the still-visible outer Buchstab minus sign combined with a larger lower-sieve main term. Thus **no sign is recreated after a positive norm** in the Bado layer.

### 4.4 Root-number / kappa signs

No spectral root number or `kappa` sign is manipulated in Bado's own bad-count argument. Any such signs occur, if at all, inside the proof machinery of the imported Lichtman distribution estimates. At the Bado/Lichtman theorem boundary the supplied object is an absolute discrepancy bound for bounded complex coefficient sequences. Therefore no spectral/root-number sign crosses that boundary, and none is available to be reused in the physical main term.

## 5. Switching chronology

There is **no switching step in Bado's new bad-semiprime upper-bound derivation**. The sequence is: physical bad set -> prime-pair blocks -> sieve -> one Buchstab extraction -> fixed-cutoff lower-sieve transfer -> discrepancy estimates -> coefficient integration.

Runbo Li's published `1.9728` lower bound is obtained using Chen-style weighted-sieve/switching machinery internally, but Bado imports only the final theorem

`D_{1,2}(N)>=1.9728 C(N)N/log^2 N`.

For G801 this is a hard theorem boundary. It would be invalid to combine a negative term from Li's internal switching expansion with a negative Bado Buchstab term after both proofs have already passed to their respective scalar inequalities. Bado does not do that. Consequently the count of switching operations **inside the audited Bado route is zero**.

## 6. One-count proof for the bad upper bound

After the repairs in Section 3, define the physical bad set

`Bad_a^*(N)={(p,r,q): p,r,q prime, N=p+rq, r<=q, r>q^(a-1), r not|N, q not|N}`

and discard the complementary exceptional pieces at `o(N/log^2 N)` cost.

For every element of `Bad_a^*(N)`:

1. `p` determines the product `rq=N-p`, and `r<=q` determines its prime factorization orientation uniquely.
2. Its smaller factor determines exactly one `rho` and hence one half-open short `rho` block.
3. Within that block, the prime complement `m=N-rq=p` survives the terminal sieve, and the exact Buchstab identity expresses that survival as the initial sifted set minus those complements removed at a unique first eligible prime `ell`.
4. The local linear-sieve estimates upper-bound that **single exact identity**; they do not create a second copy of the physical representation.
5. Proposition 5.3 supplies one local upper coefficient for the block. Proposition 5.4 sums disjoint block upper bounds once and passes to the Riemann integral. The diagonal band is separated before this sum and inserted once via Lemma 4.2.

Therefore, subject to the stated local repairs and independent validation of the analytic hypotheses, the bad semiprime subset is upper-bounded **once**, not twice. The coefficient integral is a mass integral over the unique smaller-prime coordinate, not an ordered-pair duplication.

## 7. Blocking repairs required for a certified rewrite

A version promoted past G801 should make the following three changes explicitly.

**R1 — clean the baseline count.** Replace `D_{1,2}` at Lemma 3.1 by `D^*_{1,2}` with `N-p>1`, or carry the inequality `D^*_{1,2}>=D_{1,2}-1` and require `B_a+1<D_{1,2}`. This fixes the `Omega(1)=0` exception.

**R2 — clean the terminal sieve.** Before asserting that `S_rho(N^{1/2})` counts prime complements, remove `r|N` or `q|N`; record their total as `o(N/log^2 N)`. Then the least-prime-factor proof makes the terminal identification exact up to `N-rq=1`.

**R3 — signed freezing equation.** Wherever Lemma 4.3 freezes `ell` to `Y`, use

`-S(A_ell,ell) = -S(A_ell,Y) + E_freeze`, `0<=E_freeze<=o(main)`

(or the safe inequality with `+|E_freeze|`). Never silently drop `E_freeze`.

These repairs do not alter `Delta(L)`, the local coefficient `4/L-Delta(L)`, or the final integral `K(a)`. They repair logical interfaces and exceptional counts rather than the numerical saving.

## 8. Scope of this verdict

### What G801 certifies after R1–R3

- unique physical orientation of each bad semiprime;
- no double upper-bounding of the same bad representation in the `rho` aggregation;
- correct Buchstab sign `initial - layers`;
- correct use of upper sieve on the initial term and lower sieve on subtracted terms;
- correct sign of the improved `Delta(L)` saving;
- no reuse of Heath–Brown/Mobius signs after absolute discrepancy norms;
- no switching-sign leakage from Runbo Li into Bado;
- no spectral/root-number sign crossing the Lichtman theorem boundary.

### What G801 does not certify

G801 does **not** certify the full Bado theorem. In particular it does not independently close the double Heath–Brown exponent-polytope coverage, all Lichtman interface inequalities, singular-series normalizations, or the final interval/numerical arithmetic. Those require the separate Wave34 audits. A defect found there can still invalidate the claimed `(1+1.768)` theorem even though the sign chronology repaired here is coherent.

## 9. Final classification

- `proved_lemma`: the abstract sign lemma `U-sum L_j <= UB-sum LB_j` under `U<=UB`, `L_j>=LB_j`; the one-count orientation by `r<=q`; the `P_N` false-survivor characterization `composite survivor => r|N or q|N`; the required sign of the fixed-cutoff error.
- `literature`: Runbo Li's published fixed-`N` `1.9728` lower bound; Lichtman's stated discrepancy estimates, used only at their theorem interfaces.
- `candidate_breakthrough`: Bado's claimed Proposition `(1+1.768)` and its bad-semiprime subtraction architecture.
- `open`: full independent verification of Bado's distribution transfer, normalization and numerical closure; binary Goldbach.

**G801 verdict: REPAIR / BLOCKING AS WRITTEN.** The central one-count/sign chronology survives the explicit repairs R1–R3; no double subtraction and no post-norm sign resurrection were found.