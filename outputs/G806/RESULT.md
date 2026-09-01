# G806 RESULT — hostile primary-source audit of Runbo Li's published 1.9728 Chen lower bound

## Executive disposition

**Audit status:** `literature` baseline accepted at the structural/source-chain level, with a **numerical-certification caveat** that prevents this child from upgrading the decimal constant `1.9728` to an independently proved lemma.

The formally published result is Runbo Li, *On Chen's theorem, Goldbach's conjecture and almost prime twins II*, **Mathematical Reports 28(78) (2026), nos. 1–2, 39–61**, DOI `10.59277/mrar.2026.28.78.1.2.39`. The paper states, for every sufficiently large even integer `N`,

\[
D_{1,2}(N)\ge 1.9728\,\frac{C(N)N}{(\log N)^2},
\]

where `D_{1,2}(N)` counts primes `p <= N` for which `N-p` has **at most two prime factors counted with multiplicity**.

I found **no fixed-target averaging substitution, no normalization/factor-of-two error, no weighted-sieve sign reversal, no failed Wu-parameter hypothesis, and no contradiction in the imported fixed-residue distribution theorem**. In particular, the crucial Lichtman input is genuinely uniform for residues as large as `|a| < x^(1+eps)`, so specializing `x=N, a=N` is valid for an adversarial fixed even `N`; it is not an average-over-`N` statement.

The author's supplied Mathematica notebook reproduces a raw final coefficient

\[
1.9728182870748967,
\]

and the decimals printed in the paper are rounded in the conservative direction term-by-term. However, the final slack above `1.9728` is only about `1.83e-5`; some high-dimensional numerical integrals are evaluated with ordinary `NIntegrate`, including `WorkingPrecision -> 8` for `S14,S15`, with no interval enclosure or explicit rigorous quadrature certificate. Thus this audit does **not** independently certify the last four decimal places as a theorem from first principles. It certifies that the **published literature claim is internally coherent and structurally compatible with fixed-N Chen theory**, subject to the usual acceptance of the paper's numerical integration.

For the project's Bado axis, the safe baseline is therefore:

> **Use Li's published `1.9728` theorem as a literature input, with exact normalization and fixed-N quantifier recorded, but do not relabel the decimal constant as an internally proved lemma unless the ancillary numerical inequalities are re-run with rigorous interval/error bounds.**

Goldbach itself remains OPEN.

---

## 1. Source identity, publication status, and frozen material

### 1.1 Formal publication

Primary published PDF cached as:

- `outputs/G806/sources/li_2026_published.pdf`
- SHA-256: `BB1ACC7E2720360337FFD3E93C56AA4C76289DBE542CC29F72EC8EB6845E8A0E`
- Publisher: Romanian Academy, Mathematical Reports, vol. 28(78), nos. 1–2 (2026), pp. 39–61.
- DOI: `10.59277/mrar.2026.28.78.1.2.39`.

The journal issue page, DOI metadata, EBSCO record, and author's publication page all identify the same article. Targeted searches for `corrigendum`, `erratum`, `correction`, `retraction`, and `withdrawn` attached to the title/DOI/arXiv identifier found no correction or withdrawal as of 2026-09-01. This is a negative search result, not a mathematical guarantee that no private correction exists.

### 1.2 arXiv source and preserved precursor

The matching arXiv record is **arXiv:2405.05727**, not the unrelated later paper arXiv:2602.20917.

Cached:

- v4 source tar: SHA-256 `F8D4F90B876FC1691B20BC213DCD1EB86733768FA8A7ED0BAFA1408FDFF88976`
- v3 source tar: SHA-256 `27DBC13BE6343C9CA7DBBD8937648EEDCB97E267307E808719BCA4E6F64834DF`

The arXiv chronology is v1 2024-05-09, v2 2024-05-13, v3 2024-05-22, v4 2025-05-31. The v4 comments explicitly say that **Version 3 is “I” in this series**. This matters because the v4 bibliography deliberately cites `arXiv:2405.05727v3` under the key `LRB1733`; the preserved v3 source contains the earlier `1.733` proof and details reused in v4. So there is no unresolved self-citation ambiguity: the bibliography actually pins the reused source to v3.

### 1.3 Other positive primary inputs checked

1. **J. D. Lichtman**, *Primes in arithmetic progressions to large moduli, and Goldbach beyond the square-root barrier*, arXiv:2309.08522v1. Cached source tar SHA-256:
   `A9DDB5EB9B402AA9B934DFDF5CF8F347BEA64DBD2C82B6DD58299AC144A8425F`.

2. **J. Wu**, *Chen's double sieve, Goldbach's conjecture and the twin prime problem. II*, Acta Arith. 131 (2008), 367–387, DOI `10.4064/aa131-4-5`. Cached arXiv source SHA-256:
   `35930E0EC098EE2E0EB91321038A1921ED3E0D28C73F5781C74070DC35A7DBF0`.

3. **Kim–Sarnak `theta <= 7/32`** is cited in Li and Lichtman in the standard normalization Lichtman uses. I checked the normalization warning in Lichtman's source: his `theta` is twice the `|Re mu|` convention in some sources, and `7/32` is the intended value in his formulas.

Pascadi is used for the twin/almost-twin theorem in Li's paper, but **not needed positively for Theorem 1.1**, the Goldbach/Chen `D_{1,2}` lower bound audited here.

---

## 2. Exact theorem semantics: fixed N, P2 convention, and counting convention

### 2.1 Quantifier

Li's introduction starts with `N` a sufficiently large **even integer** and Theorem 1.1 states the lower bound for that `N`. There is no density-one or averaged-over-target qualifier.

The proof consistently forms

\[
\mathcal A=\{N-p:p\le N,\ p\text{ prime}\}
\]

and then sifts this set. Thus `N` is the fixed target throughout.

**Verdict:** PASS.

### 2.2 Meaning of `P_2`

Li explicitly defines `P_r` as an integer having at most `r` prime factors **counted with multiplicity**. Therefore:

- a prime is `P_2`;
- a product of two primes is `P_2`;
- a prime square is `P_2` because multiplicity counts;
- `1` is immaterial to the asymptotic theorem and endpoint artifacts contribute at most `O(1)`.

Then

\[
D_{1,2}(N)=\#\{p\le N:p\text{ prime},\ N-p=P_2\}.
\]

This agrees with Wu's 2008 normalization, where `Omega(n)` counts prime factors with multiplicity and `D_{1,2}(N)=|{p<=N:Omega(N-p)<=2}|`.

**Verdict:** PASS.

### 2.3 Ordered/unordered issue

`D_{1,2}` counts the distinguished prime summand `p` once. It is not an unordered two-prime representation count requiring a division by 2. When `N-p` itself is prime, both orientations can arise as separate choices of the distinguished prime, exactly as in the standard Hardy–Littlewood normalization used by the paper.

**Verdict:** PASS; no hidden factor 2.

---

## 3. Singular-series normalization

Li defines

\[
C(N)=
\prod_{\substack{p\mid N\\p>2}}\frac{p-1}{p-2}
\prod_{p>2}\left(1-\frac1{(p-1)^2}\right).
\]

The second product is the usual twin-prime constant `C_2`; the first product inserts the standard Goldbach local factors for odd primes dividing `N`. Hence the Hardy–Littlewood main scale for the distinguished-prime representation count is

\[
2C(N)\frac{N}{(\log N)^2}.
\]

This explains Li's statement that `1.9728` is close to the conjectural constant `2`. It also matches Wu's notation `Theta(N)=C_N N/(log N)^2` and his historical Chen constants on the same normalization.

For every even `N`, the local factors in `C(N)` are positive; there is no singular-series zero that would invalidate division or comparison. The prime `2` is handled separately by the standard odd-prime sieve set.

**Verdict:** PASS.

---

## 4. Weighted-sieve inequality and physical signs

### 4.1 Li's exact sign ledger

In v4 `main.tex`, Lemma 3.1 gives

\[
\begin{aligned}
4D_{1,2}(N)\ge{}&3S_1+S_2-2S_3-S_4-S_5-S_6-S_7\\
&+S_8+S_9+S_{10}-2S_{11}-S_{12}-S_{13}-S_{14}-S_{15}\\
&+O(N^{10.49/11.49}).
\end{aligned}
\]

The theorem proof later uses exactly this same physical sign pattern. The positive terms are lower-bounded and the negative terms are upper-bounded. No term crosses a positivity deletion and later reuses the erased sign.

### 4.2 Check against Wu 2008, Lemma 2.2

Wu's primary source states, under

\[
\kappa_2>\kappa_1\ge 1/18,\qquad
3\kappa_1+\kappa_2<1/2,\qquad
3\kappa_1-\kappa_2<1/6,
\]

that

\[
4D_{1,2}(N)\ge
3\Upsilon_1+\Upsilon_2-\Upsilon_3-\Upsilon_4+
\Upsilon_5+\Upsilon_6-2\Upsilon_7-\Upsilon_8-\Upsilon_9-\Upsilon_{10}-\Upsilon_{11}
+O(N^{1-\kappa_1}).
\]

Li takes

\[
\kappa_1=1/11.49=0.0870322019\ldots,\qquad
\kappa_2=1/6.18=0.1618122977\ldots.
\]

Independent arithmetic gives

- `kappa1 > 1/18`;
- `kappa2 > kappa1`;
- `3*kappa1+kappa2 = 0.4229089035... < 1/2`;
- `3*kappa1-kappa2 = 0.0992843080... < 1/6`.

The hypotheses therefore hold with substantial room. Li's extra subdivision of Wu's `Upsilon_3,Upsilon_4,Upsilon_5,Upsilon_6,...` into `S3,...,S15` preserves the signs shown above.

**Verdict:** PASS.

### 4.3 Power error

Wu/Li's residual power term is

\[
O(N^{10.49/11.49}),
\]

with exponent `10.49/11.49 < 1`. Dividing by the main scale `N/(log N)^2` gives

\[
O(N^{-1/11.49}(\log N)^2)=o(1).
\]

Thus the power error is harmless for “sufficiently large” `N` once a fixed positive numerical margin has been established.

**Verdict:** PASS.

---

## 5. The crucial distribution input really is fixed-N

This was the highest-priority adversarial check because many large-modulus distribution theorems are only useful at a fixed small residue and would not justify the moving Goldbach residue `a=N`.

### 5.1 Lichtman's uniform-residue theorem

Lichtman's main primary-source theorem states a triply well-factorable prime-AP estimate. In the large-residue form it has

\[
\sup_{0<|a|<x^{1+\varepsilon}}
\sum_{q\le x^{\vartheta_1}}\lambda_q
\left(\pi(x;q,a)-\frac{\pi(x)}{\phi(q)}\right)
\ll_{A,\varepsilon}\frac{x}{(\log x)^A},
\]

where

\[
\vartheta_1=(5-\theta)/8-\varepsilon.
\]

With `theta=7/32`, the endpoint is

\[
\frac{5-7/32}{8}=\frac{153}{256}=0.59765625.
\]

Lichtman's paper explicitly remarks that this large-residue uniformity is what permits the Goldbach specialization `x=a`; his own Goldbach section literally sets `x=a` and obtains a fixed-even-`a` upper bound. The Kloosterman estimate feeding the theorem also records the explicit residue dependence that makes this uniformity possible.

Therefore, taking `x=N` and residue `a=N` is allowed. The proof does **not** average over the target `N`.

**Verdict:** PASS, important positive result.

### 5.2 Li's `19101/32000` level

Li's r=0, `u=1/500` clauses use

\[
\frac{19101}{32000}=0.59690625.
\]

This is below Lichtman's large-residue endpoint by exactly

\[
\frac{153}{256}-\frac{19101}{32000}=0.00075.
\]

So the stated maximum used by Li lies strictly inside the admissible uniform-residue range, not at or beyond the endpoint.

**Verdict:** PASS at the global level.

### 5.3 Anatomy-dependent modified linear-sieve weights

Lichtman's later proposition supplies the improved levels for the **modified Iwaniec linear sieve weights** after their factorization anatomy is exposed. Li's Lemma 2.1 is an adaptation of this with outer prime blocks `b=p1...pr` and the remaining rough factor `c`.

One presentation mismatch is worth recording: Lichtman's formal definition of his discrete set of well-factorable vectors includes an epsilon-lattice/discretization condition on each `D_i`, whereas Li writes the algebraic inequalities defining the anatomy without reproducing that lattice clause. Li then uses multiplicative blocks `D_i<p_i<=D_i^(1+eps^9)`. This is naturally repaired by the standard finite multiplicative partition into the permitted lattice blocks, and it does not alter the level or sign, but the v4 statement is slightly broader on its face than the exact definition in the cited source.

**Classification:** minor exposition/source-transfer caveat, not a found counterexample.

---

## 6. Switched product-of-primes distribution (Li Lemma 2.2)

Li's switched terms require more than the literal prime-AP formula: after Chen switching the arithmetic-progression sequence is a product

\[
p_1\cdots p_k\equiv N\pmod q
\]

with each prime restricted to a short multiplicative interval and the exponents summing to 1. Li states this as Lemma 2.2 and attributes it to Lichtman.

A literal string-level search of Lichtman's paper does **not** find Li's exact `p_1...p_k` lemma as a separately numbered theorem. That initially looks dangerous. Reading the underlying primary propositions resolves most of the issue:

1. Lichtman's **Well-factorable Type II estimate** (his Proposition `proposition:WellFactorable`) is sequence-general. It allows divisor-bounded `alpha_n,beta_m`, requires one factor `N` in `[x^eps,x^(1/3+eps)]`, requires `alpha_n` to satisfy Siegel–Walfisz, and is uniform in `0<|a|<x^alpha`.
2. He explicitly notes that the prime indicator satisfies his Siegel–Walfisz condition.
3. If one prime factor in Li's product lies in the Type-II range, group the remaining prime factors into the complementary `beta_m`. The number of representations is divisor-bounded because `k` is fixed for the Buchstab cell.
4. If no factor lies in that range, at most two factors can be `>x^(1/3+eps)` because the product is of size `x`; the two-large-factor case is precisely the shape handled by Lichtman's **Divisor function in progressions** proposition, uniform in the residue. The one-large-factor case is treated by the fundamental lemma exactly as in Lichtman's proof of his prime theorem.
5. Restricting a prime to a short multiplicative interval is compatible with the Siegel–Walfisz input by the standard interval form/difference of cutoff sums.

Thus the product-of-primes discrepancy is not an unsupported new deep theorem; it follows by the same grouping argument Lichtman uses after Heath–Brown decomposition, with simpler positive prime-indicator coefficients.

What remains slightly compressed in Li is the transfer from Lichtman's factorization of the modified linear-sieve weights to this product sequence: Li does not spell out the repeated proposition with the new inner coefficients. The primary Type-II theorem is sufficiently general that no new analytic estimate appears necessary.

**Verdict:** PASS as a source-derived consequence, with a documentation caveat. I do not see a fixed-N or residue-uniformity obstruction here.

---

## 7. Chen double-sieve correction data

Li's estimates for terms such as `S3` use the lower-bound saving functions `H` and `h` from Wu's double sieve.

The supplied `_Goldbach_II.nb` hard-codes the Wu lower-bound table values. Spot checks against Wu's primary TeX match exactly, including

- `H(2.2) >= 0.0223939`,
- `H(2.3) >= 0.0217196`,
- `H(2.4) >= 0.0202876`,
- ...,
- `H(3.0) >= 0.0072943`,
- and the corresponding `h` values such as `0.0232385`, `0.0211041`, `0.0191556`, etc.

Wu proves `H(s)` decreases on `[1,10]` and `h(s)` decreases on `[2,10]`. Li's notebook uses the **right-endpoint** lower value on each interval, e.g. the `H(2.2)` lower bound throughout `2.0<t<=2.2`. That direction is safe for a lower saving.

**Verdict:** PASS on values and inequality direction.

---

## 8. Numerical constants and independent sign-aware recombination

### 8.1 Printed one-term bounds

The Goldbach theorem proof uses the following printed coefficients, all multiplying `C(N)N/(log N)^2`:

Positive-sign terms (therefore lower bounds):

- `S1 >= 12.902021`
- `S2 >= 6.533916`
- `S8 >= 2.421452`
- `S9 >= 1.382532`
- `S10 >= 0.960457`

Negative-sign terms (therefore upper bounds):

- `S3 <= 10.436523`
- `S4 <= 3.311305`
- `S5 <= 0.272301`
- `S6 <= 5.259433`
- `S7 <= 2.659313`
- `S11 <= 1.306560`
- `S12 <= 3.912436`
- `S13 <= 2.835087`
- `S14 <= 0.193502`
- `S15 <= 0.183611`

### 8.2 Recombination from printed decimals

Independent arithmetic gives

\[
\begin{aligned}
&3(12.902021)+6.533916-2(10.436523)-3.311305-0.272301\\
&\quad-5.259433-2.659313+2.421452+1.382532+0.960457\\
&\quad-2(1.306560)-3.912436-2.835087-0.193502-0.183611\\
&=7.891266.
\end{aligned}
\]

Hence the **printed conservative ledger alone** yields

\[
D_{1,2}(N)\ge (1.9728165+o(1))\frac{C(N)N}{(\log N)^2},
\]

leaving a margin

\[
1.9728165-1.9728=1.65\times10^{-5}.
\]

So the paper's final displayed `7.8912` is arithmetically consistent; it is not obtained by accidental optimistic rounding.

### 8.3 Raw values in the author notebook

The cached v4 ancillary notebook contains:

| term | raw notebook output |
|---|---:|
| S1 | 12.902021198305567 |
| S2 | 6.533916074413712 |
| S3 | 10.43652258102573 |
| S4 | 3.3113047428125117 |
| S5 | 0.27230091024872316 |
| S6 | 5.25943291095352 |
| S7 | 2.6593129122924477 |
| S8 | 2.4214527588254584 |
| S9 | 1.382532357898414 |
| S10 | 0.9604572683326614 |
| S11 | 1.3065591849421172 |
| S12 | 3.9124355230893557 |
| S13 | 2.8350861016936713 |
| S14 | 0.1935019824660735769 |
| S15 | 0.1836102905953584272 |

Applying the physical sign ledger to these values gives

\[
1.9728182870748967,
\]

exactly matching the final notebook output.

### 8.4 Rounding direction audit

Every displayed decimal used in the theorem is rounded the safe way relative to the notebook value:

- positive/lower-bound `S1,S2,S8,S9,S10`: rounded **down**;
- negative/upper-bound `S3,S4,S5,S6,S7,S11,S12,S13,S14,S15`: rounded **up**.

This is a strong positive check. The paper did not lose the inequality through decimal formatting.

**Verdict:** arithmetic/sign/rounding PASS.

---

## 9. The remaining numerical-certification issue

This is the main reason G806 does not mark the exact decimal theorem as `proved_lemma`.

The ancillary Mathematica notebook uses ordinary `NIntegrate`. Many integrals specify `WorkingPrecision -> 15`; the four-dimensional integrals for `S14` and `S15` explicitly use `WorkingPrecision -> 8` with `GlobalAdaptive`/`GaussKronrodRule`. The notebook suppresses at least some `NIntegrate` warnings (`inumr`, `eincr`). I found no interval-arithmetic wrapper, rational enclosure, directed quadrature, or explicit certified error budget.

This matters because the final raw margin is only

\[
1.9728182870748967-1.9728\approx1.8287\times10^{-5}.
\]

The paper's conservative decimal rounding leaves `1.65e-5`. Some individual last-digit cushions are much thinner; for example the paper uses `S14 <= 0.193502` against the raw output `0.193501982466...`, a local decimal cushion of only about `1.75e-8`.

I found **no evidence that the numerical values are wrong**. The repeated stored evaluations in the notebook are stable, and many integrals have substantially more internal precision than the final theorem needs. But ordinary Mathematica precision metadata is not, by itself, a proof that each integral lies on the required side of the printed decimal.

Therefore:

- as a **published literature theorem**, `1.9728` is usable with citation;
- as an **internally audited exact numerical inequality**, the last decimal remains `literature`/not independently certified;
- a rigorous upgrade would require interval quadrature or analytic error bounds establishing each term on its claimed side, preferably with a visibly larger total reserve.

This is a certification caveat, not a discovered mathematical counterexample.

---

## 10. Treatment of `o(1)` and asymptotic errors

Once one accepts the finite numerical inequalities, the asymptotic bookkeeping is not problematic.

The conservative printed ledger gives a strict coefficient `1.9728165`, not merely `1.9728+o(1)`. Thus all terms denoted `o(1)` can be made smaller than the `1.65e-5` coefficient reserve for sufficiently large `N`. The power-saving remainder `O(N^(10.49/11.49))` is also `o(N/log^2 N)`.

No effective threshold `N_0` is supplied, so this is an asymptotic theorem, exactly as stated. There is no claim that every finite even `N` is covered by this argument alone.

**Verdict:** PASS asymptotically; non-effective threshold is normal and does not imply Goldbach.

---

## 11. Hostile checklist

| item | result | notes |
|---|---|---|
| formal 2026 publication exists | PASS | Mathematical Reports 28(78), 39–61, DOI checked |
| current/corrected/withdrawn status | PASS with negative-search caveat | no corrigendum/erratum/retraction located as of 2026-09-01 |
| theorem is for each sufficiently large even fixed `N` | PASS | no target-average substitution |
| `P2` convention | PASS | at most two prime factors counted with multiplicity |
| count normalization | PASS | distinguished prime `p`; no missing factor 2 |
| singular series `C(N)` | PASS | standard Goldbach local factor convention |
| Wu weighted-sieve parameter hypotheses | PASS | all three inequalities checked numerically |
| physical sign ledger | PASS | source to final line preserved |
| `O(N^(10.49/11.49))` negligible | PASS | `o(N/log^2 N)` |
| Lichtman large-residue theorem supports `a=N` | PASS | uniform `|a|<x^(1+eps)`; own source sets `x=a` for Goldbach |
| Li level `19101/32000` under endpoint | PASS | gap `0.00075` below `153/256` |
| switched product-of-primes distribution | PASS as derived source consequence | exact lemma not stated verbatim by Lichtman; derivable from his sequence-general Type II + double-divisor structure |
| modified-weight anatomy transfer | PASS with presentation caveat | Li omits Lichtman's discrete-grid clause; standard partition repairs it |
| Wu `H,h` table values and direction | PASS | values match; right-endpoint lower bounds respect monotonicity |
| printed decimal arithmetic | PASS | gives `1.9728165` before asymptotic loss |
| printed rounding direction | PASS | every theorem-critical rounding is conservative |
| independent rigorous numerical enclosure | **NOT CERTIFIED** | `NIntegrate`, thin margin, no interval/error certificate found |
| implication “Goldbach proven” | **NO** | theorem only prime + `P2`; strong Goldbach remains OPEN |

---

## 12. Classification for downstream use

### Safe statements

1. **Literature fact:** Li 2026 publishes
   \[
   D_{1,2}(N)\ge1.9728\,C(N)N/(\log N)^2
   \]
   for every sufficiently large even `N`.

2. **Fixed-N compatibility:** the essential beyond-square-root distribution input from Lichtman is uniform in the moving residue and therefore valid at `a=N` for adversarial fixed `N`.

3. **Normalization:** Li's `C(N)` and `D_{1,2}` convention are the standard Chen/Wu convention, with Hardy–Littlewood comparison constant `2`.

4. **Sieve chronology:** the final `S_i` signs and Wu weighting are internally consistent.

5. **Numerical coherence:** the ancillary notebook's raw aggregate is `1.9728182870748967`, and paper rounding is conservative.

### Statements not promoted by G806

1. “The exact decimal `1.9728` has been independently computer-assisted proved here.” — **No**; rigorous numerical enclosure was not supplied/reproduced.
2. “Lichtman's theorem averages over Goldbach targets.” — **False**; it is uniform enough to take `a=N`.
3. “Li proves binary Goldbach.” — **False**; `P2` is not required to be prime.
4. “The project may replace `P2` by prime at negligible cost.” — **Not established**; that is exactly the parity barrier territory.

### Recommended Bado-axis label

`LI_2026_CHEN_1P9728_FIXED_N = literature_verified_structure / numeric_decimal_not_independently_certified`

This is strong enough to serve as the positive published baseline, provided later synthesis keeps the status label attached.

---

## 13. Reproducibility notes

Primary cached files are under `outputs/G806/sources/`. The following exact checks were performed directly from source:

- Li v4 `main.tex`: theorem/definitions; Lemmas 2.1–2.2; Lemma 3.1; complete Theorem 1.1 proof and final `S_i` ledger.
- Li v3 `main.tex`: earlier `1.733` theorem and the preserved source explicitly cited by v4.
- Li ancillary `_Goldbach_II.nb` and `SieveFunctions.m`: raw numerical constants, precision settings, Wu table implementation, final aggregate.
- Lichtman `primesAPGold2.tex`: uniform-residue theorem, `theta` convention, sequence-general Type II proposition, double-divisor proposition, modified-linear-sieve-weight anatomy, own fixed-target Goldbach specialization.
- Wu 2008 `ChenSieve2Paper.tex`: exact `D_{1,2}` normalization, Lemma 2.2 signs/hypotheses, `H,h` monotonicity and numerical lower-bound tables.
- Official published Li PDF: theorem, definitions, level, constants, and final ledger cross-checked against arXiv v4 source.

No sibling `RESULT.md` or `TRACE.md` was used as positive evidence.

---

## Bottom line

**No structural flaw was found in the published fixed-N Chen lower-bound argument.** The exact theorem statement, `P2` convention, singular-series normalization, Wu weighted-sieve signs, fixed-residue distribution mechanism, and term-by-term arithmetic all survive hostile checking. The main unresolved audit-grade issue is narrower: **the last decimal rests on ordinary floating numerical integration with a very small reserve, not on a rigorous interval certificate that this child could independently validate.**

Accordingly, downstream work may cite Li's `1.9728` as a published literature theorem, but should retain the distinction between “published/peer-reviewed baseline” and “internally numerically certified inequality.”
