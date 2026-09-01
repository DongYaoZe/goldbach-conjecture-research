# G851 RESULT — hostile duplicate of the repaired Bado Proposition 4.5

Date: 2026-09-01  
Target: one adversarial sufficiently large fixed even integer `N` throughout.  
Task mode: hostile duplicate / independent reconstruction because `outputs/G850` was still absent at the final dependency gate.  
Verdict: **PASS for the repaired Proposition 4.5^R; FAIL as a verbatim certification of Bado's printed Proposition 4.5.**  
Goldbach status: **OPEN**.

## 1. Executive verdict

I reconstructed the repaired distribution-transfer proposition that G850 was intended to write and then tried to break every exponent and source interface against the primary Lichtman and Maynard texts.

The repaired theorem survives.

There is a source-legal theorem, with the same paper-used principal exponent range,

\[
\frac{21}{50}<\rho<\frac12,
\qquad
\max\{1/9,1-2\rho\}<s<\frac{19}{96},
\]

on compact subranges with fixed positive endpoint margins, and with total lower-sieve modulus

\[
\ell d\le x^{\vartheta(s)-\delta},
\qquad
\vartheta(s)=\min\left\{
\frac{1+s}{2},
\frac{32-34s}{39},
\frac{57}{64}-\frac{3s}{2}
\right\}.
\]

Here `x` is the local prime-pair product scale, `x=N^{1+o(1)}` (in Bado's application `N/(log N)^K \ll x\ll N`), `ell~x^s` is the first exposed Buchstab prime, and `d` is the modified lower-linear-sieve modulus supported on primes below the frozen cutoff and coprime to `N`.

The repairs required before invoking the primary theorems are all local and cost no principal exponent:

1. carry `(ell d,N)=1` from the physical Goldbach sieve support rather than deleting non-coprime discrepancy moduli after the fact;
2. freeze the moving Buchstab cutoff by positivity plus elementary residue-class counting, with the **positive freezing error kept with its correct sign**;
3. use a separate Heath–Brown threshold and source-theorem epsilon so the first well-factorable block is never `<1`;
4. separate the `d_i=1` atoms before dyadic notation;
5. remove the two Heath–Brown logarithms by a source-derived two-variable Abel/partial-summation corollary, not by claiming there is at most one log;
6. delete divisor-bounded coefficient tails using Lichtman's divisor-function lemma / the explicit tail step in the proof of his Type-II proposition, using his Siegel–Walfisz-maintenance lemma only for the purpose it actually states;
7. separate coupled product/range inequalities with Lichtman's residue-uniform separation lemma;
8. restrict the prime-power-removal lemma to the actual arithmetic-progression discrepancy, where the modulus sum is divisor/polylogarithmically controlled.

After these changes, every Type-II cell and every no-medium two-large cell is covered. I found no hidden fixed-target averaging, no uncovered exponent cell, no coefficient depending illegally on the running source modulus, no sign resurrection after an absolute-value norm, and no physical double count.

The result is therefore:

> **Repaired Proposition 4.5^R: PASS.** The printed Bado Proposition 4.5 is not itself certified verbatim because several of the repairs above are genuinely absent or misstated in the preprint. The repaired theorem is an internal project theorem assembled from the primary source interfaces, not a claim that the August-2026 preprint is already correct as published.

This theorem by itself does not prove Goldbach. It is only the difficult distribution-transfer module in the candidate `(1+1.768)` route. Binary Goldbach remains **OPEN**.

---

## 2. Dependency chronology and evidence boundary

The G851 packet says to audit G850 if available, otherwise independently build the same repairs from primary sources.

At the final dependency gate:

- `G850`: **absent**. The fallback clause therefore applies.
- `G824`: by the time G851 checked it, it had become read-only/hash-valid. It is an unrelated M2 branch and is **not used** in this proof.
- `G830`: had `RESULT.md` but no `RESULT.sha256` and was still not frozen under the packet's gate. It is **not used** positively.

Frozen repair-ledger results G798--G804 and G808--G809 were used to identify hostile failure modes and required repairs. Positive external theorem use was independently checked against primary source text; no sibling summary is substituted for a primary theorem statement.

Relevant frozen RESULT hashes at the G851 gate:

- G798: `e4cba68cab215c864cf55637cce992abc1ff921121762d80f58bf4ed299442fd`
- G799: `008309f922ac73f2e2647e9f5f3be5e824c7e72f182e231238e28ec71a458b03`
- G800: `3b6bccab19a9b760ac8be755f33f4c6b63b65a90f7cbef859dd0751da2d81ac5`
- G801: `38352019420c6c5837286a8692ed228de181c33de5bbaf64e1865f80e622b289`
- G802: `e6535774dd57ab973894e5416cbdd3306cd30704e1e1c1e45c8aafb47220d7c1`
- G803: `1888019c85b1d582687239af7a9aaf6effe1367ab404ffbdcf9739a5d76511f8`
- G804: `59bfff1075c1686ff2ffa1ea9428495abe86aa7fe8f1d47cdd7428d43e90b446`
- G808: `50badacfbd3087acf7d1dfa2c612b591abfee07ca4ad923e6d5c920f2236e5a1`
- G809: `a37edfbcaaa8c73b6dece1c38d9db98e714a126bafef46a3943c9c241d271b98`

---

## 3. Primary source interfaces independently re-read

### 3.1 Lichtman

Primary local archive:

`literature/lichtman_2309.08522_source.tar`

SHA-256:

`a9ddb5eb9b402aa9b934dfdf5cf8f347bea64dbd2c82b6dd58299ac144a8425f`.

Main TeX: `primesAPGold2.tex`.

The following source interfaces were re-read directly.

**Proposition 3.2, divisor function in progressions** (TeX lines 516--529): if

\[
N_1,N_2\ge x^{3\epsilon},\qquad N_1N_2M\asymp x,
\]

and

\[
Q\le (x/M)^{2/3-3\epsilon},
\]

then the absolute discrepancy sum over `q~Q,(q,a)=1` is `O_A(x log^{-A}x)`, uniformly in every nonzero residue `a`. The statement explicitly permits one factor `log n_1`.

**Lemma 4.1 / divisor-function bound** (TeX lines 647--658): on intervals longer than `q x^epsilon`, divisor powers in one residue class have the needed Shiu-type bound.

**Lemma 4.2 / separation of inequalities** (TeX lines 666--680): finitely many coupled monomial inequalities may be frozen into short independent intervals at arbitrary logarithmic cost, uniformly in the residue.

**Lemma 4.3 / Siegel–Walfisz maintenance** (TeX lines 693--701): a rough divisor-bounded sequence that is already Siegel–Walfisz stays Siegel–Walfisz after a divisor-value cutoff. This lemma is not a tail-negligibility theorem.

**Proposition 5.2, well-factorable estimate for convolutions** (TeX lines 1176--1194): for `UV~x`, 1-bounded `alpha_u,beta_v`, with the short `alpha` rough and Siegel–Walfisz, and 1-bounded modulus arrays supported on factors coprime to the residue, one has arbitrary logarithmic saving if

\[
Q_1<Ux^{-\epsilon},
\]
\[
U^2Q_2Q_3^2<x^{1-8\epsilon},
\]
\[
|a|^\theta UQ_1Q_2^5Q_3^2<x^{2-15\epsilon},
\]
\[
(UQ_3/Q_2)^{2\theta}UQ_1Q_2^5Q_3^2<x^{2-15\epsilon}.
\]

Crucially the statement contains

\[
\sup_{0<|a|<x^{1+\epsilon}},
\]

so the growing fixed Goldbach residue is legal when `a=N` and `x=N^{1+o(1)}`.

**Tail removal in the proof** (TeX lines 1273--1279): Lichtman explicitly uses the divisor-function lemma to discard the set where the coefficient size exceeds a large logarithmic power, normalizes the retained sequences to 1-bounded, and then uses Lemma 4.3 only to preserve the short sequence's Siegel–Walfisz property.

**Modified Iwaniec linear-sieve weights** (TeX lines 1627--1630): the modified upper/lower weights have the same sieve bounds and are well-factorable.

**Anatomy function** (TeX lines 1355--1357): at residue exponent `alpha=1`, `theta=7/32`, the source function is exactly

\[
\vartheta(s)=\min\left\{
\frac{1+s}{2},
\frac{32-34s}{39},
\frac{57}{64}-\frac{3s}{2}
\right\}.
\]

The arXiv primary record checked on 2026-09-01 still exposes the same 2023 manuscript and no corrected/withdrawn replacement was found in the targeted status check.

### 3.2 Maynard

Primary text copy used:

`outputs/G38/maynard_2006.07088.txt`

SHA-256:

`2e0df5ebe4d469cb8261ab9e167f46faa655ebfa81de7d88d48efb03614b2e48`.

This is James Maynard, *Primes in Arithmetic Progressions to Large Moduli II: Well-Factorable Estimates*, now published in *Memoirs of the AMS* 306 (2025), no. 1543.

The key extra check for G851 is the proof of Maynard Proposition 5.2, text lines approximately 834--871. After truncating the divisor-bounded coefficient, Maynard separates the two large rough variables into arbitrary subintervals and then converts them into two smooth factors. He states that a factor `log n_1` merely modifies the smooth functions.

That proof gives the following immediate corollary, needed here and stronger than the displayed one-log sentence:

> **Two-log corollary.** The same Proposition-5.2 discrepancy bound holds with a factor `(log n_1)(log n_2)` at the cost of two fixed powers of `log x`.

Indeed the proof has separate smooth factors for `n_1` and `n_2`; multiplying both by their logarithms only changes the derivative bounds by fixed logarithmic powers. Equivalently, because the post-separation estimate is uniform on arbitrary subintervals in each large variable, two-dimensional Abel summation supplies the same conclusion. This closes the literal double-Heath–Brown log gap found in G800 without inventing a new distribution theorem.

The AMS record checked on 2026-09-01 confirms the published 2025 Memoirs version; no correction or withdrawal affecting this proposition was found.

### 3.3 Bado status boundary

The target manuscript is Idriss Olivier Bado, *Restricted almost-prime representations in the binary Goldbach problem*, August 2026. The current ResearchGate-indexed record still lists it as a full-text preprint. G851 does not treat the preprint itself as established literature.

Because G850 was unavailable, G851 does not claim a line-by-line audit of a nonexistent repaired manuscript. Instead it constructs the corrected theorem below and verifies each positive theorem interface directly.

---

## 4. Repaired Proposition 4.5^R — precise boxwise form

Fix a compact set of parameters

\[
\frac{21}{50}+\delta_0\le \rho\le \frac12-\delta_0,
\]

\[
\max\{1/9,1-2\rho\}+\delta_0\le s\le \frac{19}{96}-\delta_0
\]

for some fixed `delta_0>0`. Let a local dyadic prime-pair box have

\[
r\asymp x^\rho,\qquad q\asymp x^{1-\rho},
\qquad N/(\log N)^K\ll x\ll N.
\]

Let

\[
\ell\asymp x^s
\]

be a Buchstab prime with `ell` not dividing `N`. Freeze its moving inner cutoff to a packet endpoint `Y<ell`, with

\[
\ell/Y=1+O((\log N)^{-B}).
\]

Let `lambda_Y^-(d)` be the modified lower linear-sieve weight of level

\[
D_\ell=x^{\vartheta(s)-s-\delta_1},
\]

supported on `d|P_N(Y)`, where

\[
P_N(Y)=\prod_{p<Y,\ p\nmid N}p.
\]

Then for every fixed `A>0`, after the standard finite dyadic/Heath–Brown/separation decomposition, the total discrepancy attached to

\[
\ell d\le x^{\vartheta(s)-\delta_1}
\]

is

\[
O_A\!\left(\frac{x}{(\log x)^A}\right),
\]

uniformly for the fixed adversarial target `N`, provided the small constants are chosen in the hierarchy proved below.

The coefficient support satisfies

\[
(d,N)=1,\qquad (\ell,N)=1,
\]

physically from `P_N`, and every sign from the lower-sieve weight and the exact Heath–Brown identities is retained until the discrepancy term is put behind an absolute-value norm.

The theorem includes both:

1. a Type-II branch using Lichtman Proposition 5.2;
2. a no-medium complementary branch using Lichtman Proposition 3.2.

No target averaging occurs.

---

## 5. Explicit parameter hierarchy: lower-Type-II endpoint is genuinely closed

This is the most important repair to make non-verbal.

Let `e>0` be the epsilon used in the source distribution propositions. Choose

\[
\eta=4e
\]

as the Heath–Brown medium-variable threshold, and define

\[
\vartheta_*(s)=\vartheta(s)-20e.
\]

Take `e` sufficiently small compared with the fixed endpoint margin `delta_0`; for example the diagnostic choice `e=10^{-3}` is far inside every inequality, but the proof only needs some fixed sufficiently small `e`.

In a Type-II cell choose an isolated factor

\[
U=x^\nu,
\qquad 4e\le\nu\le\frac13-4e.
\]

Factor the remaining lower-sieve level into source blocks

\[
Q_1=x^{\nu-2e},
\qquad Q_2=x^s,
\qquad Q_3=x^{\vartheta_*(s)-s-\nu+2e}.
\tag{5.1}
\]

### 5.1 Positivity of the factor levels

The first exponent satisfies

\[
\nu-2e\ge 2e>0,
\]

so the old `Q_1<1` defect is gone.

On the whole paper-used `s` range,

\[
\vartheta(s)-s\ge \frac{19}{48}.
\]

Therefore, at the worst `nu=1/3-4e`,

\[
\log_x Q_3
\ge
\frac{19}{48}-\frac13-14e
=
\frac1{16}-14e.
\]

Hence `Q_3>1` once `e<1/224`.

### 5.2 Source condition 1

\[
Q_1=x^{\nu-2e}<x^{\nu-e}=Ux^{-e}.
\]

The strict inequality has an explicit `e` margin.

### 5.3 Source condition 2

The exponent of `U^2Q_2Q_3^2` is

\[
2\vartheta(s)-s-36e.
\]

Since `vartheta(s)<=(1+s)/2`, this is at most

\[
1-36e<1-8e.
\]

There is a `28e` reserve.

### 5.4 Source condition 3

Because `x=N^{1+o(1)}`, after increasing `N` we may harmlessly reserve

\[
N^\theta\le x^{\theta+e}.
\]

The remaining factor in condition 3 has exponent

\[
2\vartheta(s)+3s-38e.
\]

Using

\[
\theta+2\vartheta(s)+3s\le2
\]

from the third branch of `vartheta`, the complete exponent is at most

\[
2-37e<2-15e.
\]

There is a `22e` reserve.

### 5.5 Source condition 4

The ratio `UQ_3/Q_2` has exponent

\[
\vartheta(s)-2s-18e.
\]

Thus the complete left exponent is

\[
2\theta(\vartheta(s)-2s)+2\vartheta(s)+3s-(38+36\theta)e.
\]

The principal part is at most `2` by the middle branch of `vartheta`. With `theta=7/32`, the epsilon reserve relative to the required `2-15e` is

\[
(23+36\theta)e
=\frac{247}{8}e>0.
\]

All four source conditions are therefore satisfied simultaneously, not merely at principal-exponent level.

This explicitly repairs the lower-Type-II cell; no interval `e<=nu<2e` remains.

---

## 6. Unit atoms in the well-factorable split

A hostile detail not isolated in the earlier ledger is the atom `d_i=1`.

Well-factorability permits factors supported on `1<=d_i<=D_i`. Lichtman's dyadic notation `q~Q` means `Q<q<=2Q`, so the integer `1` is not literally contained in a `Q=1` dyadic block.

The repaired proof therefore separates the finitely many cases

\[
d_1=1\quad\text{and/or}\quad d_3=1
\]

before dyadic subdivision. For the non-unit part, ordinary dyadic blocks apply. For a unit atom, suppress that source-factor summation and run the same proof with the factor fixed to `1`; every size inequality becomes weaker. This is a direct lower-dimensional corollary of the source proof, not an appeal to a nonexistent dyadic interval containing `1`.

The same convention repairs any neutral-factor atom in the baseline transfer.

No exponent or main-term cost is introduced.

---

## 7. Two Heath–Brown logarithms: source-legal removal

Applying the `k=3` Heath–Brown identity separately to `Lambda(r)` and `Lambda(q)` can produce two physical logarithmic factors. Therefore the statement “at most one log” is not accepted.

The repair has two versions, both source-legal.

### Type-II branch

After coefficient-tail deletion and separation of coupled inequalities, the proof of Lichtman Proposition 5.2 is uniform on arbitrary subintervals of the short and long variables. Two-dimensional Abel summation therefore removes any two logarithmic weights at a cost `O(log^2 x)`. The requested source estimate is simply invoked with `A` increased by a fixed amount.

This keeps the short coefficient in its unweighted `1`/`mu` rough Siegel–Walfisz class when the proposition itself is applied.

### Two-large fallback

Maynard's proof of his Proposition 5.2 explicitly has two separate smooth factors for the two large rough variables and states that a `log n_1` factor merely modifies the smooth functions. Repeating the identical modification for the second smooth factor gives a two-log corollary. Thus a box carrying

\[
(\log n_1)(\log n_2)
\]

is bounded with the same exponent range and two additional fixed logarithmic powers.

The double-log gap is therefore closed end to end.

---

## 8. No-medium complement and Proposition 3.2

Classify each Heath–Brown factor as

- small: exponent `<4e`;
- medium: exponent in `[4e,1/3-4e]`;
- large: exponent `>1/3-4e`.

If there is a medium factor, the Type-II branch above applies.

Suppose there is no medium factor. Each prime expansion has at most six factor variables. Since `rho>21/50` and `1-rho>1/2`, all-small products are impossible for sufficiently small `e`. Also, two large factors inside either single prime expansion are impossible because

\[
2(1/3-4e)>29/50
\]

for sufficiently small `e`, while both prime exponents are `<29/50`.

Hence there is exactly one large variable from the `r` expansion and exactly one large variable from the `q` expansion. The remaining at most ten factors have total product

\[
M\le x^{40e}.
\]

The two large scales satisfy

\[
N_1,N_2>x^{1/3-4e}>x^{3e}
\]

for small `e`, as required by Lichtman Proposition 3.2.

The total source modulus is at most

\[
Q\le x^{\vartheta(s)-20e}\le x^{153/256-20e}.
\]

The source permits

\[
Q\le (x/M)^{2/3-3e}
\ge x^{(1-40e)(2/3-3e)}.
\]

The exponent margin is

\[
\frac{53}{768}-\frac{29}{3}e+120e^2,
\]

which is positive for all sufficiently small fixed `e`. At `e=10^{-3}` it is approximately `0.05946`.

Thus the fallback has a large fixed power reserve.

### Modulus one-count

All prime factors of `d` are below the frozen cutoff `Y<ell`. Therefore `ell` is the unique largest prime factor of `ell d`, and the map

\[
(\ell,d)\mapsto \ell d
\]

is injective. Since the modified sieve coefficient is 1-bounded, the weighted sum is dominated by the unweighted absolute modulus sum in Proposition 3.2 with no hidden representation multiplicity.

---

## 9. Moving-cutoff freezing: elementary and sign-correct

Let `Y<ell<=Y(1+eta_B)` with

\[
\eta_B=(\log N)^{-B}.
\]

Buchstab gives the exact nonnegative difference

\[
S(\mathcal A_\ell,Y)-S(\mathcal A_\ell,\ell)
=
\sum_{Y\le p<\ell}S(\mathcal A_{\ell p},p)
=:E_{\ell,Y}\ge0.
\]

Because the whole Buchstab layer is subtracted,

\[
-S(\mathcal A_\ell,\ell)
=-S(\mathcal A_\ell,Y)+E_{\ell,Y}.
\tag{9.1}
\]

The positive error in (9.1) must not be dropped.

For the magnitude, discard the remaining sifting condition by positivity. In one fixed physical prime-pair box, a product `rq` has unique factorization with the prescribed orientation, so

\[
\#\mathcal A_{\ell p}
\ll \frac{x}{\ell p}+1.
\]

A short packet has `O(eta_B Y)` candidate integers for each of `ell,p`; hence its total error is

\[
O(\eta_B^2 x+\eta_B^2Y^2).
\]

There are `O(eta_B^{-1})` packets across one fixed dyadic `ell` range, so

\[
E_{\rm freeze}
\ll \eta_B x+\eta_B Y^2.
\]

Since

\[
Y\le x^{19/96+o(1)},
\]

`Y^2=x^{19/48+o(1)}` is power-saving. Taking `B` after the desired final logarithmic exponent `A` makes the freezing error `O_A(x log^{-A}x)`.

No distribution theorem is used to prove the freezing step, so there is no circularity.

---

## 10. Physical coprimality support

The discrepancy theorem requires source modulus factors coprime to the residue.

The repaired proof does not argue that non-coprime moduli have no congruence solutions. That argument is false for a discrepancy because its expected term may remain.

Instead, from the start,

\[
d\mid P_N(Y),
\qquad
P_N(Y)=\prod_{p<Y,p\nmid N}p,
\]

so `(d,N)=1`. Buchstab likewise exposes only `ell` not dividing `N`. Therefore

\[
(\ell d,N)=1
\]

physically. Any well-factorable factors of `d` inherit coprimality with `N`.

This exactly matches the support hypothesis of Lichtman Proposition 5.2 and the `(q,a)=1` condition of Proposition 3.2.

---

## 11. Divisor-tail truncation and 1-boundedness

A grouped Heath–Brown coefficient can be only divisor-bounded. Proposition 5.2 requires 1-bounded short and long coefficients.

The repaired proof copies the primary source's actual order:

1. choose a large fixed cutoff `T=(log x)^C`;
2. use the divisor-function-in-progressions bound to discard the set where a grouped coefficient exceeds `T`, with arbitrary logarithmic saving;
3. normalize retained coefficients by `T` (or by the product of the finite logarithmic envelopes);
4. use Lichtman's Lemma 4.3 only when needed to retain Siegel–Walfisz for the truncated rough short coefficient;
5. invoke Proposition 5.2 with the requested saving exponent increased by the finite normalization loss.

The long variable in the Type-II branch has size at least `x^{2/3+O(e)}`, whereas the total modulus is at most `x^{153/256+O(e)}`. The fixed gap

\[
\frac23-\frac{153}{256}=\frac{53}{768}
\]

ensures the Shiu/Lichtman divisor bound is being used on intervals longer than the modulus by a fixed power once the parameter hierarchy is chosen.

No unsupported invocation of Lemma 4.3 remains.

---

## 12. Coupled range inequalities

The double Heath–Brown expansion carries coupled conditions specifying that the factors assigned to the physical `r` product and those assigned to the physical `q` product remain in their original dyadic/short ranges.

These conditions are not silently dropped.

Lichtman's separation lemma applies to finitely many monomial inequalities and is uniform in the residue. Apply it before the Type-II or Proposition-3.2 estimate. It replaces the coupled box by a polylogarithmic number of independent short intervals plus an arbitrarily log-saving error.

The total source modulus lies between fixed positive powers of `x`, so the lemma's modulus-range condition is respected on the paper-used region. All polylogarithmic entropy is paid by asking the final distribution theorem for a larger `A`.

---

## 13. Prime powers: corrected arithmetic-discrepancy lemma

The generic assertion “proper prime powers are negligible for any bounded kernel” is false because it can forget the outer modulus sum.

For the actual AP discrepancy, fix a pair `(u,v)`. The absolute modulus contribution is bounded by a divisor-type expression

\[
\sum_{\ell,d}|\lambda_d|
\left(
\mathbf 1_{\ell d\mid uv-N}
+\frac1{\varphi(\ell d)}
\right).
\]

Because every prime factor of `d` is `<Y<ell`, the representation of a modulus as `ell d` is unique. The congruence part is therefore `N^{o(1)}` via the divisor function of `|uv-N|`. The expected part is at most a fixed polylogarithmic factor from the harmonic `1/phi` sums.

The number of proper prime powers in a dyadic interval of length `R` is `O(R^{1/2}log R)`. Hence the total proper-prime-power contribution is

\[
(R^{1/2}Q+RQ^{1/2})N^{o(1)}.
\]

On the paper-used range `R>=x^{21/50+o(1)}` and `Q>=x^{1/2+o(1)}`, this has at least the power saving

\[
x^{-21/100+o(1)}
\]

relative to `RQ`. Thus it beats every fixed logarithmic power.

The corrected lemma is sufficient for the application and makes no arbitrary-kernel claim.

---

## 14. Rough support and Siegel–Walfisz

The isolated Type-II short coefficient must be rough and Siegel–Walfisz.

The repaired proof retains the rough support before the Heath–Brown expansion, exactly as Lichtman's own prime decomposition does. The resulting `1` or `mu` short factor is used with the inherited `P^-(u)>=z_0` support. If a divisor-value cutoff is imposed, Lichtman's Lemma 4.3 preserves its Siegel–Walfisz property.

No roughness condition is regenerated after it has been discarded.

---

## 15. Sign chronology and one-count firewall

The repaired theorem is compatible with the physical sign ledger.

1. A physical bad semiprime has the orientation `r<=q` and belongs to one `rho` block.
2. The one-step Buchstab identity is exact: initial term **minus** nonnegative exposed-prime layers.
3. Each exposed `ell` is the first eligible sieve prime, so the physical layer is counted once.
4. Freezing satisfies equation (9.1): replacing `ell` by `Y` in a globally negative layer creates a **positive** error term, which is retained and bounded.
5. A lower-sieve weight lower-bounds the positive layer; because the layer is globally subtracted, the improved lower bound yields a negative correction to the bad-count upper coefficient.
6. Modified lower-sieve coefficients remain signed. Their well-factorable decomposition is algebraic, not a positivity replacement.
7. The correct Heath–Brown/Möbius signs are retained in each exact decomposition box. The displayed sign in Lichtman's arXiv-v1 Heath–Brown lemma appears globally reversed relative to the standard identity; the repaired proof uses the algebraically correct identity rather than importing that display typo.
8. When a box is finally bounded by an absolute discrepancy norm, its internal Möbius/logical sign is erased. It is never reused later to obtain a main-term saving.
9. The factorization `d=d_1d_3` and the dyadic/source decompositions are coefficient representations, not new physical representations. They do not change the one-count.

I found no sign resurrection or physical double counting in Proposition 4.5^R.

---

## 16. Fixed target versus averaged target

The Goldbach target is one arbitrary fixed even `N` throughout.

No theorem averaged over `N` is used positively.

For Lichtman Proposition 5.2, the theorem itself takes a supremum over

\[
0<|a|<x^{1+e}.
\]

Since `x>=N/(log N)^K`, for every fixed `e>0` and sufficiently large `N`,

\[
N<x^{1+e}.
\]

Thus `a=N` is a legal literal substitution.

Lichtman Proposition 3.2 is even stronger on this point: its statement takes `sup_{a\ne0}`.

The packaged anatomy result in Lichtman's later section, whose implied constant can depend on a fixed residue, is not substituted for these uniform propositions.

---

## 17. Hostile exponent audit summary

With `theta=7/32`, the anatomy function has balance point

\[
s=\frac{25}{128}
\]

and maximum

\[
\vartheta_{\max}=\frac{153}{256}.
\]

On the paper-used interval `s<=19/96`,

\[
\vartheta(s)-s\ge\frac{19}{48}.
\]

For the representative diagnostic choice

\[
e=10^{-3},\qquad \eta=4e,\qquad \vartheta_*=\vartheta-20e,
\]

G851's exact-rational/grid checker found:

- minimum `Q_1` exponent: `1/500=0.002`;
- minimum `Q_3` endpoint reserve: `97/2000=0.0485`;
- condition-2 reserve over source requirement: `7/250=0.028`;
- conservative condition-3 reserve: `11/500=0.022`;
- condition-4 reserve: `247/8000=0.030875`;
- no-medium Proposition-3.2 fallback reserve: `47571/800000=0.05946375`;
- prime-power relative power saving: at least `21/100`.

The grid contained `150851` Type-II parameter cells and found no violation. This computation is **diagnostic only**; the symbolic inequalities above are the proof.

---

## 18. PASS / REPAIR / FAIL ledger

| Cell / interface | Printed Bado text | Repaired Proposition 4.5^R |
|---|---|---|
| Fixed growing residue in Lichtman Prop. 5.2 | essentially intended correctly | **PASS** |
| Uniform residue in Prop. 3.2 | intended correctly | **PASS** |
| Principal formula for `vartheta(s)` | correct | **PASS** |
| Lower Type-II endpoint `Q1>=1` | gap | **PASS after `eta=4e` hierarchy** |
| Third Type-II factor `Q3>=1` | under-explained | **PASS with `1/16-14e` reserve** |
| Two Heath–Brown logs | printed claim insufficient/false in general | **PASS via source-derived two-log corollary** |
| Divisor-bounded long coefficient | wrong pinpoint citation | **PASS via divisor-tail step + normalization** |
| Moving cutoff | source argument incomplete/circular-looking | **PASS via elementary counting, correct `+E` sign** |
| `(ell d,N)=1` | wrong stated reason | **PASS from physical sieve support** |
| Coupled product inequalities | too compressed | **PASS via Lichtman separation lemma** |
| Proper prime powers | generic lemma too strong | **PASS for actual AP discrepancy** |
| Unit factor atoms | not explicitly handled | **PASS after separate atom split** |
| Sign chronology | several sentences need explicit firewall | **PASS after sign ledger** |
| Physical one-count | compatible after existing endpoint/survivor repairs outside this proposition | **PASS for this transfer module** |

---

## 19. What this does and does not promote

G851 **does promote the repaired distribution-transfer module** to a hostilely duplicated internal proved-lemma status, subject to the primary theorem inputs exactly stated above.

It does **not** retroactively turn Bado's August-2026 manuscript into a verified published proof: the printed Proposition 4.5 omits/misstates several of the repairs.

It also does not by itself prove Bado's entire `(1+1.768)` theorem. That conclusion additionally needs the repaired physical terminal-sieve endpoint/coprimality bookkeeping, singular-series normalization, numerical coefficient comparison, and the published Runbo Li lower-bound interface. Those modules have separate audits and must be integrated by the parent after G850/G851.

Even Proposition `(1+1.768)`, if ultimately accepted, is strictly weaker than binary Goldbach.

\[
\boxed{\text{Goldbach remains OPEN.}}
\]

## 20. Final conclusion

**G851 verdict: PASS for the repaired Proposition 4.5^R.**

The hostile duplicate found one additional bookkeeping point—the unit atoms in the well-factorable factorization—but no fatal analytic obstruction. Once those atoms and the previously identified local defects are repaired explicitly, the proof is source-legal end to end on the original paper-used exponent range. The most delicate cells have fixed positive margins, and the two-log problem is closed directly from Maynard's primary proof rather than by an unsupported assertion.

The correct parent-facing statement is therefore:

> A fully repaired Bado Proposition 4.5 exists with the advertised anatomy function and exponent range. G851 independently hostilely certifies that repaired transfer. The original preprint proposition is still not valid verbatim, and Goldbach remains open.
