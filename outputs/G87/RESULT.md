# G87 RESULT — literature audit for the canonical low-complement cell

Date: 2026-08-29

Durable child task: `goldbach-g87-260829`

## 0. Bottom line

**[LITERATURE/NEGATIVE]** I did not find, among the requested papers or in a fresh search through the current 2024–2026 literature, a theorem that directly supplies the asymptotic needed for the canonical Route006 low-complement cell

\[
T_N(W_1,W_2,W_3)
 =\sum_{p_1,p_2}W_1(p_1)W_2(p_2)
   \sum_t W_3(t)\Lambda(t)\Lambda(N-p_1p_2t),
\]

with \(p_1,p_2\asymp N^{1/4}\), \(t\asymp N^{1/2}\), the exact Route006 root/moving-endpoint restrictions, and an explicit main term plus an error small enough **after the outer \(p_1,p_2\) normalization**. The missing input is not merely a larger Bombieri–Vinogradov exponent. It is a two-prime correlation with a varying Goldbach target, averaged over a very specific rough balanced semiprime coefficient.

**[CORRECTION TO PREDECESSORS]** The raw low-complement claim

\[
L_{\rm low}(N)=o(N/\log^2N)\qquad\text{uniformly for all even }N
\]

is not a viable target. G80 gives a PNT-averaging construction forcing \(-L_{\rm low}(N)\gg N/\log^2N\) for infinitely many even \(N\). I rechecked the argument and found no defect at the level needed here. Hence G81's statement that this raw little-\(o\) claim is “not mathematically refuted” is stale and must not be propagated. A useful theorem must instead give the **critical-scale main term explicitly**, or work after the correct Route006 centering/cross-sector cancellation.

The most useful near-hits separate into complementary strengths:

- **Assing–Blomer–Li (ABL)**: unusually strong tolerance for a Goldbach-sized residue and an explicit Titchmarsh-type main term, but the wrong arithmetic coefficient (`tau`) or, in the prime-AP corollary, no prime condition on the quotient and no exact rough-semiprime modulus selector.
- **Maynard III**: genuine uniformity in the residue class, but its large-modulus factorizations require a conveniently small/large divisor and do not cover the exact balanced \(N^{1/4}\times N^{1/4}\) modulus geometry.
- **Runbo Li 2602.20917 (current 2026 version)**: arbitrary bounded bilinear modulus weights and total level \(9/17\), but the exact quarter–quarter split fails its inequalities; the residue is fixed, and the result is still one-prime AP distribution.
- **Wright 2604.25177**: strongest direct descendant of the Fouvry–Radziwiłł unbalanced-convolution input checked here, but at \(Q=N^{1/2}\) its allowed short convolution factor is only \(N^{1/56-o(1)}\), far below the required \(N^{1/4}\); residue issue and second-prime issue also remain.
- **Zongkun Zheng 2512.22798**: a genuinely new near-hit on *simultaneous* APs, allowing one residue as large as \(x\), but the second modulus scale is at most \(x^{7/36}\), below \(x^{1/4}\), one modulus weight must be well-factorable, and the theorem still counts only one prime rather than a prime together with a prime quotient.
- **Yang 2608.13299** (13 Aug 2026): the newest clearly relevant paper I found. It gives convolution-type BV estimates with well-factorable weights, but its congruence/product structure and fixed-residue dependence do not produce the reflected prime-pair main term for the rough balanced semiprime coefficient.

Thus the G87 bridge remains unsupported by the surveyed literature.

---

## 1. Exact interface that Route006 actually needs

Put \(A=p_1p_2\asymp N^{1/2}\), with \(p_1,p_2\asymp N^{1/4}\), and let \(t=p_3\asymp N^{1/2}\). The low-complement contribution has the form

\[
-\sum_{p_1,p_2,p_3}\log p_3\,\Lambda(N-p_1p_2p_3),
\]

on the exact root/moving-endpoint region inherited from Route006. Since \(p_3\) itself is prime, \(\log p_3=\Lambda(p_3)\) exactly on this sector. Hence the derivative/log weight is naturally absorbed by a two-von-Mangoldt correlation:

\[
\sum_t \Lambda(t)\Lambda(N-At).
\]

Equivalently, if \(q=N-At\), then

\[
q\text{ prime},\qquad q\equiv N\pmod A,\qquad \frac{N-q}{A}=t\text{ prime}.
\]

This reformulation isolates the central obstruction. A theorem on primes \(q\equiv N\pmod A\) controls only the first prime. It normally sums over **all** quotients \((N-q)/A\), whereas this cell demands that the quotient be prime too. The extra primality condition is exactly the binary/shifted-prime feature that cannot be recovered from an AP discrepancy estimate merely by increasing the level of distribution.

A theorem adequate for the direct low-cell route should therefore provide, uniformly for the relevant even \(N\), something of the schematic form

\[
T_N(W)=M_N(W)+O\!\left(\frac{N}{\log^{2+\eta}N}\right)
\]

for some \(\eta>0\) (or another error that becomes \(o(N/\log^2N)\) after the exact outer normalization), where the main term is explicit and includes the local singular factors and the singular integral of the cutoffs.

### Required theorem features

1. **Balanced rough coefficient geometry:** \(A=p_1p_2\), \(p_i\asymp N^{1/4}\), not merely a smooth modulus or a modulus possessing an \(N^{o(1)}\)-sized factor.
2. **Varying Goldbach target:** residue/shift \(N\) is of size \(N\) and varies with the target even integer; “fixed \(a\)” is insufficient without a further uniformization argument.
3. **Two simultaneous prime conditions:** both \(t\) and \(N-At\) prime (or von Mangoldt weighted), not one prime in an AP with an unrestricted quotient.
4. **Correct weight and endpoint:** the \(\Lambda(t)\) derivative weight and the Route006 smooth/moving root constraints must survive the theorem application.
5. **Main term and outer normalization:** the theorem must identify the singular main term and give an error small after summing over \(p_1,p_2\). A bare one-sided upper sieve constant is not an asymptotic substitute.

---

## 2. Main-term normalization: what should be expected, and what may not be compared directly

### 2.1 Exact local singular factor for fixed \(A\)

**[DERIVATION]** For the two linear forms

\[
L_1(t)=t,\qquad L_2(t)=N-At,
\]

with \(A\) odd and \((A,N)=1\), the local obstruction count is two roots modulo a prime \(\ell\nmid AN\), but only one root when \(\ell\mid A\) or \(\ell\mid N\). Relative to the ordinary Goldbach singular series, this gives

\[
\mathfrak S_A(N)
 =\mathfrak S(N)\prod_{p\mid A}\frac{p-1}{p-2}.
\]

For \(A=p_1p_2\) with both primes of quarter-scale,

\[
\prod_{j=1}^{2}\frac{p_j-1}{p_j-2}=1+o(1),
\]

so the coefficient dependence of the singular series is asymptotically mild in this cell. This agrees with G78/G79.

### 2.2 Expected critical-scale main term

**[HEURISTIC — not a proved theorem]** Hardy–Littlewood/Bateman–Horn reasoning predicts, for a smooth \(t\)-interval of length comparable with \(N^{1/2}\),

\[
\sum_t W_3(t)\Lambda(t)\Lambda(N-At)
 \sim \mathfrak S_A(N)\,I_A(W_3),
\]

where the singular integral has size \(\asymp N^{1/2}\). Summing \(p_1,p_2\) as unweighted primes contributes the two outer prime densities, hence a quarter–quarter–half rectangular cell naturally has size

\[
\asymp \mathfrak S(N)\frac{N}{\log^2N},
\]

with an explicit geometric/cutoff constant. Thus the critical \(N/\log^2N\) scale is expected, not an error term to be wished away.

**[WARNING]** Route010's universal counterexample threshold

\[
2e^\gamma\log 2=2.46909064980598\ldots
\]

belongs to the **centered signed Route006 aggregate** and carries no extra singular-series factor. One must not compare a raw Hardy–Littlewood main term for \(L_{\rm low}\) directly to \(2.46909\ldots\). The singular main terms of all relevant sectors must first be inserted into the exact Route006 centering and only then can the residual signed margin be compared with Route010.

---

## 3. Candidate-by-candidate audit

The table records the feature that fails first; several candidates fail more than one requirement.

| Candidate | Scale / exponent at the relevant place | Residue quantifier | Modulus weight / geometry | Explicit main term? | Two-prime target? | G87 verdict |
|---|---|---|---|---|---|---|
| Fouvry–Radziwiłł, arXiv:1811.08672 | At \(Q=x^{1/2}\), unbalanced short side \(\le x^{1/72-o(1)}\); other branch \(x^{7/90}\) | fixed \(a\), \(|a|\le x/12\) | convolution AP average | discrepancy main term for convolution | no | far below quarter-scale; fixed residue; wrong target |
| Wright, arXiv:2604.25177 | current local v2 Cor. 2.2 gives \(N_{short}\le Q^{-33/28}x^{17/28-o(1)}\); at \(Q=x^{1/2}\): \(x^{1/56-o(1)}\) | common \(a\), \(|a|\le x/12\) | unbalanced convolution | AP/convolution expected term | no | improves FR but still far from \(x^{1/4}\) |
| Milićević–Qin–Wu, arXiv:2511.07550 | strong bilinear Kloosterman saving; G71 application leaves \(x^{3/20}\) bridge gap | local exponential-sum parameter | arbitrary modulus in Kloosterman bound | not the prime-pair main term | no | excellent local input, not application theorem |
| Grimmelt–Merikoski, arXiv:2508.17979 | divisor AP to almost all moduli exponent \(2/3\); two-small-factor hypotheses | AP setting | special two-factor moduli | yes for divisor problem | no | coefficient is \(d_2\), not prime pair |
| Assing–Blomer–Li, Uniform Titchmarsh divisor problems | prime-AP corollary reaches \(Q\le x^{1/2+\delta}\) | allows \(a_1\) up to \(x^{1+\delta}\) in prime-AP formulation | **unweighted** modulus average in relevant corollary | yes in Titchmarsh divisor theorem; AP expected term in prime corollary | no | best large-residue near-hit, but quotient prime absent and exact \(A=p_1p_2\) selection absent |
| Maynard III, arXiv:2006.08250 | uniform-residue large-modulus estimates; relevant factorization requires small factor around \(x^{1/10}\) (and other prescribed factors) | genuinely uniform in residue | conveniently factorable moduli | AP expected term | no | residue solved, balanced quarter–quarter geometry not solved |
| Maynard II / Pascadi 2025 | triply-well-factorable prime distribution; current Pascadi exponent \(5/8-o(1)\) | fixed/slow residue in the large-level regime | triply well-factorable | AP expected term | no | impressive level is orthogonal to exact rough-semiprime selector + pair condition |
| Runbo Li, arXiv:2602.20917 | bilinear total level \(9/17\), trilinear \(17/32\) | fixed nonzero \(a\) | arbitrary bounded bilinear factors, but theorem inequalities fail at quarter–quarter | AP expected term / sieve minorants | no | strongest direct modulus-weight near-hit; exact split fails |
| Yang, arXiv:2608.13299 | convolution-type BV, baseline well-factorable level at least \(4/7\), upper-bound linear-sieve variant at least \(3/5\) in stated regimes | fixed \(a\) in theorem constant | well-factorable convolution weights | AP/convolution expected term | no | newest near-hit found; wrong target and selector |
| Zongkun Zheng, arXiv:2512.22798 | simultaneous-AP Thm 1.1 has \(\theta\le7/36\) for one modulus family | one residue \(\ll\log^B x\), the other \(\ll x\) | one family arbitrary divisor-bounded, other well-factorable | prime AP expected term | no | handles a large residue but \(1/4>7/36\), wrong selector, no quotient prime |
| Banks–Shparlinski, arXiv:2506.08787 | multiple Möbius sums, ternary analogues | n/a | n/a | bounds, not this main term | binary analogue explicitly described as out of reach | no | corroborates structural difficulty, not a bridge theorem |

### 3.1 Wright versus Fouvry–Radziwiłł: precise scale loss

For Fouvry–Radziwiłł the old branch

\[
N_{short}\le Q^{-11/12}x^{17/36-\varepsilon}
\]

gives, at \(Q=x^{1/2}\),

\[
17/36-11/24=1/72.
\]

Wright's current local v2 TeX strengthens the corresponding branch to

\[
N_{short}\le Q^{-33/28}x^{17/28-\varepsilon},
\]

which at \(Q=x^{1/2}\) gives

\[
17/28-33/56=1/56.
\]

That is a real improvement, but the canonical cell asks for a quarter-scale factor. The exponent gap is

\[
\frac14-\frac1{56}=\frac{13}{56}.
\]

The alternative Wright branch \(N_{short}\le x^{7/90-\varepsilon}\) is also far short of \(x^{1/4}\). Moreover, these results are convolution-in-AP theorems with a common residue \(a\), not a theorem for \(\Lambda(t)\Lambda(N-At)\).

### 3.2 Runbo Li 2602.20917: why “level \(9/17\)” does not solve the quarter–quarter modulus

The current cached primary text states the bilinear-modulus hypotheses (up to \(x^{o(1)}\) losses)

\[
Q_1^2Q_2<x^{1-\varepsilon},\qquad
Q_1^7Q_2^{12}<x^{4-\varepsilon}.
\]

At the exact G87 split \(Q_1=Q_2=x^{1/4}\), the first constraint is harmless:

\[
2(1/4)+(1/4)=3/4<1,
\]

but the second becomes

\[
7(1/4)+12(1/4)=19/4>4.
\]

So the headline total exponent \(9/17>1/2\) cannot be imported as if it covered every factorization of a modulus near \(x^{1/2}\). It is achieved in an asymmetric region. This is a particularly important negative mapping for G87 because the modulus selector here is intrinsically balanced.

Even if the geometric inequality were repaired, the theorem still uses a fixed nonzero residue \(a\) and estimates a one-prime AP discrepancy; it does not impose that the AP quotient is prime.

### 3.3 Maynard III: residue uniformity is not the missing theorem by itself

Maynard III is the right paper to cite against the claim that “large varying residues are always impossible”: its chief feature is complete uniformity in the residue class. But the uniform theorem pays for that by requiring specific convenient factorization scales. In the cached primary statement, one relevant configuration includes a modulus factor at most about \(x^{1/10-o(1)}\); another minorant/corollary needs a divisor in a range around \(x^{2/5+\delta}\) to \(x^{3/7}\). A squarefree balanced semiprime with both prime factors \(\asymp x^{1/4}\) has neither feature.

Therefore the obstacle is not simply “fixed versus varying residue”: uniform-residue technology exists, but its modulus geometry does not match the canonical \(p_1p_2\) cell.

### 3.4 Assing–Blomer–Li: closest on Goldbach-sized residue, still missing the quotient prime

ABL's uniform Titchmarsh theorem is valuable because it gives an explicit main term for a shifted divisor correlation over a wide range of shifts. Its prime-in-AP corollary also tolerates a numerator/residue parameter of Goldbach size while reaching moduli \(Q\le x^{1/2+\delta}\) under its stated conditions.

But neither statement is the needed theorem:

- replacing the second prime by \(\tau\) changes the arithmetic problem and the main constant;
- the prime-AP corollary sums over the modulus without the exact rough balanced semiprime selector required here;
- most decisively, after writing \(q=N-At\), it counts prime \(q\) in a progression but does not require \(t=(N-q)/A\) to be prime.

Thus ABL demonstrates that the *size of the residue* is not by itself fatal, but it does not cross the binary-prime barrier.

### 3.5 Zongkun Zheng 2512.22798: useful new near-hit, but still one prime

Theorem 1.1 studies primes satisfying two congruences simultaneously,

\[
p\equiv a_1\pmod d,\qquad p\equiv a_2\pmod q,
\]

with \(|a_1|\le\log^B x\), \(|a_2|\le x\), an arbitrary divisor-bounded \(q\)-weight, and a well-factorable \(d\)-weight. Its \(q\)-exponent satisfies

\[
\theta\le\frac7{36}.
\]

A quarter-scale prime factor would require \(\theta=1/4\), exceeding the theorem by

\[
\frac14-\frac7{36}=\frac1{18}.
\]

Putting the full \(A\asymp x^{1/2}\) into that slot is of course even farther outside the range. Moving \(A\) into the well-factorable \(d\)-slot does not solve the problem either: the exact indicator of products of two quarter-scale primes is not supplied as a well-factorable weight by the theorem, and the target remains a count of a **single prime** subject to two congruences. There is no condition that a quotient attached to one congruence is prime.

### 3.6 Yang 2608.13299: newest relevant paper found

Yang's August 2026 paper proves convolution-type Bombieri–Vinogradov estimates with well-factorable weights, building on Pascadi-type technology. Its theorem concerns product/congruence sums of a prime variable with another convolution variable and gives strong distribution levels. It remains a theorem for equidistribution of a single prime (or prime-containing convolution) in APs with a fixed residue parameter in the relevant bound, not an asymptotic for

\[
\Lambda(t)\Lambda(N-p_1p_2t)
\]

with the rough balanced \(p_1p_2\) coefficient and a varying target \(N\). Consequently the larger level does not repair the missing second-prime condition.

### 3.7 Milićević–Qin–Wu and Grimmelt–Merikoski: powerful engines, not endpoint theorems

Milićević–Qin–Wu supply strong bilinear Kloosterman estimates for arbitrary admissible modulus. This is an important local analytic engine, but G71's application-level bookkeeping shows that in the relevant bridge one obtains roughly an \(x^{-1/20}\) saving where an \(x^{-1/5}\) shortening is needed, leaving an \(x^{3/20}\) deficit. More importantly for G87, the theorem itself contains neither the Goldbach pair main term nor the outer semiprime normalization.

Grimmelt–Merikoski obtain striking divisor-function equidistribution to almost-all moduli of exponent \(2/3\) under two-small-factor structure. The coefficient is \(d_2\), however. An asymptotic for a divisor function along a congruence cannot be re-labelled as an asymptotic for a second prime; doing so would erase the parity/binary-prime difficulty.

### 3.8 Pascadi, Maynard II, smooth-modulus results: level-of-distribution decoys

Current Pascadi results reach \(x^{5/8-o(1)}\) for primes with triply-well-factorable weights. Runbo Li's smooth-modulus sieve work also reaches beyond the square-root barrier in its own class. These are stronger numerical levels than G87 superficially appears to need, because \(A\asymp N^{1/2}\). But the G87 selector is neither a generic triply-well-factorable weight nor a smooth-modulus family: it is concentrated on products of two rough prime factors, each about \(N^{1/4}\). And even perfect AP equidistribution of \(\Lambda(q)\) for those moduli would still leave the quotient-prime condition.

The correct adversarial conclusion is therefore: **headline distribution exponent is not the bottleneck invariant.**

---

## 4. Independent correction: G80 overrides G81 on the raw-low little-o target

G80 selects fixed positive-proportion boxes, for a large scale \(X\), of the schematic form

\[
p_1\in[0.60,0.61]X^{1/4},\quad
p_2\in[0.70,0.71]X^{1/4},\quad
p_3\in[0.45,0.46]X^{1/2},\quad
q\in[1.00,1.01]X,
\]

and sets \(N=p_1p_2p_3+q\). These tuples lie inside the relevant low-complement inequalities for sufficiently large \(X\). Summing the nonnegative quantity \(-L_{\rm low}(N)\) over the resulting interval of even \(N\), one obtains a lower bound from

\[
\Big(\sum_{p_1}1\Big)
\Big(\sum_{p_2}1\Big)
\Big(\sum_{p_3}\log p_3\Big)
\Big(\sum_q\Lambda(q)\Big).
\]

The prime number theorem gives order

\[
\frac{X^{1/4}}{\log X}\cdot
\frac{X^{1/4}}{\log X}\cdot
X^{1/2}\cdot X
\asymp \frac{X^2}{\log^2X}.
\]

There are only \(O(X)\) admissible target integers in the resulting \(N\)-interval, hence for at least one even \(N\)

\[
-L_{\rm low}(N)\gg \frac{N}{\log^2N}.
\]

Repeating along unbounded \(X\) yields infinitely many such \(N\). This requires only PNT-scale input; it is not a Hardy–Littlewood conjecture. Therefore a uniform little-\(o\) statement for the **raw** low cell is refuted.

This does **not** refute the possibility that the correctly centered Route006 quantity, or a combination of complementary sectors, has an \(o(N/\log^2N)\) remainder after explicit main terms cancel. That distinction is the correct next target.

---

## 5. What theorem would genuinely move Route006?

There are two plausible theorem interfaces.

### Interface A: direct averaged two-prime asymptotic over rough balanced coefficients

Prove, for sufficiently smooth dyadic/localized \(W_i\) and uniformly in the required even \(N\),

\[
\sum_{p_1,p_2}W_1(p_1)W_2(p_2)
\sum_tW_3(t)\Lambda(t)\Lambda(N-p_1p_2t)
=
\sum_{p_1,p_2}W_1(p_1)W_2(p_2)
\mathfrak S_{p_1p_2}(N)I_{p_1p_2,N}(W_3)
+R_N,
\]

with

\[
R_N=o(N/\log^2N)
\]

(or a quantitative bound strong enough after the exact Route006 partition), including uniformity under the moving root boundary. This is essentially the theorem G87 was asked to find. I found no such result.

A slightly weaker but still useful theorem could average the error over \(N\) only if the parent route can independently convert that average into the universal all-counterexamples statement Route006 needs. No such conversion is presently supplied.

### Interface B: center first, then estimate the entire signed package

Because the raw low cell has a nonzero critical-scale main term, it may be more realistic to derive the explicit singular main terms for all complementary Route053 sectors first, verify their algebraic cancellation against the Route006 center, and ask modern AP/convolution theorems only to control the resulting **centered error**. This avoids demanding that one isolated physical cell be little-o.

For this approach, the immediate parent task should calculate the exact smooth singular-integral coefficient of each Route053 sector, with the transported logarithmic weights, before invoking any distribution theorem. Otherwise a genuine main term can be mistaken for an error and compared incorrectly to Route010's \(2.46909\ldots\) threshold.

---

## 6. Ranked assessment of the literature bridge

**[LITERATURE] Exact theorem found:** **NO**.

**[LITERATURE] Near-exact theorem with the required two-prime main term:** **NO**.

**Best result for Goldbach-sized residue:** ABL's prime-AP framework; fatal missing quotient-prime condition and exact modulus selector.

**Best result for uniform residue:** Maynard III; fatal balanced-semiprime factorization mismatch and missing quotient-prime condition.

**Best current arbitrary bilinear modulus-weight near-hit:** Runbo Li 2602.20917; exact \(1/4+1/4\) split violates the theorem's second size inequality, residue fixed, quotient prime absent.

**Best new simultaneous-congruence near-hit:** Zongkun Zheng 2512.22798; large second residue allowed, but \(1/4>7/36\), one weight well-factorable, quotient prime absent.

**Newest clearly relevant paper found as of 2026-08-29:** Zhiyuan Yang 2608.13299; still a convolution/AP distribution theorem rather than the required reflected prime-pair asymptotic.

**Most important adversarial correction:** do not ask any future child to prove `raw L_low = o(N/log^2 N) uniformly`; G80 refutes that target. Ask instead for the explicit low-cell main term and its cancellation/centering, or for a theorem directly controlling the centered full Route006 package.

---

## 7. Sources checked

### Required project sources

- `00_RESEARCH_PROTOCOL.md`
- `tasks/G87.md`
- `outputs/G71/{TRACE,RESULT}.md`
- `outputs/G78/{TRACE,RESULT}.md`
- `outputs/G79/{TRACE,RESULT}.md`
- `outputs/G80/{TRACE,RESULT}.md`
- `outputs/G81/{TRACE,RESULT}.md`
- `synthesis/PARENT_ROUTE_006_exact_triangular_signed_criterion.md`
- `synthesis/PARENT_ROUTE_010_exact_joint_margin_extremizer.md`
- `synthesis/PARENT_ROUTE_014_budgeted_one_hole_extremizer.md`
- `synthesis/PARENT_ROUTE_053_reciprocal_high_divisor_log_difference.md`

### Primary/current literature checked

- Fouvry–Radziwiłł, arXiv:1811.08672, local TeX `literature/fouvry_radziwill_1811.08672/FouvryRadzi7.tex`.
- Assing–Blomer–Li, *Uniform Titchmarsh divisor problems*, local TeX `literature/assing_blomer_li_2005.13915.tex`.
- Maynard, *Primes in arithmetic progressions to large moduli III: Uniform residue classes*, arXiv:2006.08250; cached primary text `outputs/G58/_maynard_uniform.txt`.
- Milićević–Qin–Wu, *Bilinear forms with Kloosterman sums and moments of twisted L-functions*, arXiv:2511.07550.
- Grimmelt–Merikoski, *The divisor function along arithmetic progressions and binary cubic polynomials*, arXiv:2508.17979.
- Wright, *Trilinear Kloosterman fractions I: partially fixed moduli and unbalanced convolutions*, arXiv:2604.25177; local current TeX `literature/wright_2604.25177/b-c_with_fixed_R_4.tex`.
- Runbo Li, *Primes in arithmetic progressions to large moduli and refinements of Harman's sieve*, arXiv:2602.20917; cached primary text `outputs/G38/runbo_li_2602.20917.txt`; current arXiv record rechecked.
- Pascadi, *On the exponents of distribution of primes and smooth numbers*, arXiv:2505.00653; current arXiv abstract rechecked (prime exponent \(5/8-o(1)\)).
- Banks–Shparlinski, *Multiple sums with the Möbius function*, arXiv:2506.08787.
- Zongkun Zheng, *Primes in simultaneous arithmetic progressions*, arXiv:2512.22798, especially Theorem 1.1.
- Zhiyuan Yang, *Convolution-type Bombieri-Vinogradov theorem with well-factorable Weights, and its applications*, arXiv:2608.13299.

I also screened newer/adjacent search results (including divisor-shift, smooth-modulus and Kloosterman-fraction papers) and found no theorem matching all five required interfaces. This is a survey conclusion, not a claim that no unpublished or differently phrased theorem can exist.
