# G52 RESULT — hostile audit of Route022 semiprime `nu` envelope and Heath–Brown obstruction

Date: 2026-08-29  
Durable child: `goldbach-g52-260829`  
Logical session: `s_1eed3cf8646fc35da1d29429`

## Executive verdict

Route022 contains a correct and useful **MainProp exponent-geometry lemma**, but its claimed **Heath–Brown unavoidability barrier is not established and is refuted as stated by standard subproduct regrouping**.

The audit yields the following classifications.

1. **VERIFIED:** for a literal squarefree semiprime modulus, on the range `0<nu<1/3` considered in Route022,
   
   `Tmax(nu) = max(153/256 - 7nu/8, 1/2, 57/160 + 3nu/5)`.

2. **VERIFIED:** the exact bad interval for this direct two-prime MainProp geometry is the **closed** interval
   
   `[25/224, 23/96]`.
   
   The endpoints are genuinely bad once Lichtman's strict `epsilon` losses are restored.

3. **NEW / VERIFIED:** `MainProp` itself does **not** assume `N<=x^(1/3)`. Extending the same exact semiprime LP to its full feasible range `0<nu<1/2` gives
   
   `Tmax(nu) =`
   - `153/256 - 7nu/8`, for `0<nu<=25/224`;
   - `1/2`, for `25/224<=nu<=23/96`;
   - `57/160 + 3nu/5`, for `23/96<=nu<=103/256`;
   - `1-nu`, for `103/256<=nu<1/2`.

4. **VERIFIED, with a mapping correction:** the Cauchy variables in the proof of `MainProp` do not create a third intrinsic positive-power factor of a squarefree semiprime. But the exact final `lemma:Factorable` role mapping is
   
   `Q -> Q1`, `R -> Q3'`, `S -> Q2'`,
   
   not `R -> Q2'`, `S -> Q3'`.

5. **VERIFIED:** `DoubleDivisor` controls any chosen subset of moduli `q~Q` once its **integer-side** hypotheses hold, because the proposition already sums absolute errors over all such `q`. It is not, however, a generic theorem for weighted products in its two distinguished variables: those variables are unweighted rough variables (apart from an optional `log n1`), while only the residual `m` has an arbitrary divisor-bounded coefficient.

6. **REFUTED AS STATED:** the three explicit Route022 Heath–Brown witnesses do not survive standard subproduct regrouping as black-box “bad-nu” witnesses:
   - `k=3`, balanced `1/6`: group two factors and use `nu=1/3`, where `Tmax=89/160>1/2`;
   - `k=4`, balanced `1/8`: group two factors and use `nu=1/4`, where `Tmax=81/160>1/2`;
   - every `k>=5`, the stated `j=5`, `m_i=1`, `n_i~x^(1/5)` block: group two `n_i` and use `nu=2/5`, where `Tmax=477/800>1/2`.

   Maynard's primary source explicitly treats **some subproduct** of the original Heath–Brown variables as the Type-II variable and says to apply the Type-II proposition “by grouping variables suitably.” Thus this is a standard decomposition maneuver, not an artificial loophole.

7. **IMPORTANT LIMIT:** the preceding refutation does **not** prove a beyond-square-root theorem for every semiprime factor box. `Tmax(nu)` is an existence envelope over assignments and factor proportions. Very unbalanced semiprime factor splits can still fail all MainProp slot assignments even when `nu` is outside the bad interval. Therefore what is refuted is Route022's claimed universal obstruction from those three integer-side HB blocks, not the need for new work on arbitrary semiprime modulus weights.

8. **OPEN:** cancellation across different Heath–Brown `j`-layers is a real logical possibility, but no inspected theorem preserves and exploits that signed cancellation in the required Goldbach-sized-residue semiprime setting. It is not needed to refute the stated `HB-BARRIER`, because ordinary within-layer regrouping already does so.

Goldbach remains open. No proof of Goldbach is claimed here.

---

## 1. Primary sources recovered and audited

The decisive local primary source was

`literature/lichtman_2309.08522_source.tar`, member `primesAPGold2.tex`,

Jared Duker Lichtman, arXiv:2309.08522.

The following exact source components were recovered.

### 1.1 `MainProp`

Lichtman's Proposition `proposition:MainProp` states, with `NM~x`,

`Q1 < N/x^epsilon`,

`N^2 Q2 Q3^2 < x^(1-8epsilon)`,

`a^theta N Q1 Q2^5 Q3^2 < x^(2-15epsilon)`,

`(N Q3/Q2)^(2theta) N Q1 Q2^5 Q3^2 < x^(2-15epsilon)`,

where `theta=7/32` is the admissible exceptional-spectrum exponent used in Route022. The sequence in the `N` variable is required to be 1-bounded, rough, and Siegel–Walfisz; the `M` sequence is 1-bounded.

Crucially, the proposition itself contains **no hypothesis `N<=x^(1/3)`**.

### 1.2 `lemma:Factorable`

The source's `lemma:Factorable` assumes

`Q < N x^(-epsilon)`,

`N^2 R^2 S < x^(1-7epsilon)`,

`a^theta N R^2 S^5 Q < x^(2-14epsilon)`,

`(N R/S)^(2theta) N R^2 S^5 Q < x^(2-14epsilon)`.

Its variables `r1,r2,s1,s2` are second-moment copies arising after Cauchy; they are not four independent original modulus factors.

### 1.3 `DoubleDivisor`

Lichtman's Proposition `proposition:DoubleDivisor` assumes

`N1,N2 >= x^(3epsilon)`, `N1 N2 M ~ x`,

and

`Q <= (x/M)^(2/3-3epsilon)`.

The two explicit `n1,n2` variables are unweighted rough variables, except that one version allows `log n1`. The residual `m` alone carries a general divisor-bounded coefficient.

### 1.4 Heath–Brown identity

The recovered source gives the usual finite Heath–Brown decomposition with `j=1,...,k` and `m_i<=2x^(1/k)`. The displayed TeX uses a global sign `(-1)^j`; at `k=1` this would give `-Lambda`, so this is a global-sign typo relative to the standard `(-1)^(j-1)` form. Nothing in the G52 exponent or nonvanishing audit depends on this global sign.

### 1.5 Maynard source used to audit “standard regrouping”

I also inspected

`literature/maynard_2006.08250_source.tar`, member `Uniform.tex`.

Maynard uses the same strong Siegel–Walfisz condition, allows divisor-bounded Type-II coefficients, and in his Heath–Brown Type-II reduction explicitly selects terms for which **some subproduct** of the original `n_i,m_i` lies in the good Type-II interval. The proof then says that, after separating signs/inequalities, one applies the Type-II proposition “by grouping variables suitably.”

That source passage is central to the adversarial verdict below.

---

## 2. Independent exponent reduction of `MainProp`

Put

`N=x^nu`, `Qi=x^ui`, `|a|=x^(1+o(1))`, `theta=7/32`.

In the zero-`epsilon` closure, the four MainProp size inequalities become

**A**  `u1 <= nu`,

**B**  `u2 + 2u3 <= 1 - 2nu`,

**C**  `u1 + 5u2 + 2u3 <= 57/32 - nu`,

**D**  `16u1 + 73u2 + 39u3 <= 32 - 23nu`,

with `ui>=0`.

For a literal squarefree semiprime `pr`, at most two of `u1,u2,u3` can be positive-power original modulus slots. A prime cannot be split into two positive-power independent factors. Bundling both primes in a single slot is included among the one-slot cases.

Let

`T=u1+u2+u3`.

---

## 3. Exact six-support LP on `0<nu<1/3`

All six nonempty supports of size at most two were solved independently with exact rational arithmetic. Reproducible code is in `outputs/G52/lp_exact.py`.

### 3.1 One-slot supports

For `Q1` only,

`T1(nu)=nu`.

For `Q2` only,

`T2(nu)=57/160 - nu/5`.

For `Q3` only,

`T3(nu)=1/2 - nu`.

### 3.2 Two-slot support `{Q1,Q2}`

Set `u3=0`. The optimum on `0<nu<1/3` is at A and C:

`u1=nu`,

`u2=57/160 - 2nu/5`.

Hence

`T12(nu)=57/160 + 3nu/5`.

### 3.3 Two-slot support `{Q1,Q3}`

Set `u2=0`. A and B give

`u1=nu`, `u3=1/2-nu`,

so

`T13(nu)=1/2`.

### 3.4 Two-slot support `{Q2,Q3}`

Set `u1=0`. B and C give

`u2=25/128 + nu/4`,

`u3=103/256 - 9nu/8`,

and therefore

`T23(nu)=153/256 - 7nu/8`.

### 3.5 Spectral condition D is not secretly active

At the `{Q2,Q3}` B+C optimizer, the exact D slack (RHS minus LHS in the integer-multiplied form) is

`(525+672nu)/256 > 0`.

At the `{Q1,Q2}` A+C optimizer it is

`959/160 - 49nu/5 > 0`

throughout `0<nu<1/3`.

Thus no omitted D-constraint changes the Route022 envelope.

Consequently, on the range Route022 actually stated,

`Tmax(nu)=max(153/256-7nu/8, 1/2, 57/160+3nu/5)`.

This part of Route022 is correct.

---

## 4. Exact bad window and strict endpoint slack

The low branch meets `1/2` at

`153/256 - 7nu/8 = 1/2`,

hence

`nu = 25/224`.

The high branch meets `1/2` at

`57/160 + 3nu/5 = 1/2`,

hence

`nu = 23/96`.

Therefore the zero-slack closure has

`Tmax(nu)<=1/2`

exactly on

`[25/224,23/96]`.

The source inequalities are strict and carry fixed losses, so equality at an endpoint is not usable. Keeping the source `epsilon` terms gives the following branch bounds for a fixed Goldbach-sized residue `|a|=O(x)`:

- `{Q1,Q3}`: `T <= 1/2 - 5epsilon`;
- `{Q2,Q3}`: `T <= 153/256 - 7nu/8 - (39/8)epsilon`;
- `{Q1,Q2}`: `T <= 57/160 + 3nu/5 - (19/5)epsilon`.

Hence both `nu=25/224` and `nu=23/96` are strictly below a usable beyond-square-root level.

Conversely, for any **fixed** `nu` outside the closed interval, the zero-slack margin above `1/2` is positive, so choosing the theorem's fixed `epsilon` sufficiently small preserves a positive geometric margin. This statement concerns factor-size geometry only; it does not assert that every desired modulus weight has the requisite factorability.

Route020's special point `nu=1/5` is therefore correctly inside the bad interval and has direct-semiprime supremum exactly `1/2` before epsilon loss.

---

## 5. Full MainProp semiprime envelope on `0<nu<1/2`

Route022 stopped at `nu<1/3`, apparently because the later `WellFactorable` proposition has `N<=x^(1/3+epsilon)`. But `MainProp` does not have that upper bound.

Constraint B forces `nu<1/2` for any positive `Q2/Q3` geometry of interest, and exact vertex enumeration on that full interval gives

`Tmax(nu) =`

1. `153/256 - 7nu/8`, for `0<nu<=25/224`;
2. `1/2`, for `25/224<=nu<=23/96`;
3. `57/160 + 3nu/5`, for `23/96<=nu<=103/256`;
4. `1-nu`, for `103/256<=nu<1/2`.

The new breakpoint `103/256` is where the A+C `{Q1,Q2}` vertex reaches B. At that point

`Tmax(103/256)=153/256`.

For larger `nu`, the `{Q1,Q2}` A+B vertex gives `T=1-nu`.

The D inequality remains inactive on the envelope: on the A+C branch its slack is the expression already displayed above, and on the A+B branch it is satisfied throughout the relevant final branch (the D threshold is `nu>=41/107`, which is below `103/256`).

`outputs/G52/lp_extended.py` independently enumerates all one-/two-slot vertices and checks this piecewise formula at 499 exact rational points `nu=i/1000`, `1<=i<=499`, as well as the critical rational test points.

In particular,

`Tmax(1/4)=81/160`,

`Tmax(1/3)=89/160`,

`Tmax(2/5)=477/800`,

all strictly greater than `1/2`.

---

## 6. Exact `MainProp` -> `Factorable` variable mapping

The hostile audit confirms Route022's qualitative conclusion that Cauchy does not manufacture additional intrinsic modulus factorization, but the exact role mapping needs care.

In the MainProp proof the source first writes

`q2=q2' q2''`, `q3=q3' q3''`,

where the primed factors are rough and the double-primed factors are `z0`-smooth. It then sets, schematically,

`d=q2''q3''`, `r=q2'q3'`.

The smooth product satisfies only `d<=y0^2=x^o(1)` after the rough-modulus reduction. It cannot provide a new fixed positive exponent of modulus mass.

Dispersion and Cauchy introduce copies `r1,r2`; after expanding each copy back into `q2' q3'`, the proof invokes `lemma:Factorable`.

Matching the lemma's monomials fixes the roles uniquely:

`Factorable Q = MainProp Q1`,

`Factorable R = MainProp Q3'`,

`Factorable S = MainProp Q2'`.

Indeed,

`N^2 R^2 S`

becomes

`N^2 Q3'^2 Q2'`,

matching MainProp's `N^2 Q2 Q3^2`; and

`N R^2 S^5 Q`

becomes

`N Q3'^2 Q2'^5 Q1`,

matching the `Q1 Q2^5 Q3^2` pattern.

Therefore the second-moment variables `r1,r2,s1,s2` are copies of the same original rough roles. A squarefree semiprime does not acquire four independently selectable positive-power factors merely because the proof squares a sum.

This portion of Route022 survives the audit, modulo the corrected `R/S` labeling above.

---

## 7. What `DoubleDivisor` does and does not buy

Because `DoubleDivisor` proves an absolute sum over all `q~Q`, any subset of those moduli—including a semiprime-supported subset—is automatically controlled after discarding the other nonnegative absolute-error terms, **provided the integer-side structure fits the proposition**.

The structural restriction is the important part. The proposition has two distinguished rough variables `n1,n2` with unit weights (one may carry `log n1`) and one residual variable `m` with arbitrary divisor-bounded coefficient. Consequently:

- arbitrary HB factors may be absorbed into the residual `m` coefficient;
- but replacing a distinguished `n_i` by a product of several independently summed HB factors creates a divisor-convolution multiplicity and is not a direct invocation of the stated proposition;
- a new weighted/triple-divisor estimate could change this, but it is not `DoubleDivisor` as cited.

For the original balanced Route022 witnesses, choosing two explicit unweighted `n` factors gives the zero-order ceilings

- `nu=1/6`: `Q <= x^(2/9+o(1))`;
- `nu=1/8`: `Q <= x^(1/6+o(1))`;
- `nu=1/5`: `Q <= x^(4/15+o(1))`.

These are all far below `x^(1/2)`.

So Route022 is right that **DoubleDivisor alone**, used on two original balanced factors, does not solve those blocks. The error is to infer from that and the bad exponent of each individual factor that no standard Type-II regrouping can solve the same block.

---

## 8. Heath–Brown witnesses: legality audit

### 8.1 `k=3`, balanced `1/6`

The `j=3` layer permits a dyadic block with six variables of size `x^(1/6+o(1))`. The Möbius variables satisfy the required upper bound `m_i<=2x^(1/3)`. One can choose them squarefree/rough so the Möbius weights are nonzero, and the logarithmic factor on `n1` is nonzero.

Thus the block is legal.

### 8.2 `k=4`, balanced `1/8`

Likewise the `j=4` layer admits eight variables of size `x^(1/8+o(1))`; the `m_i<=2x^(1/4)` restriction is harmless. The roughness and nonzero-log conditions can be met.

This block is also legal.

### 8.3 every `k>=5`, `j=5`, `m_i=1`, `n_i~x^(1/5)`

The coefficient of `j=5` is nonzero for every `k>=5`. The unit choices `m_i=1` are legal in the original identity (`mu(1)=1`); after dyadic decomposition the endpoint can be isolated as a singleton/initial block. Five `n_i` can be localized near `x^(1/5)` so their product lies in the ambient `x` interval, with roughness and the logarithmic weight satisfied.

Thus this witness is also a legal layer/block.

Legality, however, is not the same as analytic unavoidability.

---

## 9. Standard subproduct regrouping refutes the stated `HB-BARRIER`

Route022 treats the exponent of an **individual original HB factor** as if it were the only possible exponent `nu` supplied to a Type-II theorem. This is not how standard HB decompositions are used.

Maynard's primary source makes the contrary convention explicit: he detects whether **some subproduct** lies in a Type-II interval and then applies the Type-II proposition “by grouping variables suitably.”

The three Route022 blocks all admit such a regrouping escape.

### 9.1 `k=3`: pair two `x^(1/6)` factors

Group two unweighted `n` variables not carrying the distinguished logarithm, e.g. `n2 n3`, into the Type-II `N` sequence. Its length is

`N~x^(1/3)`.

At `nu=1/3`, the exact direct-semiprime envelope is

`Tmax=89/160 = 0.55625 > 1/2`.

Thus the same dyadic block is not intrinsically trapped at bad exponent `1/6`.

### 9.2 `k=4`: pair two `x^(1/8)` factors

Similarly, grouping two suitable `n` factors gives

`N~x^(1/4)`.

At `nu=1/4`,

`Tmax=81/160 = 0.50625 > 1/2`.

The margin is small but positive, and the source epsilon can be chosen smaller than that fixed margin.

### 9.3 every `k>=5`: pair two `x^(1/5)` factors

The most important correction is here. Route022 argued that the `j=5`, `m_i=1`, `n_i~x^(1/5)` block forces `nu=1/5` forever. That conclusion silently imports the later `WellFactorable` upper bound `N<=x^(1/3)` into `MainProp`.

`MainProp` itself has no such upper bound. Group two of the five `n_i` into the Type-II sequence:

`N~x^(2/5)`.

The full MainProp semiprime LP gives

`Tmax(2/5)=477/800 = 0.59625`.

The zero-epsilon `{Q1,Q2}` optimizer is

`u1=2/5`, `u2=157/800`, `u3=0`.

This remains genuinely feasible with the source's strict losses. Taking

`u1=2/5-epsilon`,

`u2=157/800-(14/5)epsilon`

gives

`T=477/800-(19/5)epsilon`.

Constraint B retains slack

`3/800-(26/5)epsilon`,

so choosing

`epsilon < 3/4160`

keeps B strict. The condition `T>1/2` allows a much larger epsilon, and D has ample slack. Thus the escape is not a zero-epsilon endpoint artifact.

### 9.4 Coefficient hypotheses after regrouping

A product of two independently summed HB variables creates a localized divisor-convolution coefficient rather than a literal 1-bounded indicator. This does not resurrect the Route022 obstruction.

There are two source-supported reasons.

First, Maynard's Type-II proposition is formulated for divisor-bounded coefficients with the same strong Siegel–Walfisz condition, and his HB reduction explicitly groups arbitrary subproducts before applying it.

Second, Lichtman's own proof of `WellFactorable` begins by using the divisor-function lemma to discard the locus where divisor-bounded coefficients exceed a high power of `log x`, then normalizes the remaining coefficients to be 1-bounded; his `SiegelWalfiszMaintain` lemma preserves the SW condition under this truncation. For a fixed `q1,q2` semiprime dyadic box, the same exceptional-coefficient estimate incurs only logarithmic loss upon summing over the modulus variables.

The product remains rough when the constituent variables are rough. One may group factors not carrying the `log n1` weight, leaving that logarithm in the complementary `M` coefficient.

Hence the omitted regrouping is a real standard-decomposition loophole, not merely a change of exponents with illegal coefficients.

---

## 10. What the regrouping refutation does **not** prove

This distinction is essential.

`Tmax(nu)>1/2` is an **existence statement** about some allocation/proportion of the two prime modulus factors among the available MainProp slots. It does not say that every semiprime box of a given total exponent works.

For example, an extremely unbalanced semiprime with one factor already of exponent just above `1/2` can fail every two-slot assignment even at a favorable `nu`. A direct computational check confirms that there is no positive `delta` for which the above favorable `nu` values automatically cover **all** factor splits of total exponent `1/2+delta`.

Therefore the correct conclusion is:

- the named HB blocks are **not valid universal witnesses** showing that standard separate-subsum decomposition must hit the bad `nu` interval;
- but a proof targeting arbitrary semiprime modulus boxes still has a modulus-factor-proportion problem to solve.

A repaired parent route must jointly track

1. which subproducts of the HB variables may be used as `N`, **and**
2. the two prime-factor exponents of the modulus.

An “individual HB factor exponent only” obstruction is insufficient.

---

## 11. Fundamental lemma, Type I, reciprocity, and cross-`j` cancellation

### Fundamental lemma / direct Type I

For the original balanced factors, no single original rough variable has length at least `q x^epsilon` once `q>x^(1/2)`, so Lichtman's fundamental-lemma shortcut does not directly sum such a variable.

Trying to replace that single unweighted variable by a product of several independent factors changes the coefficient structure; at that point one is using a divisor/Type-II estimate rather than the cited one-variable fundamental-lemma shortcut.

### `DoubleDivisor`

As shown above, two original balanced variables do not provide enough `x/M` mass to reach the square-root scale. Grouping several original variables into either distinguished DoubleDivisor slot is not covered by the proposition's unweighted hypothesis.

### Reciprocity

No separate reciprocity trick located in the inspected Lichtman/Maynard passages turns an arbitrary failing semiprime factor split into a theorem outside these hypotheses. Reciprocity is already built into the dispersion/exponential-sum machinery underlying MainProp; it is not an extra black-box factor slot.

### Cross-`j` cancellation

The full Heath–Brown identity necessarily contains strong signed cancellation across `j`-layers: that is how the alternating convolution reconstructs `Lambda`. Route022 correctly notes that estimating every localized `j`-piece separately discards this cancellation.

However, the Maynard passage inspected for G52 does **not** exploit cross-`j` cancellation. It resolves inclusion-exclusion/sign choices and then applies Type-II estimates after grouping. No current source inspected here gives a large-residue semiprime theorem for the coupled signed sum obtained by postponing triangle inequality across `j`.

So cross-`j` cancellation is a legitimate open research direction, but G52 found a simpler loophole first: ordinary within-layer subproduct regrouping already invalidates the stated HB witness proof.

---

## 12. Current-literature check through 2026-08-29

The literature check was used only to look for an already available theorem that would supersede the mismatch; no newer theorem is imported without matching its hypotheses.

### Pascadi, arXiv:2505.00653v2 (preprint)

Alexandru Pascadi's *On the exponents of distribution of primes and smooth numbers* proves an unconditional `5/8-epsilon` exponent for primes with triply-well-factorable weights. I inspected the current primary TeX. The prime theorem fixes `a in Z\{0}` and has implied constant depending on `a`.

Thus it is a major improvement over Lichtman's `66/107` exponent in that weight class, but it does **not** by itself supply the uniform `|a|~x` estimate required by the Goldbach reflection, nor does an arbitrary semiprime-box indicator automatically become triply well-factorable.

As of this audit it is a preprint; Pascadi's 2026 Forum Math. Pi exceptional-Maass large-sieve paper is a published technical precursor.

### Runbo Li, arXiv:2602.20917 (2026 preprint)

Runbo Li's *Primes in arithmetic progressions to large moduli and refinements of Harman's sieve* gives new mean-value theorems with bilinear moduli up to `x^(9/17)` and trilinear moduli up to `x^(17/32)`, using variants of Harman's sieve.

This is direct evidence that changing the combinatorial/decomposition architecture can matter. The theorem advertised in the abstract is not the uniform Goldbach-sized-residue arbitrary-semiprime theorem needed to close this route.

### Maynard's published large-moduli work

Maynard's 2025 Memoirs AMS well-factorable result and the uniform-residue-class series provide strong complementary theorems, but under special weight/factorization hypotheses. No inspected theorem provides the exact arbitrary semiprime-box, Goldbach-sized-residue black box needed here.

### Other 2026 signed-average work

Recent work such as Tomos Parry's 2026 BLMS paper obtains power-saving cancellation in signed higher moments of prime-progression errors. This confirms that sign cancellation in arithmetic-progression averages can be substantial, but its averaging structure is not a cross-Heath–Brown-`j` estimate and does not directly apply here.

**Literature conclusion:** no current **published** theorem located in this audit erases the exact large-residue arbitrary-semiprime gap. Newer preprints improve adjacent weight classes/decomposition regimes but do not match all required hypotheses.

The withdrawn Drappeau–Radziwiłł improvement is not used anywhere in this result.

---

## 13. Classification table

| Claim | G52 verdict |
|---|---|
| Route022 six-support LP on `0<nu<1/3` | **verified** |
| `Tmax=max(153/256-7nu/8,1/2,57/160+3nu/5)` on that range | **verified** |
| bad interval `[25/224,23/96]` | **verified** |
| endpoints remain usable by equality | **refuted**; source epsilon makes them strictly bad |
| spectral inequality D changes the stated envelope | **refuted** |
| Cauchy copies create extra intrinsic modulus factors | **refuted** |
| exact Factorable map `R=Q2', S=Q3'` | **refuted**; correct is `R=Q3', S=Q2'` |
| DoubleDivisor controls semiprime subsets when its sequence hypotheses hold | **verified** |
| DoubleDivisor permits arbitrary weighted grouped distinguished variables | **refuted / not in theorem** |
| original DoubleDivisor ceilings `2/9,1/6,4/15` for the three balanced witnesses | **verified** |
| `MainProp` requires `N<=x^(1/3)` | **refuted** |
| full MainProp semiprime envelope stops at `nu=1/3` | **refuted**; extended through `nu<1/2` above |
| `k=3` balanced `1/6` is a legal HB block | **verified** |
| `k=4` balanced `1/8` is a legal HB block | **verified** |
| `k>=5`, named `j=5,m_i=1,n_i~x^(1/5)` is legal/nonzero | **verified** |
| those legal blocks force any standard Type-II treatment to use the individual bad exponent | **refuted by standard subproduct regrouping** |
| Route022 `HB-BARRIER` as a black-box unavoidability statement | **refuted as stated** |
| every arbitrary semiprime factor box is now handled | **not proved; false as a consequence of `Tmax` alone** |
| cross-`j` cancellation is impossible | **not claimed / open** |
| a current published theorem directly closes the Goldbach semiprime large-residue gap | **not located** |
| Goldbach conjecture | **open** |

---

## 14. Recommended repair to the parent route

Route022 should retain Sections 1–4's direct-semiprime exponent calculation, with the exact endpoint losses and the corrected `Factorable` role mapping, but its HB-unavoidability section should be replaced.

A safe replacement is:

> For a **fixed Type-II exponent `nu` chosen before regrouping**, direct squarefree-semiprime MainProp geometry has a genuine closed bad interval `[25/224,23/96]`. This obstructs any argument that is forced to use such a `nu`. However, a Heath–Brown dyadic block generally permits products of several original variables to be regrouped into the Type-II sequence. Therefore no universal HB obstruction follows from the presence of an individual variable with exponent in the bad interval. A valid global obstruction must jointly optimize over all admissible subproducts and all semiprime modulus-factor assignments, while respecting coefficient/Siegel–Walfisz hypotheses.

The strongest surviving research target is therefore more precise than Route022's `HB-BARRIER`:

**Joint regrouping/modulus-box problem.** For every HB/Vaughan block produced by the chosen decomposition and every semiprime modulus box that contributes to the parity-weight target, either exhibit an admissible grouped Type-II variable and a MainProp/other theorem assignment, or identify a specific pair `(integer-side block, modulus-factor proportions)` that survives *all* legal regroupings and known estimates.

That is the next falsifiable obstruction worth proving. The bad-`nu` interval remains an important local constraint inside that joint problem, but it is not by itself a decomposition impossibility theorem.

---

## 15. Reproducibility

Files in `outputs/G52/`:

- `TRACE.md` — chronological source recovery, derivations, corrections, literature audit, and loophole search;
- `lp_exact.py` — exact rational six-support audit on the Route022 range;
- `lp_extended.py` — exact vertex enumeration and full-range envelope checks on `0<nu<1/2`;
- `RESULT.md` — this self-contained result;
- `SHA256` — created after finalization and containing the SHA-256 of `RESULT.md`.

No Lean/lake compilation was used. No push was performed.
