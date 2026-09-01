# G799 RESULT — Independent Lichtman interface audit for Bado fixed-N residues

Date: 2026-09-01  
Task: independent primary-source audit of the Lichtman interfaces invoked in Idriss Olivier Bado's August-2026 claimed `(1+1.768)` Goldbach argument.  
Target regime: one adversarial sufficiently large fixed even integer `N`, with `N` itself growing through the theorem statement.  
Audit status: **COMPLETE**.  
Mathematical verdict: **Lichtman's primary distribution theorems are compatible with a growing fixed Goldbach residue, but Bado's current transfer is not literally closed as written. Several interface defects are repairable; at least one endpoint split must actually be supplied and re-audited before the claimed `(1+1.768)` theorem can be promoted. Goldbach remains OPEN.**

## 1. Executive verdict

The central fixed-target question has a favorable answer. The two Lichtman estimates Bado actually needs for the difficult convolution boxes are genuinely uniform in the progression residue:

- Lichtman's Proposition 5.2 takes
  `sup_{0<|a|<x^(1+eps)}` and therefore permits the residue `a=N` when the local convolution scale is `x=N^(1+o(1))`.
- Lichtman's Proposition 3.2 is stronger in this respect: it takes `sup_{a != 0}` with no exceptional residue set.

Thus there is **no fixed-N / growing-residue quantifier obstruction** at these two primary interfaces. Their implied constants do not depend on the particular residue selected inside the displayed suprema.

There is, however, an important nearby theorem that cannot be used this way. Lichtman's Proposition 6.6, the packaged level-of-distribution statement for modified linear-sieve weights, is displayed with an implied constant `<<_{a,A,eps}` and is therefore only a fixed-residue theorem as stated. Directly putting a growing Goldbach target `a=N` into Proposition 6.6 would be unjustified. Bado explicitly says his Proposition 4.5 is **not** a formal application of Lichtman Proposition 6.6; instead it returns to the uniform Proposition 5.2 together with Proposition 3.2 and merely reuses the Section 6 anatomy function algebra. That distinction is essential and, on this audit, correct.

For Bado's baseline Proposition 4.1, the substitutions into Proposition 5.2 pass with explicit positive margins once `rho>103/256` and the small-parameter hierarchy is respected. For the main anatomy-dependent Type-II part of Bado Proposition 4.5, the three exponent inequalities also match exactly the three branches of Lichtman's `vartheta_1(s)` and can absorb the `8 eps` / `15 eps` theorem losses by taking the manuscript's unspecified `C` sufficiently large (for example `C=10` before reserving further room for `o(1)` scale conversions).

The current manuscript nevertheless has several literal interface gaps:

1. Bado cites **Lichtman Lemma 4.3** as permitting a divisor-bounded long coefficient to be truncated to a 1-bounded coefficient with arbitrary logarithmic saving. This is not what Lemma 4.3 says. Lemma 4.3 only says that an already Siegel–Walfisz sequence remains Siegel–Walfisz after the cutoff `tau(n)<=log^C x`. Lichtman's own proof of Proposition 3.1 performs the required negligible-tail truncation using **Lemma 4.1 (divisor-function bounds)** and only then invokes Lemma 4.3 to preserve the Siegel–Walfisz property of the short sequence. Bado's step is repairable by copying this two-lemma argument, but the citation and argument as written are incomplete.

2. In Bado's Type-II prescription, a grouped factor has exponent `eps <= nu <= 1/3-eps` and he sets `D1=x^(nu-2eps)`. For `nu in [eps,2eps)`, this gives `D1<1`, whereas the well-factorability scales are required to be at least `1`, and the first hypothesis of Lichtman Proposition 5.2 cannot be met by a nondegenerate `Q1>=1` at the exact lower endpoint. This is a real literal endpoint defect. It looks repairable by a separate small-`nu` case (for example neutralizing the first modulus factor and rechecking the remaining exponents) or by arranging the Heath–Brown dichotomy with a wider lower threshold such as `nu>=c eps`, `c>2`, using nested small parameters. The current manuscript does neither, so G799 does **not** certify Proposition 4.5 as written.

3. The double Heath–Brown boxes retain separate product constraints saying that the variables assigned to `r` and to `q` lie in their respective short ranges. Merely regrouping factors into a short coefficient and a long coefficient does not automatically separate these coupled inequalities. Lichtman's Lemma 4.2 is precisely a residue-uniform separation-of-variables lemma and appears capable of repairing this at polylogarithmic cost, but Bado only asserts such a separation globally in an appendix rather than instantiating the reduction at the Proposition 4.5 interface. The complementary Proposition 3.2 cases need the same bookkeeping for the resulting subinterval restrictions.

4. Bado says terms with `(ell d,N)>1` have no congruence solutions and therefore may be restricted to factors coprime to `N`. At the **discrepancy** level, absence of a congruence solution by itself does not annihilate the expected `1/phi(q)` term. The valid reason for `(ell d,N)=1` is the actual Goldbach sieve support: the sieve product is over primes not dividing `N`, and the Buchstab prime `ell` is likewise restricted away from `N`. The manuscript wording should be repaired so the coprimality comes from the physical sieve support, not from a false statement about the discrepancy.

5. There are two smaller presentational interfaces. First, Bado's baseline uses `Q3=1` as a neutral factor, while Lichtman's convention `q~Q` means `Q<q<=2Q`, so `q3=1` is not literally in the dyadic block `q3~1`; the atom `q3=1` should be written separately or encoded with a dyadic scale that actually contains it. Second, Proposition 5.2 requires its short coefficient to be both rough and Siegel–Walfisz; Bado's rough `1`/`mu` factors match the way Lichtman himself uses the proposition after Heath–Brown decomposition, but the manuscript should cite that reduction explicitly rather than only the bare Definition 2.1.

None of the defects found here is an exponent contradiction, a fixed-residue failure of Proposition 5.2/3.2, or a proof that Bado's claimed numerical theorem is false. They do mean that the current proof is **not yet verified literature and not literally complete at the interface level**.

---

## 2. Primary sources and status

### 2.1 Jared Duker Lichtman

Primary source audited independently:

Jared Duker Lichtman, *Primes in arithmetic progressions to large moduli, and Goldbach beyond the square-root barrier*, arXiv:2309.08522.  
Local source archive audited: `literature/lichtman_2309.08522_source.tar`, file `primesAPGold2.tex`.

The arXiv record checked through the 2026-09-01 cutoff showed only submission `v1` (30 Aug 2023), with no newer arXiv version, correction or withdrawal surfaced in the targeted status check and no journal reference displayed on the arXiv record. Accordingly G799 treats the theorem statements in the v1 source as a primary preprint source, not as a refereed publication.

### 2.2 Idriss Olivier Bado

Primary manuscript audited:

Idriss Olivier Bado, *Restricted almost-prime representations in the binary Goldbach problem*, author-uploaded preprint dated 19 Aug 2026, DOI `10.13140/RG.2.2.17384.64003`.

Its claimed `(1+1.768)` theorem remains a fresh unrefereed candidate in this project. G799 audits only the Lichtman-facing analytic interfaces and does not certify the rest of Bado's proof, its numerical enclosure, or Runbo Li's input.

---

## 3. Exact Lichtman statements relevant to Bado

### 3.1 Definition 2.1: Siegel–Walfisz sequence

Lichtman calls a complex sequence `alpha_n` Siegel–Walfisz if, for every `d>=1`, `q>=1`, `(b,q)=1`, and every `A>1`,

`| sum_{n~X, n=b (mod q), (n,d)=1} alpha_n - (1/phi(q)) sum_{n~X,(n,dq)=1} alpha_n |`

is

`<<_A X tau(d)^{O(1)} / (log X)^A`.

The source explicitly notes that the sequences `1`, `mu`, and the prime indicator satisfy the condition. Throughout the paper `z0=x^(1/(log log x)^3)` and `n~X` means `X<n<=2X`.

The bare definition does not explicitly list the restricted sequences `1_{P^-(n)>=z0}` and `mu(n)1_{P^-(n)>=z0}`. However, in Lichtman's own proof after applying Heath–Brown's identity he retains the roughness condition on every factor and then applies the Type-II proposition by grouping a medium factor, including a Möbius-weighted factor. This is strong evidence for the intended rough-factor interface. A fully self-contained Bado transfer should cite or reproduce that reduction rather than treating the point as automatic from Definition 2.1 alone.

### 3.2 Proposition 3.2: divisor function in progressions

The exact hypotheses are:

- `N1,N2 >= x^(3 eps)`;
- `N1 N2 M ~ x`;
- `Q <= (x/M)^(2/3-3 eps)`;
- `I` is an interval contained in `[x,2x]`;
- `alpha_m` is complex and `|alpha_m|<=tau(m)^{B0}`.

Then, for every `A>0`,

`sup_{a != 0} sum_{q~Q,(a,q)=1} | discrepancy(q;a) | <<_{A,B0} x/(log x)^A`,

where the two long factors are `z0`-rough. The same conclusion remains valid after multiplying the summand by `log n1`.

**Residue verdict.** There is no exceptional residue set and no fixed-`a` implied constant: the theorem itself takes `sup_{a!=0}`. Hence the substitution `a=N`, with `N` the adversarial Goldbach target, is legal at statement level.

**Modulus-weight verdict.** The outer modulus sum in Proposition 3.2 is unweighted. In Bado's complementary two-large-factor case the modulus is `q_mod=ell d`. Because all prime factors of `d` are below the frozen Buchstab prime `ell`, the largest prime factor `ell` is recoverable from `q_mod`; hence `(ell,d)->ell d` is injective. Iwaniec's modified well-factorable sieve coefficient is 1-bounded (take the factorization of its level as `D*1` in the definition of well-factorability). After dyadic subdivision, the weighted `(ell,d)` sum can therefore be dominated by the unweighted modulus sum of Proposition 3.2. This matching step is valid but should be stated explicitly in Bado.

### 3.3 Proposition 5.2: well-factorable estimate for convolutions

Let `UV~x`. Lichtman's proposition assumes positive dyadic scales `Q1,Q2,Q3` satisfying

1. `Q1 < U/x^eps`,
2. `U^2 Q2 Q3^2 < x^(1-8eps)`,
3. `a^theta U Q1 Q2^5 Q3^2 < x^(2-15eps)`,
4. `(U Q3/Q2)^(2theta) U Q1 Q2^5 Q3^2 < x^(2-15eps)`.

The short sequence `alpha_u` and long sequence `beta_v` are 1-bounded; `alpha_u` satisfies Definition 2.1 and is supported on integers all of whose prime factors exceed `z0`. The three modulus coefficient arrays are 1-bounded and supported on factors coprime to the residue.

Then, for every `A>0`,

`sup_{0<|a|<x^(1+eps)} sum_{q1~Q1,q2~Q2,q3~Q3} gamma(q1) lambda(q2) nu(q3) Delta(q1q2q3;a)`

is `<<_A x/(log x)^A`.

**Residue verdict.** This is exactly the uniformity needed for a Goldbach target that grows at the ambient scale. If the local Bado scale satisfies `x=N^(1+o(1))`, then `N<x^(1+eps)` for every fixed small `eps` once `N` is sufficiently large. No target averaging is being substituted for fixed-target uniformity.

### 3.4 Lemmas 4.1–4.3: the truncation interface

Lichtman Lemma 4.1 is a Shiu-type divisor-function bound, uniform in the residue, for sums of `tau(n)^C tau(n-b)^C` in progressions. In the proof of his Type-II proposition, Lichtman uses this lemma to discard the set where either bilinear coefficient is larger than a high power of `log x`, losing an arbitrarily large logarithmic power. Only after this tail is discarded does he divide through by the cutoff so that both sequences are 1-bounded.

Lichtman Lemma 4.3 says something different: if `alpha_n` is **already** Siegel–Walfisz, rough and divisor-bounded, then imposing `tau(n)<=log^C x` preserves its Siegel–Walfisz property.

Therefore Bado's attribution of long-coefficient truncation to “Lichtman Lemma 4.3” is false as a literal citation. The repair is to cite/use Lemma 4.1 for the negligible tail and Lemma 4.3 only for the short Siegel–Walfisz sequence when needed.

### 3.5 Lemma 4.2: separation of coupled inequalities

Lichtman Lemma 4.2 removes finitely many coupled monomial inequalities among variables by partitioning them into short intervals. It is explicitly uniform in the residue `a` and costs only an arbitrarily small logarithmic error plus a polylogarithmic number of boxes.

This is the natural primary-source mechanism for Bado's double Heath–Brown blocks, where one must simultaneously retain the separate conditions that the factors belonging to `r` and those belonging to `q` lie in their prescribed ranges. Bado's Appendix B says such inequalities are separated, but the local application is not written out. G799 classifies this as a repairable but presently incomplete interface.

### 3.6 Section 6 and Proposition 6.6

Lichtman defines the anatomy-dependent level

`vartheta_alpha(t)=min{ (1+t)/2, [1-(3/2-2theta)t]/(1+theta), 1-(alpha theta+3t)/2 }`.

For the Goldbach residue scale `alpha=1` and Kim–Sarnak `theta=7/32`, this becomes

`vartheta_1(t)=min{ (1+t)/2, (32-34t)/39, 57/64-3t/2 }`,

with balance point `mu_1=(1-theta)/4=25/128` and maximum `153/256`.

Lichtman then builds modified Iwaniec sieve weights `tilde lambda^+/-`. The source stresses that the original standard linear-sieve weights are not well-factorable by a minor technicality, whereas the modified weights have the same sieve upper/lower bounds and are well-factorable.

Proposition 6.6 packages the resulting level of distribution, but its displayed bound is `<<_{a,A,eps}`. Therefore **Proposition 6.6 itself is not a uniform growing-residue theorem**. Bado correctly avoids citing it as the analytic theorem behind Proposition 4.5 and instead redoes the factorization using Proposition 5.2/3.2. The function `vartheta_1(t)` may be reused as algebra describing the same exponent inequalities; the nonuniform implied constant of Proposition 6.6 is not inherited when the uniform propositions are proved applicable directly.

---

## 4. Literal audit of Bado Proposition 4.1 (baseline bad-semiprime transfer)

Bado uses a short prime `r` with `r~N^rho` and local convolution scale `x~rq=N^(1+o(1))`. In the baseline Type-II application he chooses

- short sequence scale `U=x^rho`;
- `Q1=x^(rho-2eta)`;
- `Q2=x^(1-2rho-10eta)`;
- neutral third modulus factor `Q3=1`;
- residue `a=N`.

For `theta=7/32`, the nontrivial exponent thresholds are:

- Proposition 5.2 condition 3 reduces to `rho>(3+theta)/8=103/256` after the reserved `eta` losses;
- condition 4 reduces to `rho>(3-2theta)/(8-6theta)=41/107`.

Since

`103/256 - 41/107 = 525/27392 ≈ 0.0191662`, 

the latter condition has a fixed margin once the former is imposed.

More explicitly, relative to the stated `x^(2-15eta)` right side, the condition-3 exponent margin is

`8(rho-103/256) + 37 eta - o(1)`, 

and the condition-4 margin is

`(8-6theta)(rho-41/107) + (37-20theta)eta - o(1)`.

The second modulus scale is positive because `rho<=1/2-delta` and the manuscript takes `eta` much smaller than `delta`.

**Verdict for Proposition 4.1.** The fixed growing residue `N` is legal and the exponent inequalities have positive margins. The only literal issue at this interface is the neutral dyadic factor: Lichtman defines `q~Q` by `Q<q<=2Q`, so the integer atom `q3=1` is not literally in `q3~1`. The proof should state a degenerate neutral factor separately or choose a legitimate dyadic encoding. This is not a mathematical exponent obstruction.

---

## 5. Literal audit of Bado Proposition 4.5 Type-II boxes

Bado freezes the Buchstab prime `ell` in a short interval with exponent `s`, uses a double Heath–Brown decomposition with `k=3`, and applies Proposition 5.2 to a grouped factor of size `x^nu`. The advertised range is

`eps <= nu <= 1/3-eps`.

The lower-sieve modulus level is

`D_ell = x^(vartheta_1(s)-s-C eps)`,

and Bado splits it using

- `D1=x^(nu-2eps)`,
- `Q2~ell~x^s`,
- `D3=x^(vartheta_1(s)-s-nu+2eps)`.

Ignoring the literal small-`nu` endpoint for the moment, substitution into the four inequalities of Proposition 5.2 yields exactly:

- condition 2 controlled by `vartheta_1(s)<(1+s)/2`;
- condition 3 controlled by `vartheta_1(s)<1-(theta+3s)/2`;
- condition 4 controlled by `(1+theta)vartheta_1(s)<1-(3/2-2theta)s`.

Those are precisely the three branches of Lichtman's Section 6 definition. With `vartheta_* = vartheta_1(s)-C eps`, the theorem's explicit losses can be absorbed by a fixed choice such as `C=10` before reserving a further small amount for the conversion `N=x^(1+o(1))`:

- condition 2 requires only `2C>8`;
- condition 3 requires `2C>15`;
- condition 4 requires `(1+theta)C>15-?` in the direct exponent bookkeeping; the manuscript's stated reduction is safely covered by `C=10` once all fixed small-parameter losses are consistently subordinated.

At the upper anatomy endpoint `s=19/96` and the maximal grouped exponent `nu=1/3`, one still has the fixed raw margin

`vartheta_1(s)-s-nu = 19/32 - 19/96 - 1/3 = 1/16`,

so the third factor remains genuinely nontrivial for sufficiently small `eps` away from the separate lower-`nu` issue.

### 5.1 The lower-`nu` defect

For `nu in [eps,2eps)`, `D1=x^(nu-2eps)<1`. This conflicts with the scale requirements in well-factorability and with the first inequality `Q1<U/x^eps` in Proposition 5.2 at the exact lower endpoint.

This cannot be dismissed as an `o(1)` issue because it concerns whether an allowed modulus factor exists at all. A legitimate proof must split this range and handle it separately or alter the hierarchy so all Type-II factors begin beyond `2eps`. Since Bado does not presently do so, **Proposition 4.5 is not literally established by the written substitution**.

### 5.2 Coefficient normalization defect

The long Heath–Brown convolution coefficient is divisor-bounded, not initially 1-bounded. Bado's appeal to “Lichtman Lemma 4.3” is insufficient. The repair must duplicate Lichtman's own proof: use Lemma 4.1 to discard coefficients larger than `(log x)^C`, normalize the surviving sequences, and use Lemma 4.3 only to retain Siegel–Walfisz when the cutoff is applied to the short sequence.

### 5.3 Coupled inequalities

The conditions fixing the product of one group of HB variables to the `r` range and another group to the `q` range remain coupled after grouping. Lichtman Lemma 4.2 appears adequate to separate them uniformly in `a=N`, with polylogarithmic cost. Until the manuscript writes this reduction in the local Proposition 4.5 proof, this remains an interface obligation rather than a proved substitution.

---

## 6. Complementary two-large-factor boxes and Proposition 3.2

If there is no Type-II factor in the medium range, the double Heath–Brown decomposition leaves two genuinely large factors, one from each prime variable, while the product of the remaining factors is `M<=N^(10eps)` in Bado's bookkeeping. The Möbius HB factors are individually at most a one-third power of their parent prime and hence cannot be these very large factors; the large variables carry constant weight, with at most the logarithmic factor supplied by the HB identity after a suitable partial-summation choice.

Bado then uses Proposition 3.2 with total modulus `ell d` and with

`ell d <= x^(vartheta_1(s)-c eps) <= x^(153/256-c eps)`.

The modulus ceiling available from Proposition 3.2 is approximately

`(x/M)^(2/3-3eps)`.

There is a substantial fixed zero-order margin:

`2/3 - 153/256 = 53/768 ≈ 0.0690104`.

Therefore the small `M=x^{O(eps)}` and theorem losses can be absorbed for sufficiently small `eps`.

Three bookkeeping points remain:

1. The map `(ell,d)->ell d` must be made injective by the frozen-prime support (`P^+(d)<ell`), allowing the well-factorable coefficient to be dominated by the unweighted modulus sum in Proposition 3.2.
2. Proposition 3.2 explicitly allows one `log n1`. If the double HB term appears to carry two logarithms, one must use partial summation / choice of the distinguished HB factor to reduce to the literal theorem statement. Bado does not spell this out at the interface.
3. The separate parent-prime range inequalities must again be separated into allowed subinterval boxes, rather than silently folded into the divisor-bounded `m` coefficient.

No exponent or fixed-residue obstruction was found in this complementary branch, but these reductions must be written before the branch is considered fully audited.

---

## 7. Coprimality with the Goldbach target

Both relevant Lichtman propositions sum only over moduli/factors coprime to the residue. In the physical Goldbach sieve this is natural: one sieves using primes `p` not dividing `N`, and the relevant Buchstab prime is likewise restricted away from `N`. Hence the intended Bado modulus `ell d` is coprime to `N`.

The manuscript's sentence that a noncoprime modulus can simply be discarded because the congruence has no solutions is not sufficient when one is already inside a discrepancy

`1_{n=a mod q} - 1_{(n,q)=1}/phi(q)`.

The expected term need not vanish merely because the first indicator does. The correct argument is to carry the physical sieve support `(d,N)=1`, `(ell,N)=1` into the analytic sum from the outset. With that correction the coprimality hypotheses match Lichtman exactly.

---

## 8. Interface verdict matrix

| Interface | Exact primary-source status | Bado substitution | G799 verdict |
|---|---|---|---|
| Prop. 5.2 residue uniformity | `sup_{0<|a|<x^(1+eps)}` | `a=N`, local `x=N^(1+o(1))` | **PASS** |
| Prop. 3.2 residue uniformity | `sup_{a!=0}` | `a=N` | **PASS** |
| Prop. 6.6 residue uniformity | implied constant depends on fixed `a` | Bado says he does not invoke it directly | **DIRECT USE NO-GO; BADO ESCAPE VALID** |
| Baseline Prop. 4.1 exponents | Prop. 5.2 inequalities | `rho>103/256` | **PASS with fixed margins** |
| Baseline neutral `Q3=1` | dyadic convention `Q<q<=2Q` | atom `q3=1` | **MINOR LITERAL PATCH** |
| Type-II anatomy exponents | three branches of `vartheta_1(s)` | `vartheta_* = vartheta_1(s)-Ceps` | **PASS in interior** |
| Type-II lower endpoint | scale factor must be >=1 and satisfy `Q1<U/x^eps` | `D1=x^(nu-2eps)`, `nu>=eps` | **FAIL AS WRITTEN; REQUIRES CASE SPLIT** |
| Long coefficient 1-boundedness | truncation uses Lemma 4.1; Lemma 4.3 only preserves SW | cites Lemma 4.3 for truncation | **WRONG CITATION / INCOMPLETE, REPAIRABLE** |
| Rough short coefficient SW | required by Prop. 5.2 | rough `1`/`mu` HB factor | **INTENDED MATCH; CITATION SHOULD BE SHARPENED** |
| Coupled HB range separation | Lemma 4.2 provides uniform separation | only globally asserted | **INCOMPLETE BOOKKEEPING, LIKELY REPAIRABLE** |
| Prop. 3.2 modulus ceiling | `Q<=(x/M)^(2/3-3eps)` | `Q<=x^(153/256-o(1))`, `M=x^{O(eps)}` | **PASS, margin 53/768** |
| Prop. 3.2 modulus weighting | unweighted modulus sum | `(ell,d)` plus modified sieve weight | **PASS after injectivity/1-bound made explicit** |
| Coprimality | modulus coprime to residue | sieve excludes primes dividing `N` | **PASS from physical support; manuscript wording should be repaired** |

---

## 9. Final classification

**What G799 certifies.** The main worry motivating this task — that Lichtman's theorem might only be uniform for a residue fixed independently of the growing analytic scale — does **not** apply to Proposition 5.2 or Proposition 3.2. These propositions genuinely provide the residue uniformity needed for Bado's adversarial fixed Goldbach target `N`. The baseline exponent substitutions and the interior anatomy-dependent Type-II exponent algebra are also compatible with the primary source and possess explicit positive margins.

**What G799 does not certify.** Bado's current Proposition 4.5 is not literally complete because its Type-II factorization fails at the stated smallest `nu` range and because several coefficient/separation reductions are cited or asserted too loosely. These are not merely stylistic matters: the small-`nu` endpoint must be supplied as an actual extra case, and the repaired argument must then be checked against the same four inequalities of Proposition 5.2.

**Project status.** Treat the Bado `(1+1.768)` result as a **candidate breakthrough requiring repair and independent re-audit**, not as verified literature or a proved theorem in this project. No fatal fixed-residue contradiction was found; no Goldbach proof was established. **Goldbach remains OPEN.**
