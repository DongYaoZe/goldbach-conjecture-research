# G771 RESULT — 2026 literature raid for parity-sensitive refinements of (1+1.9)/Chen-type Goldbach

Cutoff: 2026-09-01  
Target regime: one adversarial sufficiently large **fixed even integer** `N` throughout.  
Overall status: **candidate_breakthrough found; Goldbach remains OPEN**.

## 1. Executive verdict

The literature raid found one genuinely new route that matches the requested logical shape much better than another generic distribution-level improvement.

1. **Published fixed-target Chen lower bound.** Runbo Li's 2026 paper proves, for every sufficiently large even `N`,
   \[
   D_{1,2}(N)\ge 1.9728\,C(N)\frac{N}{(\log N)^2},
   \]
   where `D_{1,2}(N)` counts primes `p` for which `N-p` has at most two prime factors. This is unconditional and published in *Mathematical Reports* 28(78) (2026), 39–61. Its proof uses signed upper/lower sieve weights, switching, double sieve and stronger distribution inputs. This is a valid fixed-`N` input, but **the theorem itself does not separate the prime cases from the semiprime cases**.

2. **A very recent preprint supplies exactly the missing subtraction architecture.** Idriss Olivier Bado, *Restricted almost-prime representations in the binary Goldbach problem* (author-uploaded preprint, 19 Aug 2026), claims Proposition `(1+1.768)` for every sufficiently large even `N`. It starts from Runbo Li's `1.9728` lower bound, defines the subset `B_a(N)` of `p+rq` representations whose two prime factors are too balanced to satisfy `r <= q^(a-1)`, and proves an upper bound
   \[
   B_a(N)\le (K(a)+o(1))C(N)\frac{N}{(\log N)^2}
   \]
   with `K(221/125)<1.9728`. Hence `B_a(N)<D_{1,2}(N)` for large `N`, leaving at least one good representation and giving `a=221/125=1.768`.

3. **This is the first item found in the raid that directly has the requested one-count form.** It does not try to infer primality after an absolute-value norm. Prime-complement representations counted by `D_{1,2}` are automatically good (`r=1`); only the bad semiprime subcount is upper-bounded and subtracted once. The Buchstab/double-sieve saving retains lower-sieve terms with their physical sign; absolute values are applied to discrepancy errors, not recycled as main-term sign information.

4. **However Bado must not be promoted to a verified theorem here.** As of the cutoff I found it only as a very fresh author-uploaded preprint; no arXiv/journal publication or peer review was found in the targeted status search, and no correction/withdrawal notice surfaced. G771 checked its headline quantifiers and several key transfer points against Lichtman's primary theorem statements, but did **not** independently re-prove every custom decomposition, singular-series normalization, endpoint inequality, and numerical enclosure in the preprint. Its correct project status is therefore `candidate_breakthrough`, not `proved_lemma` or verified literature.

5. **Li–Liu's published-at-arXiv level remains an independent benchmark.** Jiamin Li and Jianya Liu prove Proposition `(1+1.9)` unconditionally for every sufficiently large even `N`; their v2 states a positive quantitative lower bound and remarks that more intricate parameters plus Wu's double sieve can improve `1.9` to `1.894`. Their own Section 8 exposes a sign/parity obstruction: a positive-sign term requires a lower bound whereas switching only provides upper bounds. Thus the paper does not itself supply the bad-semiprime subtraction needed to approach `(1+1)`.

**Bottom line:** among refereed/published inputs, G771 found no fixed-target theorem that by itself separates the semiprime mass enough to beat the parity barrier. But an August 2026 preprint now claims precisely such a compatible subtraction, reaching `(1+1.768)`. This is a high-priority audit target, not a Goldbach proof.

---

## 2. Definitions and logical bridge

Following Li–Liu, Proposition `(1+a)` means that every sufficiently large even `N` admits
\[
N=p+rq,\qquad r\le q^{a-1},
\]
where `p,q` are primes and `r` is either `1` or a prime. Thus `(1+1)` is essentially binary Goldbach and `(1+2)` is Chen's theorem.

Let
\[
D_{1,2}(N)=\#\{p\le N:\ p\text{ prime and }N-p=P_2\},
\]
with `P_2` meaning an integer having at most two prime factors, counted with multiplicity.

For `1<a<2`, define the **bad semiprime subcount**
\[
B_a(N)=\#\{N=p+rq:\ p,r,q\text{ prime},\ r\le q,\ r>q^{a-1}\}.
\]
Every prime complement `N-p=q` in `D_{1,2}` corresponds to `r=1` and is good. Every semiprime complement has an ordered factorization `rq` with `r<=q`. Therefore the elementary implication
\[
B_a(N)<D_{1,2}(N)\quad\Longrightarrow\quad \text{Proposition }(1+a)
\]
is exactly the desired one-count subtraction. No representation is counted positively twice and no sign is resurrected after an absolute-value estimate.

This bridge is conceptually stronger for G771 than another lower bound for `D_{1,2}` alone: to improve `a`, one needs a **fixed-target upper bound on the bad semiprime subset** whose constant falls below the available total lower-bound constant.

---

## 3. Source-by-source audit

### 3.1 Jiamin Li–Jianya Liu, `(1+1.9)`

**Primary source:** Jiamin Li and Jianya Liu, *Theorem (1+1.9) on the Goldbach Conjecture*, arXiv:2606.05224, v2 dated 2026-08-08.  
Primary URL: https://arxiv.org/abs/2606.05224

**Status at cutoff:** arXiv preprint v2; no journal publication was found in the targeted status check.

**Exact fixed-target content used:** their definition quantifies over every sufficiently large even `N`, not almost all targets. The main theorem proves Proposition `(1+1.9)` unconditionally. The quantitative theorem gives
\[
D_{1,1.9}(N)>0.0004\,C(N)\frac{N}{(\log N)^2}
\]
for every sufficiently large even `N`. The paper remarks that with more intricate parameters and Wu's double sieve one can improve `1.9` to `1.894`.

**Parity/sign audit:** their Section 8 signed decomposition contains a term `S_6` with positive sign in the lower-bound inequality. The switching principle available there supplies upper bounds, while this occurrence needs a lower bound. They explicitly identify direct treatment as too weak. This is a real parity-sensitive obstruction, not merely a poor numerical constant.

**G771 classification:** `literature`, quantifier-compatible, but not a direct bridge beyond its own `(1+1.9)`/remarked `(1+1.894)` range.

### 3.2 Runbo Li, quantitative Chen lower bound `1.9728`

**Primary source:** Runbo Li, *On Chen's theorem, Goldbach's conjecture and almost prime twins II*, *Mathematical Reports* 28(78), nos. 1–2 (2026), 39–61, DOI 10.59277/mrar.2026.28.78.1.2.39.  
Journal issue: https://imar.ro/journals/Mathematical_Reports/php/2026/Mrc26_1_2.php  
Article PDF: https://imar.ro/journals/Mathematical_Reports/Pdfs/2026/1_2/3.pdf

**Status at cutoff:** formally published journal article in 2026.

**Theorem used:** for every sufficiently large even `N`,
\[
D_{1,2}(N)\ge 1.9728\,C(N)\frac{N}{(\log N)^2}.
\]
The proof culminates in a signed multi-term weighted-sieve inequality and uses modified lower/upper linear-sieve weights rather than replacing the whole combinatorial structure by a positive norm.

**Limitation:** `D_{1,2}` merges prime complements and semiprime complements. A lower bound near the Hardy–Littlewood-scale constant `2` is **not** an upper bound on the semiprime part and cannot be subtracted from Li–Liu by itself.

**G771 classification:** `literature`; strongest published compatible total-count lower input found.

### 3.3 Idriss Olivier Bado, restricted almost-prime representations

**Primary source:** Idriss Olivier Bado, *Restricted almost-prime representations in the binary Goldbach problem*, author-uploaded ResearchGate preprint, 19 Aug 2026; DOI 10.13140/RG.2.2.17384.64003.  
Landing page found through ResearchGate's publication graph; no arXiv identifier was found in the targeted search.

**Status at cutoff:** preprint / early-stage work, not peer reviewed in the source metadata found. No correction or withdrawal notice surfaced in targeted searches through 2026-09-01.

**Claimed main theorem:** Proposition `(1+1.768)` holds unconditionally for every sufficiently large even `N`.

**Mechanism:**

- start from Runbo Li's fixed-target lower bound `D_{1,2}(N) >= 1.9728 C(N)N/log^2 N`;
- isolate only the `a`-bad semiprime representations `B_a(N)`;
- ordinary well-factorable convolution estimates give a baseline coefficient
  \[
  K_0(a)=4(2-a-\log(a-1));
  \]
- a favorable Buchstab layer is treated with a larger anatomy-dependent distribution level, using physical lower-sieve weights and a double Heath-Brown decomposition;
- for `a=221/125=1.768`, the paper gives rationally checkable rectangle bounds for the correction and concludes
  \[
  K(221/125)<\frac{1233}{625}=1.9728.
  \]
  Therefore `B_a(N)<D_{1,2}(N)` for all sufficiently large `N`, yielding a good representation.

**Useful diagnostic:** the stated baseline formula already gives
\[
K_0(1.77)=4(0.23-\log 0.77)\approx 1.9654590565<1.9728.
\]
Thus, conditional only on the validity and normalization of that baseline upper-bound derivation, an exponent around `1.77` would already beat the total lower constant. At `1.768`, the baseline is about `1.98386218`, so the anatomy-dependent Buchstab saving is genuinely needed for the paper's advertised rational exponent. This numerical check is diagnostic, not an independent proof of the analytic estimate.

**Source-to-source transfer audit performed by G771:**

- Bado does not merely cite a fixed-residue Bombieri–Vinogradov theorem. The paper routes the difficult prime-prime convolution through Lichtman's convolution propositions.
- Lichtman's Proposition 3.2 has a supremum over nonzero residue `a`, so the residue may be the growing Goldbach target `N`; it is not restricted to one externally fixed `a`.
- Lichtman's Proposition 5.2 similarly gives a well-factorable convolution estimate uniformly for `0<|a|<x^(1+epsilon)`, enough to accommodate `a=N` when `x` is on the Goldbach scale.
- Bado freezes the moving Buchstab cutoff on short intervals before applying the sieve weights, preventing the lower-sieve weight from depending individually on the outer prime in the forbidden way.
- The double Heath-Brown decomposition is used to reach the factorization regimes required by Lichtman's convolution estimates. The targeted check found no immediate fixed-target quantifier failure at this interface.

**Sign audit:** the key upper bound has the form “upper-sieve main contribution minus explicitly positive lower-sieve Buchstab contributions plus controlled errors.” The lower-sieve terms retain their physical `lambda^-` role. Absolute values are used on discrepancy/remainder estimates, not as a device to erase a sign and later reuse it. No immediate violation of the G771 sign rule was found.

**Unresolved verification burden:** G771 did not independently re-prove the entire preprint. In particular a hostile checker should rederive the transfer proposition, every factorization range in the double Heath-Brown split, endpoint losses, singular-series normalization, the coefficient bookkeeping in the bad-semiprime integral, and the two rational rectangle enclosures used to prove `K(221/125)<1.9728`.

**G771 classification:** `candidate_breakthrough`. Quantifiers and combinatorial architecture match the task; source maturity and unverified custom analytic steps prevent promotion.

### 3.4 Jared Duker Lichtman, Goldbach beyond square root

**Primary source:** Jared Duker Lichtman, *Primes in arithmetic progressions to large moduli, and Goldbach beyond the square-root barrier*, arXiv:2309.08522.  
Primary URL: https://arxiv.org/abs/2309.08522

**Status at cutoff:** primary preprint version located; no journal publication was found in the targeted status search.

**Quantifier fact that matters:** for the large-residue regime the paper provides distribution/convolution estimates uniform for residues up to approximately the ambient scale. In particular, Proposition 3.2 takes a supremum over `a != 0`, and Proposition 5.2 takes a supremum over `0<|a|<x^(1+epsilon)`. This is why these propositions can serve a fixed but growing Goldbach target `a=N`.

The corresponding exponent with the Kim–Sarnak value in the large-residue theorem is `153/256 ≈ 0.59765625`, just under `0.6`; Runbo Li's 2026 Chen calculation uses the resulting Goldbach-side distribution strength.

**G771 classification:** `literature`, quantifier-compatible analytic input. It is an upper/distribution tool, not a parity-breaking conclusion by itself.

### 3.5 Alexandru Pascadi, exponents `5/8` and `3/5`

**Primary source:** Alexandru Pascadi, *On the exponents of distribution of primes and smooth numbers*, arXiv:2505.00653, v2 2025-06-29.  
Primary URL: https://arxiv.org/abs/2505.00653

**Status at cutoff:** arXiv preprint in the source/status search performed.

The theorem supplies impressive triply well-factorable / upper-bound linear-sieve distribution exponents, including `5/8` and `3/5` regimes, and later a signed modified-sieve formulation. But the relevant theorem fixes a nonzero residue `a` and permits the implied constant to depend on `a`.

For G771 that is a decisive mismatch: in binary Goldbach the progression residue is the adversarial target `N`, which grows with the scale. One may not set a theorem's fixed parameter `a` equal to the changing target `N` without a uniformity statement.

**G771 classification:** comparison / `no-go` for direct fixed-target use. Its factorization ideas may inspire a future Goldbach-uniform theorem, but the published quantifiers audited here are insufficient.

### 3.6 Jie Wu double sieve

**Primary historical source:** Jie Wu, *Chen's double sieve, Goldbach's conjecture and the twin prime problem*, *Acta Arithmetica* 131 (2008), 367–387; arXiv:0709.3764.  
Primary URL: https://arxiv.org/abs/0709.3764

Li–Liu explicitly cite Wu's double sieve when noting the parameter refinement `1.9 -> 1.894`. This is a genuine weighted/double-sieve improvement but does not, by itself, create the separate fixed-target bad-semiprime upper bound needed to cross the remaining parity-sensitive gap.

**G771 classification:** compatible historical ingredient; parameter refinement only.

### 3.7 Other 2025–2026 items screened

- Runbo Li, *On Chen's theorem, Goldbach's conjecture and almost prime twins III* (2025 preprint): short-interval `p+P_r` lower bounds. Interesting but not the needed global bad-semiprime upper count.
- Runbo Li, *Primes in arithmetic progressions to large moduli, and refinements of Harman's sieve*, arXiv:2602.20917 (2026 preprint): constructs prime-indicator majorants/minorants with strong bilinear/trilinear modulus ranges. No theorem was identified in G771 that directly yields the required one-count fixed-target bad-semiprime upper bound; treat as a possible future analytic input, not a present bridge.

---

## 4. Quantifier / sign / status matrix

| Source | Every sufficiently large fixed even `N`? | Sign/parity structure | Numerics relevant here | Status / G771 verdict |
|---|---:|---|---|---|
| Li–Liu 2026 | Yes | Explicit signed decomposition; positive `S6` exposes lower-bound obstruction | `(1+1.9)`, remark `(1+1.894)` | arXiv v2; compatible benchmark |
| Runbo Li 2026 | Yes | Modified `lambda^+/-`, switching, signed weighted inequality | `D_{1,2} >= 1.9728 C(N)N/log^2N` | Published; positive input |
| Bado 2026 | Yes, as claimed | Upper bad-count minus physical lower-sieve Buchstab contributions | `(1+1.768)`; optimized numerical threshold ~`1.7510558` not theorem | Fresh unrefereed preprint; **candidate_breakthrough** |
| Lichtman | Yes for the needed convolution residue range | Distribution/error estimates; no parity conclusion alone | large-residue exponent `153/256` with Kim–Sarnak | Compatible preprint input |
| Pascadi | **No direct uniformity:** residue `a` fixed | Has upper/lower modified sieve weights | `5/8`, `3/5` regimes | Direct fixed-target **no-go** |
| Wu | Classical fixed-N Chen framework | Double sieve | enables Li–Liu's remarked `1.894` tuning | Historical ingredient |

---

## 5. What this changes for the main project

The useful abstraction is no longer “improve the total `p+P2` lower bound a little more.” Runbo Li already puts that total lower count at `1.9728`. The actionable target is:

> For a chosen `a<1.9`, prove uniformly for every sufficiently large fixed even `N` that the bad balanced-semiprime subcount satisfies
> \[
> B_a(N)<1.9728\,C(N)N/(\log N)^2.
> \]

Bado's preprint claims exactly this and demonstrates that the threshold is numerically close enough that ordinary well-factorable convolution estimates already reach roughly `a=1.77`, with a parity-sensitive Buchstab/anatomy saving reaching the rational `1.768` theorem claim.

This suggests the next research effort should not disperse across generic sieve improvements. It should concentrate hostile independent checks on the Bado transfer and then attempt to reproduce or improve the bad-semiprime coefficient inside the project's own notation.

### Recommended adversarial follow-ups

1. **Blind reconstruction of the baseline bad-count.** Starting only from Runbo Li's `1.9728` theorem and Lichtman's primary convolution propositions, independently derive the coefficient `K_0(a)=4(2-a-log(a-1))` and its normalization.
2. **Hostile audit of Bado's key distribution-transfer proposition.** Verify every range after the double Heath-Brown decomposition, especially the transition from prime-prime product to Lichtman's Proposition 5.2 / Proposition 3.2 and all endpoint `epsilon` losses.
3. **Independent rational enclosure.** Recompute the anatomy correction and prove `K(221/125)<1233/625` with exact rational or interval arithmetic; do not trust floating-point plots.
4. **One-count/sign audit.** Track each lower-sieve weight and Buchstab subtraction symbolically from the original count to the final upper bound, checking that no positive norm has destroyed a sign that is later reused.
5. **Status watch.** Check whether the Bado preprint acquires an arXiv version, revised version, correction, independent citation, referee report, or journal publication; compare versions before importing any theorem.

---

## 6. Claim-status ledger

- `literature`: Li–Liu `(1+1.9)` as stated in arXiv v2; Runbo Li's published `1.9728` fixed-target lower bound; the quoted primary Lichtman/Pascadi/Wu theorem statements.
- `candidate_breakthrough`: Bado's claimed `(1+1.768)` and the associated fixed-target bad-semiprime upper-bound architecture.
- `finite_verified` / diagnostic only: the arithmetic evaluation `K_0(1.77) ≈ 1.9654590565` and `K_0(1.768) ≈ 1.9838621833` from the preprint's stated baseline formula.
- `open`: independent verification of Bado's custom transfer, bookkeeping and rational correction; any further movement toward `(1+1)`; binary Goldbach itself.

## Final conclusion

**Goldbach remains OPEN.** G771 did not find a published theorem that eliminates the parity obstruction. It did find a highly relevant 19-Aug-2026 preprint whose quantifiers, subtraction logic, and cited distribution inputs are unusually well matched to the project's fixed-target requirements and which claims `(1+1.768)`. That preprint should be treated as an urgent hostile-audit target, not as established truth.
