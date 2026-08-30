# G53 RESULT — hostile audit of Route025 joint regrouping / balanced-semiprime obstruction

Date: 2026-08-29  
Durable child: `goldbach-g53-260829`  
Logical session: `s_63617d3528cd3bb1f6cc2cc5`

## Executive verdict

**Route025 survives the independent hostile audit, with its scope interpreted literally.**

For the pure fixed-`j=5` Heath–Brown block

\[
m_1=\cdots=m_5=1,\qquad n_1,\ldots,n_5\asymp x^{1/5},
\]

and a near-balanced squarefree semiprime modulus

\[
q=pr,\qquad p,r\asymp x^{T/2},\qquad T>\frac12,
\]

with Goldbach-sized residue `|a|=x^{1+o(1)}`, the following statement is independently verified:

> If one fixes this `j=5` layer, forms the MainProp `N` variable by multiplying any collection of the **original five positive-length integer variables** (allowing the complementary `N,M` orientation), and assigns the two **original modulus primes** to the three MainProp slots in every possible separated or bundled way, then there is a genuine open family of near-balanced `T>1/2` modulus boxes for which no such direct invocation of Lichtman's `MainProp` is possible.

The key points are stronger and more precise than the zero-slack parent calculation:

1. **All within-`j` subproducts were enumerated.** The only MainProp lengths surviving complement swapping are `nu=1/5` and `nu=2/5`; a `3/5` grouped product merely swaps to its `2/5` complement. The all-five grouping also fails in both orientations.
2. **All nine semiprime slot maps were independently enumerated.** At `nu=2/5,T=1/2`, writing the smaller modulus-prime exponent as `sigma`, feasibility in the zero-epsilon closure is exactly
   \[
   \boxed{\frac1{10}\le \sigma\le\frac15}.
   \]
   The balanced value `sigma=1/4` is excluded.
3. **Source epsilon losses strengthen the conclusion.** The only open zero-slack family becomes
   \[
   \boxed{\frac1{10}+\epsilon<\sigma<\frac15-8\epsilon}
   \]
   (for sufficiently small fixed `epsilon`), while the extra `Q3,Q1` point `sigma=1/10` disappears immediately.
4. At `nu=1/5,T=1/2`, the entire zero-slack feasible set is only the single unbalanced boundary split `(1/5,3/10)` in `Q1,Q3`; the source epsilon conditions make even that point impossible.
5. The balanced failure has **fixed positive margin** (`1/20` at the central zero-slack point), so it is not a boundary artifact. An explicit open box with `T>1/2` is given below.
6. `Fundamental`, Lichtman's stated `DoubleDivisor`, Maynard's underlying unweighted double-divisor lemma, complement-variable swapping, and Maynard's adjacent triple-divisor proposition do **not** directly cover this fixed balanced fivefold block.

However, this is still a **theorem-interface obstruction**, not a Goldbach obstruction and not a universal Heath–Brown obstruction. Route023's exact cross-`j` cancellation remains a real escape from the fixed-layer architecture. New weighted divisor estimates, further factorization of the original HB variables, or a pre-MainProp semiprime-specific transformation are also outside the theorem proved here.

Goldbach remains open.

---

## 1. Primary-source hypotheses used

Primary source inspected directly from the local recovered TeX:

- Jared Duker Lichtman, *Primes in arithmetic progressions to large moduli, and Goldbach beyond the square-root barrier*, arXiv:2309.08522, local archive `literature/lichtman_2309.08522_source.tar`, member `primesAPGold2.tex`.

For `NM\asymp x`, Lichtman's `proposition:MainProp` assumes

\[
Q_1<\frac{N}{x^\epsilon},
\tag{A_eps}
\]

\[
N^2Q_2Q_3^2<x^{1-8\epsilon},
\tag{B_eps}
\]

\[
|a|^\theta NQ_1Q_2^5Q_3^2<x^{2-15\epsilon},
\tag{C_eps}
\]

\[
\left(\frac{NQ_3}{Q_2}\right)^{2\theta}NQ_1Q_2^5Q_3^2<x^{2-15\epsilon},
\tag{D_eps}
\]

with `theta=7/32`. The `N`-sequence is 1-bounded, rough-supported, and Siegel–Walfisz; the `M`-sequence is 1-bounded.

For a Goldbach-sized residue, write

\[
N=x^\nu,\qquad Q_i=x^{u_i},\qquad |a|=x^{1+o(1)}.
\]

The zero-epsilon closure is

\[
u_1\le\nu,
\tag{A}
\]

\[
2\nu+u_2+2u_3\le1,
\tag{B}
\]

\[
\frac7{32}+\nu+u_1+5u_2+2u_3\le2,
\tag{C}
\]

\[
\frac7{16}(\nu+u_3-u_2)+\nu+u_1+5u_2+2u_3\le2.
\tag{D}
\]

For a literal squarefree semiprime `pr`, unique factorization means each modulus prime must be assigned whole to one of `Q1,Q2,Q3`; both may be bundled in one slot. Thus the nine ordered assignments of the smaller/larger factor are exhaustive for direct MainProp use.

---

## 2. Exhaustive within-`j=5` regrouping audit

The five positive-length variables are labeled `n_1,...,n_5`, each with exponent `1/5+o(1)`.

The nonempty subproducts have counts

\[
\binom51,\binom52,\binom53,\binom54,\binom55
=5,10,10,5,1.
\]

Sizes 1–4 give 30 oriented nontrivial bilinear splits, or equivalently 15 unordered partitions:

- five `1|4` partitions;
- ten `2|3` partitions.

The possible subproduct exponents are

\[
\frac15,\frac25,\frac35,\frac45,1.
\]

But `(B_eps)` already gives

\[
2\nu<1-8\epsilon
\]

even with `Q2=Q3=1`. Hence the chosen MainProp `N` side must have exponent strictly below `1/2`.

Therefore:

- `1|4` can only be oriented with `N` exponent `1/5`;
- `2|3` can only be oriented with `N` exponent `2/5`;
- a proposed `N=x^{3/5}` fails B before any modulus mass is inserted, and swapping gives exactly the `2/5` complement;
- similarly `4/5` swaps to `1/5`;
- putting all five variables into `N` gives `nu=1` and fails B; swapping gives `N=1`, for which `(A_eps)` would require `Q1<x^{-epsilon}`, impossible for `Q1>=1`.

Thus, after literally exhaustive complement swapping,

\[
\boxed{\text{the only MainProp subproduct exponents are }\nu=1/5\text{ and }\nu=2/5.}
\]

This is a geometry statement. It deliberately grants every grouped coefficient as analytically legal. MainProp's asymmetric coefficient hypotheses may eliminate some orientations, but eliminating candidates cannot manufacture an escape from the modulus-size contradiction.

This also answers the G52-envelope loophole: the full G52 envelope is defined only for `nu<1/2`. A `3/5` product cannot be inserted into that envelope; after role exchange one is simply back at `nu=2/5`.

---

## 3. Exact nine-map audit at `nu=2/5,T=1/2`

Let the modulus factor exponents be

\[
\sigma\le\tau,\qquad \sigma+\tau=\frac12,
\qquad 0\le\sigma\le\frac14.
\]

The independent script `outputs/G53/audit_exact.py` intersects (A)–(D) with exact rational arithmetic for all ordered assignments `(slot(sigma),slot(tau))`.

The result is:

| smaller factor | larger factor | feasible `sigma` in zero-epsilon closure |
|---|---|---:|
| `Q1` | `Q1` | none |
| `Q1` | `Q2` | none |
| `Q1` | `Q3` | none |
| `Q2` | `Q1` | `[1/10,1/5]` |
| `Q2` | `Q2` | none |
| `Q2` | `Q3` | none |
| `Q3` | `Q1` | `{1/10}` |
| `Q3` | `Q2` | none |
| `Q3` | `Q3` | none |

Hence

\[
\boxed{
\nu=\frac25,\ T=\frac12:
\quad \text{feasible}\iff\frac1{10}\le\sigma\le\frac15.
}
\]

This independently confirms the central Route025 factor-ratio claim.

### 3.1 Principal family `Q2(small),Q1(large)`

Here

\[
u_2=\sigma,\qquad u_1=\frac12-\sigma,\qquad u_3=0.
\]

A gives

\[
\frac12-\sigma\le\frac25
\iff \sigma\ge\frac1{10},
\]

while B gives

\[
\frac45+\sigma\le1
\iff\sigma\le\frac15.
\]

C gives the weaker bound

\[
\sigma\le\frac{141}{640},
\]

and D gives the weaker bound

\[
\sigma\le\frac{74}{285}.
\]

### 3.2 The isolated `Q3(small),Q1(large)` point

Here A gives `sigma>=1/10`, while B gives `sigma<=1/10`; hence only `sigma=1/10` survives in the closure.

### 3.3 Balanced point

The balanced value

\[
\sigma=\tau=\frac14
\]

lies strictly outside `[1/10,1/5]`. In the best separated assignment (`Q2,Q1`), B fails by

\[
2\cdot\frac25+\frac14-1=\frac1{20}.
\]

So balanced failure has fixed slack already before restoring epsilon.

---

## 4. Source epsilon losses at `nu=2/5`

For the only open zero-slack family, `sigma -> Q2`, `tau -> Q1`, `(A_eps)` and `(B_eps)` become

\[
\frac12-\sigma<\frac25-\epsilon
\iff
\boxed{\sigma>\frac1{10}+\epsilon},
\]

and

\[
\frac45+\sigma<1-8\epsilon
\iff
\boxed{\sigma<\frac15-8\epsilon}.
\]

The other two source inequalities give

\[
\sigma<\frac{141}{640}-\frac{15}{4}\epsilon
\]

and

\[
\sigma<\frac{74}{285}-\frac{80}{19}\epsilon,
\]

both weaker than the B-bound in the relevant small-epsilon regime.

Thus, for example whenever `epsilon<1/90`, the actual source-feasible family at `T=1/2` is exactly contained in

\[
\boxed{
\frac1{10}+\epsilon<\sigma<\frac15-8\epsilon.
}
\]

The isolated zero-slack `Q3,Q1` point disappears for every `epsilon>0`: A requires

\[
\sigma>\frac1{10}+\epsilon,
\]

whereas B requires

\[
\sigma<\frac1{10}-4\epsilon.
\]

Therefore the true theorem has **less** factor-ratio room than Route025's closure calculation, never more.

---

## 5. Exact nine-map audit at `nu=1/5,T=1/2`

The independent exact enumeration gives a still sharper statement than needed.

At

\[
\nu=\frac15,\qquad T=\frac12,
\]

the union of all nine zero-epsilon slot maps is the single point

\[
\boxed{
\sigma=\frac15,\quad \tau=\frac3{10},
\quad \sigma\to Q1,\ \tau\to Q3.
}
\]

No other factor ratio is feasible even at the closure boundary.

Restoring source epsilon makes this point contradictory:

A requires

\[
\sigma<\frac15-\epsilon,
\]

while B gives

\[
\frac25+2\left(\frac12-\sigma\right)<1-8\epsilon
\iff
\sigma>\frac15+4\epsilon.
\]

Hence no `T=1/2` semiprime slot assignment survives the actual source hypotheses at `nu=1/5`. This also excludes every `T>1/2` direct slot vector: every MainProp left-hand side is monotone increasing in `u1,u2,u3` (in D the net coefficients are `1`, `5-2theta`, and `2+2theta`, all positive), so any feasible vector of total mass `T>1/2` could be decreased in a positive slot to produce a feasible vector of total mass `1/2`, contradicting the exact enumeration above.

At the balanced point, any separated configuration using `Q1` already violates A by

\[
\frac14-\frac15=\frac1{20},
\]

with the remaining configurations failing other inequalities.

---

## 6. A genuine open balanced box with `T>1/2`

The preceding `T=1/2` calculation is useful for identifying the exact factor-ratio boundary, but the obstruction itself does not live only on that boundary.

A completely explicit robust box is:

\[
0.195<\nu_1<0.205,
\]

for one-factor groupings,

\[
0.395<\nu_2<0.405,
\]

for two-factor groupings, and

\[
0.251<u_p,u_r<0.252
\]

for the two modulus-prime exponents.

Then

\[
0.502<T=u_p+u_r<0.504,
\]

so this is uniformly beyond the square-root barrier and near-balanced.

### `nu_1` box

If `Q1` contains either modulus prime, A fails uniformly because

\[
u_1\le0.205<0.251\le u_1.
\]

If `Q1` is trivial and `Q3` is nontrivial, B fails with large margin. If both factors are bundled in `Q2`, C fails with large margin.

### `nu_2` box

The best separated possibility is `Q1,Q2`; but even at the most favorable endpoints,

\[
2\nu_2+u_2>2(0.395)+0.251=1.041>1.
\]

Any `Q3` use is worse in B. Bundling both factors in `Q1` fails A because

\[
u_1=u_p+u_r>0.502>0.405\ge\nu_2.
\]

Thus every slot map fails throughout this open exponent box already in the zero-epsilon closure. The actual negative epsilon margins only strengthen the contradiction.

This explicitly distinguishes Route025's real open obstruction from a mere equality phenomenon at `T=1/2`.

---

## 7. Loophole audit

### 7.1 `N,M` swapping / complement variable

No loophole.

MainProp is asymmetric because only the `N` sequence carries the rough/Siegel–Walfisz hypothesis, but the exponent geometry was audited after granting every possible orientation. A `3/5` product can only help by swapping to its `2/5` complement, already covered above; a `4/5` product swaps to `1/5`.

Thus G52's branch at `nu=2/5` is the only possible use of the `3/5` complement, and its favorable total envelope comes from **unbalanced** semiprime factor proportions, not from the balanced box.

### 7.2 Why G52's `Tmax(2/5)=477/800` does not help

G52 optimizes simultaneously over slot assignments and modulus-factor proportions. Its `Q1,Q2` optimizer at `nu=2/5` has

\[
u_1=\frac25,\qquad u_2=\frac{157}{800},\qquad u_3=0,
\]

with total

\[
\frac{477}{800}.
\]

This is highly unbalanced: the smaller modulus factor is about `0.19625`, inside the allowable `<=1/5` range. The balanced exponent `1/4` violates B. So the full G52 envelope and Route025 are consistent.

### 7.3 Fundamental lemma

Lichtman's `lemma:Fundamental` counts a single **unweighted rough variable** in an AP provided

\[
q x^\epsilon\le t.
\]

Here each original HB variable has length `x^(1/5+o(1))`, far shorter than a balanced semiprime modulus `q=x^(1/2+o(1))` or larger.

A product of three HB variables is long enough numerically (`x^(3/5)`), but as a grouped variable it carries a threefold divisor-convolution multiplicity and dyadic factor constraints. That is not the unweighted sequence of `Fundamental`. Opening the multiplicity returns to short original variables. Thus the stated Fundamental lemma does not directly bypass Route025.

### 7.4 DoubleDivisor

Lichtman's `proposition:DoubleDivisor` requires two explicit rough variables `N1,N2` and a divisor-bounded residual coefficient, with

\[
Q\le\left(\frac{x}{M}\right)^{2/3-3\epsilon}.
\]

Using two original `x^(1/5)` variables gives residual `M=x^(3/5)` and hence only

\[
Q\le x^{4/15-o(1)},
\]

well below square root.

A tempting formal regrouping would use two products of two HB variables, each of length `x^(2/5)`, leaving `M=x^(1/5)` and giving the attractive size ceiling `x^(8/15-o(1))`. But the two distinguished variables would then carry nontrivial factorization multiplicities.

This is not merely a stylistic objection. I inspected the local primary source underlying Lichtman's citation: Maynard's `Uniform.tex`, `lmm:DoubleDivisor`, is explicitly an **unweighted** two-divisor count over interval variables. Lichtman's proposition likewise allows the general divisor-bounded weight only on the residual `m` (plus an optional `log n1` version).

Therefore the `8/15` grouped calculation identifies a concrete target for a **new weighted DoubleDivisor theorem**, not a loophole in the theorem currently cited.

### 7.5 Adjacent Maynard triple-divisor theorem

As an additional hostile check, Maynard's `prpstn:Triple` was inspected. It handles two-factor moduli

\[
QR=x^{1/2+\delta}
\]

uniformly in the residue, with three explicit unweighted integer variables and a divisor-bounded residual `M`, provided

\[
M<\min\left(Rx^{-4\delta}(\log x)^{-C},\ Q^{1/2}x^{-2\delta}(\log x)^{-C}\right).
\]

For the pure fivefold block, taking three original `x^(1/5)` variables explicitly leaves residual

\[
M=x^{2/5}.
\]

For a balanced modulus, `Q,R=x^{1/4+\delta/2}`, so even at `delta=0` the two RHS exponents are only `1/4` and `1/8`. Thus this theorem also misses the block by a fixed exponent gap.

Grouping original HB factors into one of the three explicit variables would again introduce weights not present in the theorem statement.

### 7.6 Moving modulus mass into an integer coefficient

There is no literal MainProp loophole here. `Delta(q1q2q3)` uses the full modulus product, while the integer coefficient sequences are fixed independently of the modulus variables.

Moreover, for `(a,q)=1`, every integer contributing to `nm≡a (mod q)` is coprime to `q`; literally multiplying a modulus prime into `n` or `m` would kill the congruence modulo that prime.

One could fix a modulus prime and encode one CRT congruence into a new modulus-dependent coefficient, or use additive characters/reciprocity before MainProp. But that produces a different analytic object, generally destroying the fixed separable coefficient hypotheses. Such a transformation is a legitimate future research direction, but is outside the direct theorem interface audited by Route025.

### 7.7 Artificial splitting of modulus primes

No loophole for a literal squarefree semiprime. A prime cannot be split into two positive-power integer factors. The smooth/rough factor splitting inside the proof of MainProp cannot create extra positive-power factors when the original modulus primes are both large/rough. Cauchy copies are second-moment copies of the same original modulus roles, as already corrected and audited in G52.

### 7.8 Further factorization of the HB integer variables

This **is outside the proved obstruction**. Route025 only claims exhaustiveness for regrouping the original five variables. If one further decomposes an `n_i` into prime factors/Buchstab pieces, new integer-side exponents can appear. That is a genuinely different decomposition and is not ruled out here.

### 7.9 Cross-`j` cancellation

This is the most important surviving loophole.

Route023 proves exact finite-difference cancellation of the pure `m_i=1` composite sector across Heath–Brown `j`-layers when the cutoff forces all Möbius variables to be 1 (in particular for the canonical five-rough-factor witness when `k>=6`). Therefore the G53 result must not be promoted from

> fixed-`j`, separate-subsum theorem-interface obstruction

into

> unavoidable obstruction for every Heath–Brown proof.

The latter is false.

---

## 8. Classification

| Claim | G53 verdict |
|---|---|
| Pure `j=5`, all `n_i~x^(1/5)` block is legal | **verified** (from G52/source; not disputed) |
| Every original-variable subproduct/complement orientation has been covered by `nu=1/5` or `2/5` | **verified**, including the degenerate all-five case |
| A `3/5` product gives a new MainProp branch after swapping | **refuted**; it becomes the `2/5` complement |
| G52 full `nu<1/2` envelope can be applied directly at `nu=3/5` | **refuted** |
| At `nu=2/5,T=1/2`, feasible smaller-factor ratios are exactly `[1/10,1/5]` | **verified independently** |
| `Q3,Q1` contributes an interval at `nu=2/5` | **refuted**; only the zero-slack point `1/10` |
| Source epsilon preserves that `Q3,Q1` endpoint | **refuted**; it disappears for every `epsilon>0` |
| Source-epsilon open `Q2,Q1` family is `(1/10+epsilon,1/5-8epsilon)` for small epsilon | **verified** |
| At `nu=1/5,T=1/2` there is a nontrivial feasible ratio interval | **refuted**; only one zero-slack point `(1/5,3/10)` |
| That `nu=1/5` boundary point survives source epsilon | **refuted** |
| Balanced `(1/4,1/4)` is excluded at both relevant regrouping lengths | **verified with fixed `1/20` central margin** |
| Route025 only has a zero-slack boundary witness | **refuted**; explicit open `T>1/2` balanced box verified |
| Fundamental lemma directly handles a grouped `3/5` product with divisor multiplicity | **not in the stated theorem / no direct use** |
| Stated DoubleDivisor handles two grouped `2/5` distinguished variables | **refuted as a black-box citation**; theorem is unweighted there |
| A new weighted DoubleDivisor could potentially cover that `8/15` geometry | **open / plausible research target** |
| Maynard's existing triple-divisor proposition covers this balanced fivefold block | **refuted by its residual-`M` size condition** |
| Moving a modulus prime into a MainProp integer coefficient is a direct theorem-preserving operation | **refuted** |
| Further Buchstab/factor decomposition of the original `n_i` is ruled out | **not claimed** |
| Cross-`j` cancellation is ruled out | **false; Route023 exhibits it exactly** |
| Route025 fixed-layer/direct-slot theorem-interface obstruction | **independently hostile-audited / proved_lemma within stated scope** |
| Universal Heath–Brown obstruction | **false / not claimed** |
| Goldbach conjecture | **open** |

---

## 9. Recommended parent wording

Route025 can safely upgrade its status from “independent hostile audit pending” to something like:

> **proved theorem-interface obstruction, independently hostile-audited by G53.** For the pure fixed `j=5` all-`n` block and a nonempty open family of near-balanced squarefree semiprime moduli beyond `x^(1/2)`, every regrouping formed solely from products of the original five integer variables, every `N,M` complement orientation, and every direct assignment/bundling of the two original modulus primes into Lichtman's three MainProp slots fails the source hypotheses. The result does not exclude cross-`j` cancellation, further decomposition of the integer variables, weighted divisor estimates, or pre-MainProp semiprime-specific transformations.

This wording captures exactly what survived the audit without turning a black-box mismatch into an impossibility theorem.

---

## 10. Reproducibility

Task-local files:

- `outputs/G53/TRACE.md` — chronological audit trail;
- `outputs/G53/audit_exact.py` — dependency-free exact-rational enumeration of subproducts, both relevant `nu` values, all nine slot assignments, epsilon endpoint behavior, and the explicit robust `T>1/2` box;
- `outputs/G53/RESULT.md` — this self-contained result.

The exact script was run successfully after its final extension.

No Lean/lake compilation was used. No push was performed.
