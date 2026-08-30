# G51 TRACE — hostile audit of Route021

Date: 2026-08-29
Durable session: s_8208c23e954ddbe8b5d1cdf2
LWS child: goldbach-g51-260829

## 1. Governing inputs read

Read `00_RESEARCH_PROTOCOL.md`, `tasks/G51.md`, `synthesis/PARENT_ROUTE_021_uniform_titchmarsh_mobius_modulus_mismatch.md`, `synthesis/PARENT_ROUTE_019_FI_neutralization_and_trilinear_core.md`, and the local primary-source TeX `literature/assing_blomer_li_2005.13915.tex`.

No shared synthesis file was modified. All G51 writes are confined to `outputs/G51/`.

## 2. ABL Section 4 mapping — independent source check

ABL Theorem `thm-dr` (source lines 206–223) sums over five variables `(c,d,n,r,s)` with arbitrary coefficient `b_{n,r,s}` and phase

`e(a n \overline{r d}/(s c))`, under `(q r d, s c)=1` and fixed residue classes for `c,d mod q`.

In the Type-II proof, after Poisson and residue-class splitting, the nonzero-frequency phase at source line 707 is

`e(a1 h (n1-n2)/q0 * \overline{q1 a2 n0 n2 delta1}/(n1 delta2 q2))`,

apart from a second exponential that has become independent of the moving `q1,q2` after fixing their residue classes modulo `n0 a2`.

The intended theorem mapping is therefore

- `c = q2`,
- `d = q1`,
- `a = a1`,
- `n = h(n1-n2)/q0`,
- `r = a2 n0 n2 delta1`,
- `s = n1 delta2`,
- theorem congruence modulus `q = lcm(n0 a2,c_aux)`.

### Source typo found

ABL source line 714 (the active mapping line) writes `s = n0 delta2`, but this is internally inconsistent. Four independent neighboring checks force `s = n1 delta2`:

1. commented source line 713 explicitly has `s <- n1 delta2`;
2. source line 717 sets the geometric `S = N delta2/n0`, matching `n1 delta2` because `n1 ~ N/n0`;
3. source line 726, defining the coefficient, imposes `s = n1 delta2`;
4. source line 728 verifies `(q,cs)=1` using `(n0 a2, q2 n1 delta2)=1`, again matching `s=n1 delta2`.

Verdict: line 714 is a TeX/source typo, not a loophole in Route021. Route021 used the logically correct mapping.

## 3. Why a Möbius modulus weight is outside the stated ABL coefficient slot

With the correct mapping, `q1` and `q2` are exactly theorem variables `d` and `c`. The arbitrary theorem coefficient is `b_{n,r,s}` and is independent of `c,d`. An inserted factor `mu(q1)mu(q2)` is therefore an arithmetic coefficient on the two moving modulus variables themselves.

It cannot be put into `b_{n,r,s}` unless one first proves a relation making `q1,q2` functions of `(n,r,s)`; no such relation exists on the ABL support. The residue-class restrictions only constrain `q1,q2`, they do not determine them.

It also cannot be absorbed into the smooth `g`: the theorem requires derivative control in continuous `c,d`, while Möbius is an arithmetic, non-smooth sequence.

A fixed-conductor character weight is different: it is periodic and can be handled by finitely many residue classes/character decompositions. Möbius has no fixed period. Expanding a dyadic segment of Möbius into residue classes/characters of growing modulus is not an application of the published theorem and incurs a growing number of classes/characters.

This proves a theorem-interface mismatch, not an impossibility theorem for every conceivable reformulation.

## 4. Exact DFI rewrite and gcd audit

Fix `n1,n2,h` and all ABL small auxiliary variables. Set

`C = a2 n0 n2 delta1`, `B = n1 delta2`, `m' = C q1`, `n' = B q2`,

and

`A_eff = a1 h (n1-n2)/q0`.

Because `n1 == n2 (mod q0)`, `A_eff` is an integer. Because `h != 0` and ABL's off-diagonal support has `n1 != n2`, it is nonzero. If it is negative one conjugates the phase and uses `|A_eff|` in the DFI theorem.

The phase is exactly `e(A_eff * \overline{m'} / n')`, provided `(m',n')=1`. This gcd follows factor by factor from ABL support:

- `(delta1 q1, delta2 q2)=1`;
- `(n1,n2)=1`;
- `(n0 n1, q0 delta1 q1 a2)=1`;
- `(n0 n2, q0 delta2 q2 a2)=1`;
- `(delta1 delta2 q1 q2,a2)=1`;
- line 728 explicitly gives `(n0 a2, q2 n1 delta2)=1`.

Thus `a2 n0` is coprime to `B q2`; `n2` is coprime to `n1 delta2 q2`; and `delta1 q1` is coprime to `delta2 q2` and to `n1`. Hence `(Cq1,Bq2)=1`.

No extra condition `(A_eff,m'n')=1` is needed in DFI Theorems 1–2.

## 5. Exact auxiliary-scale bookkeeping

ABL has `q0,n0,delta1,delta2,|a2| <= x^{O(delta)}` after the large-auxiliary tails are removed. On the dyadic support,

`q1 ~ Q/(q0 delta1)`, `q2 ~ Q/(q0 delta2)`, `n1,n2 ~ N0/n0`.

Therefore

`m' ~ (a2 N0 Q)/q0`,

`n' ~ (N0 Q)/(n0 q0)`.

The `delta1,delta2` factors cancel from the geometric DFI lengths. They are balanced only up to `x^{O(delta)}` because of `a2,n0,q0`; Route021's `x^{o(1)}` notation is an idealized exponent model. In an exact ABL proof it should be read as `x^{O(delta)+epsilon}`. Since the failures at `nu=1/5` below have fixed positive gaps, sufficiently small `delta` does not change the conclusion.

The Poisson length satisfies, up to `x^{O(delta)+epsilon}`,

`H ~ Q^2/(q0 M0)`.

With `Q=x^{1/2}`, `N0=x^nu`, `M0=x/N0`, this is `H=x^{nu+O(delta)}`. Also `|n1-n2| <= x^{nu+O(delta)}`. Consequently

`|A_eff| <= x^{1+2nu+O(delta)}`,

while `M_DFI N_DFI = x^{1+2nu+O(delta)}`. Thus the reflected shift does not force `A_eff/(M_DFI N_DFI)` to carry a fixed positive power of `x`.

The sparse coefficient supports contain only about `Q/(q0 delta1)` and `Q/(q0 delta2)` nonzero entries. For unit-size Möbius/smooth weights,

`||alpha||_2 ||beta||_2 ~ Q/(q0 sqrt(delta1 delta2))`,

so the worst-cell exponent is `x^{1/2+O(delta)}`. This sparse norm saving is already fully inserted in the DFI audit.

## 6. DFI Theorems 1–2 — exact exponent audit

Primary source checked: Duke–Friedlander–Iwaniec, *Bilinear forms with Kloosterman fractions*, Invent. Math. 128 (1997), 23–43, DOI 10.1007/s002220050135. Their Theorem 1 and Theorem 2 apply to arbitrary complex coefficients on dyadic `m,n`, `(m,n)=1`, with fixed possibly large positive numerator `a`:

`B/(||alpha|| ||beta||) << ((M+N)^(1/2) + (1+a/(MN))^(1/2) min(M,N)) (MN)^epsilon`,

and

`B << ||alpha|| ||beta|| (a+MN)^(3/8) (M+N)^(11/48+epsilon)`.

The theorem does not require `(a,mn)=1`.

In the worst auxiliary cell, the sparse norms have exponent `1/2`, the geometric DFI lengths each have exponent `1/2+nu`, and `a+MN` has exponent `1+2nu`. Hence Theorem 2 gives exponent

`1/2 + (3/8)(1+2nu) + (11/48)(1/2+nu)`

`= 95/96 + (47/48)nu`.

Compared with the direct `q1 q2` count `x^1`, this saves a power iff

`-1/96 + (47/48)nu < 0`, i.e.

`nu < 1/94`.

At `nu=1/5`, the exponent is `569/480`, exceeding `1` by exactly `89/480`.

DFI Theorem 1 does not rescue the range. Its second term contributes exponent

`1/2 + (1/2+nu) = 1+nu`,

so it loses `x^nu` relative to direct `q1q2` counting. The first term alone is smaller, but both terms occur in the upper bound and the second cannot be discarded.

These rational computations are reproduced by `outputs/G51/exponent_audit.py`.

## 7. Bettin–Chandee — exact exponent audit with `h` retained

Primary source checked: Sandro Bettin and Vorrapan Chandee, *Trilinear forms with Kloosterman fractions*, Adv. Math. 328 (2018), 1234–1262, DOI 10.1016/j.aim.2018.01.026; arXiv:1502.00769. Theorem 1 bounds

`sum_{a,m,n} alpha_m beta_n nu_a e(theta a \bar m/n)`

with arbitrary coefficients by

`||alpha||||beta||||nu|| (1+|theta|A/(MN))^(1/2)` times

`(AMN)^(7/20+eps)(M+N)^(1/4) + (AMN)^(3/8+eps)(AN+AM)^(1/8)`.

For G51, keep `h` as the BC `a` variable. In the ideal exponent model

- BC `M=N=x^(1/2+nu)` (the inflated geometric locations),
- `A=H=x^nu`,
- coefficient-norm product is `x^(1/2+nu/2)`,
- `theta = a1(n1-n2)/q0` has exponent `1+nu`,
- so `|theta|A/(MN)=x^{O(delta)}` and there is no fixed-power large-shift penalty.

The two BC terms have total exponents

`39/40 + (9/5)nu`,

`15/16 + (15/8)nu`.

The direct `q1 q2 h` count has exponent `1+nu`. Therefore the gaps are

`-1/40 + (4/5)nu`,

`-1/16 + (7/8)nu`.

Power saving requires respectively

`nu < 1/32`, `nu < 1/14`.

At `nu=1/5` the excesses are exactly `27/200` and `9/80`.

Thus retaining the Poisson frequency average in the published BC theorem still fails decisively at the target `nu=1/5`.

## 8. Hostile sparsity check

A superficial objection to Route021 is that the DFI/BC geometric variables occupy intervals of length about `QN0`, but only `Q` points are nonzero because they are multiples of the fixed factors `C` or `B`. This objection is already accounted for in the classical calculations: the `L^2` norms use only the actual `Q` nonzero coefficients, not the full `QN0` geometric interval. The losses arise because DFI/BC still contain the *geometric support parameters* `M,N` in addition to the coefficient norms.

Therefore one cannot replace `M_DFI ~ C Q` by `Q` merely because the sequence is sparse. Doing so violates the theorem's support hypothesis: `M` denotes where the nonzero indices live, not their cardinality.

This does not prove that sparsity can never be exploited by a stronger theorem. It only shows that the claimed sparse-norm correction has already been taken and classical DFI/BC have no additional sparsity parameter.

## 9. Current preprint loophole: Wright's partially fixed denominator theorem

A directly relevant new preprint was found during the 2026-08-29 search:

Thomas Wright, *Trilinear Kloosterman fractions I: partially fixed moduli and unbalanced convolutions*, arXiv:2604.25177v2 (revised 2026-08-07).

Its Theorem 2.1 treats

`B(M,N,A;R) = sum alpha_m beta_n nu_a e(theta a \bar m/(nR))`

with `(m,nR)=1`, `M << N^2`, and `R << M^A`, and gives

`M^eps ||alpha||||beta||||nu|| (AMN)^(1/2) R^(1/4)`

`* (1+|theta|A/(MN))^(1/4)`

multiplying the parenthesis

`N^(-1/8)`

`+ R^(1/8) N^(1/8) M^(-1/4)`

`+ M^(1/10) R^(-3/20) A^(-1/20) N^(-3/20)`

`+ N^(3/20) A^(-3/20) M^(-1/5)`

`+ N^(3/8) M^(-1/2)`.

This is exactly designed to avoid paying the full geometric cost of a fixed denominator factor, so it is a serious G51 loophole candidate rather than a cosmetic comparison.

### Mapping to the G51 phase

Fix `n1,n2` but retain `h`:

- Wright `a = h`, so `A=x^nu`;
- `m = C q1`, so `M=x^(1/2+nu)`;
- `n = q2`, so `N=x^(1/2)`;
- fixed denominator factor `R = B = n1 delta2`, so `R=x^nu`;
- `theta = a1(n1-n2)/q0`, so `|theta|=x^(1+nu)`;
- coefficient norms contribute `x^(1/2+nu/2)`.

The theorem hypotheses hold for `nu<1/2`: `M << N^2` and `R << M^A` for a fixed sufficiently large theorem constant `A`.

The common prefactor has exponent `1+2nu`. Comparing each parenthesis term with the direct `q1q2h` exponent `1+nu` gives gaps

1. `-1/16 + nu`, threshold `nu<1/16`;
2. `-1/16 + 7nu/8`, threshold `nu<1/14`;
3. `-1/40 + 9nu/10`, threshold `nu<1/36`;
4. `-1/40 + 13nu/20`, threshold `nu<1/26`;
5. `-1/16 + nu/2`, threshold `nu<1/8`.

All five terms are present, so a power saving requires the minimum threshold, `nu<1/36`. At `nu=1/5` the five excesses are respectively

`11/80, 9/80, 31/200, 21/200, 3/80`,

all positive.

Thus this very recent fixed-factor improvement does **not** repair the target `nu=1/5`; under this natural mapping it is actually restricted by `1/36`, slightly below the classical BC first-term `1/32` barrier.

This paper is a current preprint, not a published theorem, so it is used only as a loophole/technique check.

### Can reciprocity remove the other fixed factor too?

Wright removes a fixed factor in the denominator. In the G51 phase there is also the fixed factor `C` multiplying `q1`. Reciprocity can exchange the numerator-side and denominator-side roles, but it does not simultaneously erase both. If one tries to divide `C` out of `m`, then

`\overline{C q1} (mod B q2) = \overline C (mod Bq2) * \overline{q1} (mod Bq2)`,

and `\overline C (mod Bq2)` depends on the moving `q2`; it is not a fixed numerator coefficient and cannot be absorbed into a one-variable coefficient without changing the phase. A CRT rewrite can move fixed factors around, but one resulting Kloosterman-fraction variable acquires the product `BC`, worsening rather than improving the DFI geometric length. No direct double-fixed-factor theorem was located.

## 10. Other attempted loopholes

### 10.1 Periodic/character extension

ABL later manipulates fixed-conductor Dirichlet characters by residue-class splitting. This does not imply an arbitrary Möbius weight on `q1,q2`: a fixed conductor produces finitely many classes, whereas Möbius has no fixed period. A growing-conductor character expansion is a new estimate, not a corollary of `thm-dr`.

### 10.2 Ramanujan-sum identity

`mu(q)=c_q(1)=S(1,0;q)` for squarefree/general `q` in the standard Ramanujan-sum normalization. Replacing each Möbius weight by a degenerate Kloosterman sum converts the problem into a product of additional Kloosterman/Ramanujan factors with *moving* moduli `q1,q2`. ABL `thm-dr` and the fixed-modulus bilinear Kloosterman-sum improvements found below do not state such a product theorem.

### 10.3 Sum over `h` first

The `h`-phase is linear, but the ABL argument has a supremum/integration parameter `xi` and arithmetic reciprocal phases. There is no uniform pointwise lower bound for the distance of the total frequency from an integer that would force a geometric-series saving. Bettin–Chandee already exploits `h` as an averaged variable; a stronger `h`-first argument would need new simultaneous Diophantine information rather than a formal summation.

### 10.4 Different order in `n1,n2`

Keeping `n1,n2` rather than freezing them is exactly what gives ABL its strong quintilinear averaging. But then `n1,n2` occur simultaneously in the effective numerator and in the fixed factors `B,C` of the reciprocal modulus. Classical DFI/BC do not have arbitrary coefficients on this full five-variable geometry. No reorder alone turns the Möbius modulus weights into the existing `b_{n,r,s}` slot.

### 10.5 Factorizing the Möbius weight

A Vaughan/Heath-Brown-type combinatorial decomposition of `mu(qj)` is a legitimate possible *new route*. It is not ruled out by this audit. But simply factorizing `qj=uv` does not invoke ABL `thm-dr`: its moving theorem variable remains the product `c` or `d`, while the arbitrary coefficient slot still excludes those modulus variables. Fixing a small factor leaves a Möbius/arithmetic weight on the remaining moving factor; balanced-factor pieces lead to an even more multilinear modulus problem. No published theorem located here closes that new problem.

This is an important scope restriction: G51 certifies a mismatch with the cited theorems, not an impossibility of all Möbius decompositions.

## 11. Current literature search through 2026-08-29

The search targeted the missing feature: arithmetic coefficients on moving Kloosterman-modulus variables, large effective numerator/shift, and enough simultaneous averaging.

### Published/currently peer-reviewed result located

- Alexandru Pascadi, *Non-Abelian Amplification and Bilinear Forms with Kloosterman Sums*, Geom. Funct. Anal., published 2026-08-21, DOI 10.1007/s00039-026-00746-0. It gives strong Type-II bilinear estimates for Kloosterman **sums** with a composite modulus `c`. Here `c` is the external/fixed modulus parameter of the complete Kloosterman sums, not two independently moving Kloosterman-fraction modulus variables carrying Möbius weights. No direct G51 mapping was found.

### Very recent preprints checked

- Djordje Milićević, Xinhua Qin, Xiaosheng Wu, *Bilinear forms with Kloosterman sums and moments of twisted L-functions*, arXiv:2511.07550. General bilinear forms with complete Kloosterman sums modulo an arbitrary external modulus `q`; not the moving-modulus fraction interface needed here.
- Valentin Blomer, Alexandru Pascadi, *Bilinear forms with Kloosterman sums via quadratic characters*, arXiv:2607.24311. New fixed-modulus complete-Kloosterman-sum bilinear bounds; again not a theorem with arithmetic weights on two moving fraction moduli.
- Thomas Wright, arXiv:2604.25177v2, tested quantitatively above; it directly addresses one fixed denominator factor but fails at `nu=1/5` and is not yet a published result.

### Möbius/trace-function literature

Published work such as Korolev–Shparlinski, *Sums of algebraic trace functions twisted by arithmetic functions*, Pacific J. Math. 304 (2020), treats Möbius twists of bounded-conductor trace functions modulo a fixed prime and obtains nontrivial short-interval ranges. This is evidence that the Möbius structure can sometimes be used, but it does not supply the two-moving-modulus, large-shift quintilinear estimate required by G51.

### Withdrawn DRZ claim — explicitly excluded

Anji Dong, Nicolas Robles, Dirk Zeindler, arXiv:2601.00292, *Bilinear forms with Kloosterman fractions and applications*, contains an arXiv/ADS withdrawal/correction note: a missing factor `L^2` in equation (2.53) changes `L^5` to `L^7`; the remaining argument does not yield the claimed improved bound. It is **not used as a theorem anywhere in G51**. It is recorded only as a failed technique/data point, exactly as required by the task packet.

### Search verdict

No published theorem was located, as of 2026-08-29, that simultaneously allows arbitrary/Möbius coefficients on both moving Kloosterman-fraction modulus variables in the ABL Section 4 geometry, retains the `n1,n2,h` averaging, tolerates the large reflected numerator, and gives a power saving at `nu=1/5`.

This is a literature-search result, not a mathematical nonexistence proof.

## 12. Additional source typo

ABL source line 706 writes the first smooth factor as `gamma(q0 delta1 q2)` where the surrounding derivation (notably line 690) has `gamma(q0 delta1 q1)`. This appears to be another local TeX typo. It is immaterial to the Kloosterman phase, coefficient-slot mismatch, and exponent audit, but is recorded here because G51 was instructed to audit mappings hostilely.


## 13. Finalization

`RESULT.md` SHA-256:

`8b5ebb79314b6a047e233bb9662701315314907f6c94afba49a608049473ba5c`

Digest persisted in `outputs/G51/RESULT.sha256`.

LWS `child-complete` returned durable status `completed` for `goldbach-g51-260829` with completion reference:

`outputs/G51/RESULT.md#sha256=8b5ebb79314b6a047e233bb9662701315314907f6c94afba49a608049473ba5c`
