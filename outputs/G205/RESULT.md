# G205 RESULT — hostile audit of absolute-sieve negligibility of the balanced-semiprime cell

Date: 2026-08-30  
Durable child: `goldbach-g205-260830`  
Logical session: `s_dbb102e4315350a4c0a0abf4`  
Status: **the automatic absolute-sieve `o(N/log N)` claim is not justified; the actual cell remains plausibly smaller and is not refuted.**  
Goldbach status: **OPEN.**

## 0. Verdict

Let `t` lie in a fixed compact subinterval of the first Route097 corridor
\[
  17/33<t<9/17,
\]
and put
\[
  Q=N^{t/2},\qquad B=N^{1-t}.
\]
Consider a fixed-share smooth cell of
\[
  q_1q_2 b+p_1p_2d=N,
\tag{0.1}
\]
where all four displayed prime variables lie in fixed multiplicative intervals of size `Q`, while `b,d` lie in fixed multiplicative intervals of size `B`. The physical Route086 weight is bounded by a constant times `log b log d`.

The hostile audit gives four separate conclusions.

1. **Natural dimension and scale.** The four prime coordinates really have generic sieve dimension `4`. The naive/raw integer mass of the five-dimensional hypersurface is `~N`; four prime densities therefore predict an unweighted cell of scale
   \[
   N/\log^4N,
   \]
   hence a `log b log d` weighted physical cell of scale
   \[
   \boxed{N/\log^2N}.
   \]
   This is consistent with a direct average-over-`N` lower calculation below.

2. **Uniform pointwise upper bound that is elementary and fully rigorous.** For every fixed even `N`, one can gain **three**, but not automatically four, prime-density logarithms. In the present corridor,
   \[
   \boxed{U_N\ll_t N/\log^3N}
   \tag{0.2}
   \]
   for the ordered unweighted cell, and therefore
   \[
   \boxed{W_N\ll_t N/\log N}
   \tag{0.3}
   \]
   for the physical cell with `log b log d`. Collision/nonreduced subcases are power-smaller.

3. **Why the fourth log is not a routine four-dimensional Selberg/Brun gain.** After using one inner prime `p_1`, the surviving progression has length
   \[
   K\asymp B/Q=N^{1-3t/2},
   \]
   while `p_2\asymp Q`. Thus
   \[
   \frac QK=N^{2t-1}>1
   \tag{0.4}
   \]
   throughout this corridor. Equivalently, the combined modulus `p_1p_2\asymp Q^2=N^t` is larger than the original `b`-interval `B=N^{1-t}`. A local upper-bound sieve sees `K/p_2+1=O(1)`, not the expected `K/p_2`; the `+1` is the missing logarithm/power-distribution problem. Recovering the fourth prime density requires nontrivial average equidistribution of these large product moduli / reciprocal residue classes, not merely the formal local sieve dimension.

4. **No hostile `N/log N` lower/main-order example was found.** There is, however, a rigorous family-level lower obstruction at the natural scale: for suitable fixed boxes and infinitely growing `X`, averaging over the resulting even targets gives some `N\asymp X` with
   \[
   \boxed{W_N\gg_t N/\log^2N}.
   \tag{0.5}
   \]
   Thus no uniform `o(N/log^2N)` statement is possible for all such boxes/targets. This does **not** refute `W_N=o(N/log N)`.

The sharp conclusion for Route098 is therefore:

> **Refuted argument, not refuted negligibility.** It is false to regard “four prime variables” plus a standard absolute upper-bound sieve as automatically proving `o(N/log N)`. The robust pointwise bound supplied by the direct absolute argument is only the critical `O(N/log N)` after the two dense logarithmic weights. Current literature checked here gives natural-scale asymptotics for related `E_2` correlations only after averaging the shift, or gives large-modulus prime distribution under factorability hypotheses that do not cover this balanced-semiprime geometry. A genuine pointwise theorem giving the missing fourth logarithm remains an open theorem-interface problem.

All statements below distinguish proved lemmas, literature-dependent comparisons, heuristic scales, and open interfaces.

---

## 1. Exact geometry and the correct dimension

Write
\[
 a=q_1q_2\asymp Q^2=N^t,\qquad c=p_1p_2\asymp Q^2=N^t,
\]
with
\[
 b,d\asymp B=N^{1-t}.
\]
There are six scalar variables `(q_1,q_2,p_1,p_2,b,d)` and one exact additive equation. The continuous/raw count therefore has five degrees of freedom. Multiplying the side lengths and dividing by the scale `N` of the equation gives
\[
 \frac{Q^4B^2}{N}=N.
\tag{1.1}
\]
The four prime restrictions each cost one logarithm at the heuristic/main-density level, so the predicted ordered unweighted mass is
\[
 U_N^{\rm heur}\asymp \frac{N}{\log^4N}.
\tag{1.2}
\]
Since `log b` and `log d` are each comparable with `log N` on a fixed power box,
\[
 W_N^{\rm heur}\asymp \frac{N}{\log^2N}.
\tag{1.3}
\]
This is the `r+s=4` instance of the heuristic hierarchy `N/log^{r+s-2}N` after the two dense log weights.

The important warning is that **formal sieve dimension is not the same thing as an available level of distribution for the base sequence**. Section 2 computes the local dimension; Sections 3–4 show where the global remainder problem loses the fourth logarithm.

Claim status for (1.1): **proved_lemma** as a side-length/dimension calculation.  
Claim status for (1.2)–(1.3): **heuristic**, later supported by the rigorous average lower calculation in Section 7.

---

## 2. Local densities: generically a four-dimensional sieve

Fix `b,d` and a prime `ell`; temporarily replace the four prime variables by unrestricted residue coordinates `x_1,...,x_4 mod ell`. Consider
\[
 b x_1x_2+d x_3x_4\equiv N\pmod\ell.
\tag{2.1}
\]
For a product of two residues, the number of pairs with product `u` is
\[
 A_\ell(0)=2\ell-1,\qquad A_\ell(u)=\ell-1\quad(u\ne0).
\tag{2.2}
\]

### 2.1 Generic prime: `ell` does not divide `bdN`

There are exactly two exceptional values of `u=x_1x_2`: `u=0` and the nonzero value for which `N-bu=0`. Hence the total number of solutions of (2.1) is
\[
 2(2\ell-1)(\ell-1)+(\ell-2)(\ell-1)^2
 =\ell^3-\ell.
\tag{2.3}
\]
If all four coordinates are required to be nonzero, both exceptional values are excluded and
\[
 \#V^\times(\mathbf F_\ell)=(\ell-2)(\ell-1)^2.
\tag{2.4}
\]
Thus the local survival ratio is
\[
 g_\ell
 =\frac{(\ell-2)(\ell-1)^2}{\ell^3-\ell}
 =\frac{(\ell-2)(\ell-1)}{\ell(\ell+1)}
 =1-\frac4\ell+O(\ell^{-2}).
\tag{2.5}
\]
So the generic removed density is `4/ell+O(ell^-2)`: **sieve dimension four**.

### 2.2 Prime dividing `N`, but not `bd`

Now the zero-product value occurs simultaneously on both sides. The total and all-unit counts are
\[
 (2\ell-1)^2+(\ell-1)^3=\ell^3+\ell^2-\ell,
\qquad
 (\ell-1)^3,
\tag{2.6}
\]
so again
\[
 g_{\ell,N}=1-\frac4\ell+O(\ell^{-2}).
\tag{2.7}
\]
After normalization by `(1-1/ell)^4`, these factors differ from `1` only by `O(ell^-2)`; primes dividing `N` do not produce a missing full logarithm.

### 2.3 Coefficient primes

If `ell|b` but `ell` does not divide `dN`, then the `x_3x_4` product is forced to a fixed nonzero residue while `x_1,x_2` are arbitrary. Hence
\[
 \#V=\ell^2(\ell-1),\qquad \#V^\times=(\ell-1)^3,
\]
and
\[
 g_{\ell,b}=(1-1/\ell)^2.
\tag{2.8}
\]
The local dimension drops from four to two at such a coefficient prime. Relative to the generic independent-prime factor `(1-1/ell)^4`, this inflates the singular factor by only `(1-1/ell)^{-2}`. Multiplying over coefficient primes gives at worst the familiar factors
\[
 \prod_{\ell|b}(1-1/\ell)^{-2}
 \prod_{\ell|d}(1-1/\ell)^{-2}
 \ll (\log\log N)^4
\tag{2.9}
\]
(up to an absolute/fixed-box constant), by the standard maximal order of `n/phi(n)`.

There are also local zero cases. For example, if `ell|b` and `ell|N` but `ell` does not divide `d`, then (2.1) forces `x_3x_4=0`; with four large prime coordinates, none congruent to the small prime `ell`, the cell is empty. Such primes suppress rather than enlarge the count.

**Conclusion.** The correct local dimension is genuinely four at generic primes. Local singular factors can contribute constants or polylogarithmic-in-`log log N` inflation from `b,d`; they do not explain a loss of an entire factor `log N`.

Claim status: **proved_lemma** (elementary finite-field count and standard `n/phi(n)` bound).

---

## 3. A uniform unconditional three-log upper bound

Let `U_N` be the ordered, unweighted number of tuples in the fixed boxes satisfying (0.1). Bounded smooth cutoffs can be inserted without changing the estimates below.

### 3.1 Generic case: `p_1` is coprime to `a=q_1q_2`

First choose the ordered pair `(q_1,q_2)`. Standard prime counting in a fixed relative interval gives
\[
 \#\{q_1,q_2\}\ll_t \frac{Q^2}{\log^2N}.
\tag{3.1}
\]
Fix `a=q_1q_2` and a prime `p_1\asymp Q` with `(a,p_1)=1`. Reducing (0.1) modulo `p_1` yields
\[
 a b\equiv N\pmod{p_1}.
\tag{3.2}
\]
The `b` interval has length `O(B)`. Since
\[
 \frac BQ=N^{1-3t/2}\to\infty
\tag{3.3}
\]
uniformly on compact subintervals of `t<9/17<2/3`, the number of admissible `b` is
\[
 \ll B/p_1+1\ll_t B/Q.
\tag{3.4}
\]
For each such `b`, put
\[
 M=\frac{N-ab}{p_1}.
\]
In a fixed-share cell `M` is nonzero and `|M|\ll N/Q`. The remaining equation is
\[
 M=p_2d.
\tag{3.5}
\]
Every admissible `p_2` is a prime divisor of `M` of size `\gg Q`. Therefore
\[
 \#\{p_2\asymp Q:p_2|M\}
 \le \frac{\log|M|}{\log(cQ)}
 \ll_t 1.
\tag{3.6}
\]
Once `p_2` is chosen, `d` is determined.

There are `O(Q/log N)` choices of `p_1`. Hence, for fixed `a`,
\[
 \#\{p_1,p_2,b,d\}\ll_t \frac Q{\log N}\frac BQ
 =\frac B{\log N}.
\tag{3.7}
\]
Combining with (3.1),
\[
 U_N^{\rm gen}
 \ll_t \frac{Q^2}{\log^2N}\frac B{\log N}
 =\boxed{\frac N{\log^3N}}.
\tag{3.8}
\]
This is a completely pointwise bound in `N`; no random-congruence probability is assumed.

### 3.2 Collision/nonreduced case: `p_1|a`

In the squarefree balanced-semiprime cell, `p_1|a` means `p_1=q_1` or `p_1=q_2`. Equation (3.2) then forces `p_1|N`. The number of prime divisors of a fixed `N` lying in a fixed interval `\asymp Q` is
\[
 O_t(1),
\tag{3.9}
\]
since their product is at most `N`. After choosing that collision prime, the other `q` prime has `O(Q/log N)` choices; `b` has `O(B)` choices; and the large-prime-divisor argument (3.6) again gives `O_t(1)` choices for `p_2`. Thus
\[
 U_N^{\rm coll}\ll_t \frac{BQ}{\log N}
 =\frac{N^{1-t/2}}{\log N}
 =o_t\!\left(\frac N{\log^3N}\right).
\tag{3.10}
\]
Repeated-factor squares `q_1=q_2` are absent from the Route098 Möbius cell because `mu(q^2)=0`; even in an enlarged positive majorant they are power-sparser than the generic pair family.

### 3.3 Restore `log b log d`

On the fixed power boxes,
\[
 \log b\log d\ll_t (\log N)^2.
\tag{3.11}
\]
Therefore (3.8)–(3.10) give
\[
 \boxed{W_N\ll_t \frac N{\log N}}.
\tag{3.12}
\]
The same argument works with bounded smooth fixed-share weights.

Claim status: **proved_lemma**.

---

## 4. The exact missing-log obstruction

The proof above visibly uses only three prime-density logarithms:

- `q_1` prime: one log;
- `q_2` prime: one log;
- `p_1` prime plus the congruence (3.2): one log;
- `p_2` prime: only the pointwise `O_t(1)` large-prime-divisor bound (3.6), no fourth log.

This is not an accident of notation.

### 4.1 Sequential view

After solving (3.2), write
\[
 b=b_0+p_1k.
\]
The `k` interval has length
\[
 K\asymp B/p_1\asymp B/Q=N^{1-3t/2}.
\tag{4.1}
\]
The condition `p_2|M` is a second congruence with modulus `p_2\asymp Q`. But
\[
 \frac{Q}{K}=\frac{Q^2}{B}=N^{2t-1}.
\tag{4.2}
\]
Since `t>17/33>1/2`, this tends to infinity by a fixed power. The second progression is shorter than its prime modulus. A routine progression count is only
\[
 K/p_2+1=O(1),
\tag{4.3}
\]
while the expected density term is `K/p_2=o(1)`.

### 4.2 Product-modulus view

Imposing both inner primes at once gives
\[
 a b\equiv N\pmod{p_1p_2},
\tag{4.4}
\]
with
\[
 p_1p_2\asymp Q^2=N^t>B=N^{1-t}.
\tag{4.5}
\]
Thus every modulus gives at most one `b`, and the trivial `+1` error per modulus is much larger than its expected `B/(p_1p_2)` contribution. Summing the `+1` errors over prime pairs is exactly what a naive “dimension four” argument is not allowed to do.

### 4.3 What a true four-log theorem would need

A successful theorem must average the residue errors in (4.4), equivalently show cancellation/equidistribution for the reciprocal classes
\[
 b\equiv N\overline a\pmod{p_1p_2}
\tag{4.6}
\]
inside a `B`-short interval while averaging over the relevant prime-product families (and eventually over the outer semiprime family as well). This is a bilinear/product-modulus dispersion or reciprocal-sum problem. It is not supplied by the local fundamental lemma of a Selberg/Brun/beta sieve alone.

This explains the apparent paradox:

- the local sieve dimension really is `4`;
- the global pointwise proof has only enough distribution to exploit `3` dimensions.

Claim status: **proved_lemma** for the exponent inequalities and the failure of the naive progression main term; **open** for whether some stronger current/future analytic input can uniformly restore the fourth logarithm in the complete Route098 cell.

---

## 5. Why standard nearby sieve theorems do not automatically repair (4.5)

This section records theorem-interface checks, not impossibility theorems.

### 5.1 Brun/Selberg upper sieve

A multidimensional upper sieve can turn local density `4/ell` into `log^{-4}` only when the underlying sequence has a sufficient level of distribution for the required squarefree divisibility conditions. In the present anisotropic hypersurface, divisibility by the product `p_1p_2\asymp N^t` is already beyond the `b`-length `N^{1-t}`. The remainder term is therefore the theorem, not a free byproduct of the dimension calculation. The elementary argument of Section 3 is what remains if no nontrivial average for those remainders is inserted.

### 5.2 Nair–Tenenbaum / Henriot polynomial-value bounds

Kevin Henriot's discriminant-uniform Nair–Tenenbaum theorem gives strong short-interval bounds for nonnegative multiplicative (or closely submultiplicative multivariable) functions of polynomial values, under explicit size conditions. For the linear polynomial `N-ab` those size conditions can be compatible with `b\asymp B`, so the theorem is worth checking.

However, the object needed here is the **second factorial moment of prime divisors in one fixed power interval**,
\[
 \sum_{\substack{p_1,p_2\asymp Q\\p_1\ne p_2}}1_{p_1p_2\mid N-ab}.
\tag{5.1}
\]
It vanishes when there are fewer than two such factors and is not a nonzero multiplicative function to which the quoted theorem can simply be applied. Replacing (5.1) by a usual positive multiplicative majorant such as a fixed divisor function destroys the desired `1/log^2N` sparsity; using a fixed exponential weight `z^{omega_P(n)}` similarly has an `O(1)` zeroth moment. Thus this general short-polynomial-value machinery does not, as an off-the-shelf corollary, restore the missing fourth prime density.

This is a theorem-interface no-match, not a claim that no adaptation is possible.

### 5.3 Maynard large-modulus prime distribution

James Maynard's *Primes in arithmetic progressions to large moduli III: Uniform residue classes* proves mean-value estimates beyond the square-root barrier for moduli with **conveniently sized divisors**, uniformly in the residue class. That is precisely the kind of extra distribution that can defeat a `+1`-error barrier in favorable factorizable families.

Route097's source-certified exponent translation requires a much smaller selected divisor scale than the two balanced factors `\asymp N^{t/2}` in the present residual. Consequently the balanced-semiprime anatomy was left outside that corridor. The abstract theorem cannot be invoked merely because `p_1p_2` is composite.

### 5.4 Bettin–Chandee reciprocal forms

Bettin–Chandee prove nontrivial bounds for trilinear Kloosterman-fraction sums with arbitrary coefficients. Such estimates are plausible ingredients after dispersion/Poisson for (4.6), but their theorem is not a ready-made positive upper sieve for the complete six-variable physical cell. Coefficient norms, Cauchy losses and restoration of all prime-factor families must be checked separately; the result cannot be counted as a free fourth prime density.

### 5.5 Almost-prime correlations: what is currently proved

Natalie Evans proves Hardy–Littlewood-type asymptotics for correlations of `E_2` numbers with a restriction on one factor, and for general `E_2` numbers, **for almost all shifts in a growing range**. Her paper explicitly emphasizes that exact-two-prime-factor counting is affected by the parity problem and uses the circle method/bilinear structure rather than claiming a pointwise sieve asymptotic.

This strongly supports the natural `E_2` density heuristic, but it does not give the required theorem here: Route098 fixes the target `N`, has growing coefficients/moduli, and needs a uniform statement for that fixed target rather than an exceptional-set-in-shift result.

**Literature verdict.** Among the standard/current inputs checked here, no theorem was found that directly upgrades (3.12) to `N/log^{1+eta}N` uniformly for every fixed even `N` on this complete balanced-semiprime cell. This is a bounded literature search, not a proof of nonexistence of every possible theorem in the literature.

Claim status: **literature** / **open theorem interface**.

---

## 6. Ordering multiplicities and weights

### 6.1 Prime-factor ordering

If both factors of a squarefree balanced semiprime lie in the same interval and are distinct, an unordered product `a=q_1q_2` has exactly two ordered representations. The same is true for `c=p_1p_2`. Thus switching between ordered prime quadruples and physical unordered semiprime pairs changes the count by at most
\[
 2\cdot2=4.
\tag{6.1}
\]
If the two factor boxes are disjoint/ordered by size, the multiplicity is one. No logarithmic multiplicity occurs.

### 6.2 Repeated primes

The Route098 Möbius support is squarefree, so `q_1=q_2` or `p_1=p_2` has coefficient zero. Even in a positive enlargement, squares contribute only `O(Q/log N)` products instead of `O(Q^2/log^2N)` ordered pairs and are power-sparser.

### 6.3 Dense logarithmic weights

On `b,d\asymp N^{1-t}`,
\[
 \log b\asymp_t\log N,\qquad \log d\asymp_t\log N.
\tag{6.2}
\]
Therefore the physical weights genuinely restore two logarithms. They are not harmless constants when comparing with the parent target `N/log N`: an unweighted `N/log^3N` estimate is exactly critical after weighting.

Claim status: **proved_lemma**.

---

## 7. A rigorous lower example at the natural `N/log^2 N` scale

Although I found no fixed-`N` construction of order `N/log N`, there is a simple unconditional average lower bound showing that the natural `N/log^2N` physical scale is genuinely attained for some targets.

Fix a large parameter `X` and narrow positive relative intervals
\[
 q_i,p_i\in[c_1Q,c_2Q],\qquad Q=X^{t/2},
\]
and
\[
 b,d\in[c_3B,c_4B],\qquad B=X^{1-t},
\]
chosen so that every sum `q_1q_2b+p_1p_2d` lies in one interval `J=[C_1X,C_2X]` of length `O(X)`. Restrict `b,d` to the same parity; for large `X` all four prime factors are odd, so every resulting target is even.

By the prime number theorem in fixed relative intervals,
\[
 \#\{q\in[c_1Q,c_2Q]:q\text{ prime}\}\asymp_t Q/\log X,
\tag{7.1}
\]
and similarly for all four prime variables. Also
\[
 \sum_{\substack{b\in[c_3B,c_4B]\\b\equiv\epsilon\pmod2}}\log b
 \asymp_t B\log X,
\tag{7.2}
\]
with the same estimate for `d`. Therefore the total `log b log d` weight of **all** tuples before grouping by their target is
\[
 \asymp_t
 \left(\frac Q{\log X}\right)^4
 (B\log X)^2
 =\frac{Q^4B^2}{\log^2X}
 =\frac{X^2}{\log^2X}.
\tag{7.3}
\]
There are only `O(X)` even integers in `J`. Pigeonholing (7.3) gives at least one even `N\in J` for which
\[
 W_N\gg_t \frac X{\log^2X}\asymp_t\frac N{\log^2N}.
\tag{7.4}
\]
If the physical convention uses unordered semiprime factors, divide by at most the constant `4` from Section 6; the scale is unchanged.

Thus:
\[
 \boxed{\sup_{N\asymp X}W_N\gg_t X/\log^2X.}
\tag{7.5}
\]
This rules out a uniform `o(N/log^2N)` bound and corroborates the dimension-four heuristic. It leaves a full logarithm between the best robust uniform upper bound (3.12) and this lower example.

Claim status: **proved_lemma**, using the prime number theorem in fixed relative intervals.

---

## 8. Sharpest scale established by this audit

For the complete balanced-semiprime cell in the Route097/098 first corridor, with fixed power boxes and fixed-share smooth weights:

| quantity | unconditional scale established here | status |
|---|---:|---|
| raw hypersurface before prime restrictions | `~` side-length scale `N` | dimension calculation |
| ordered unweighted prime cell, pointwise every fixed even `N` | `O_t(N/log^3 N)` | **proved_lemma** |
| weighted physical cell, pointwise every fixed even `N` | `O_t(N/log N)` | **proved_lemma** |
| weighted physical cell for some even `N~X` after averaging targets | `Omega_t(N/log^2 N)` | **proved_lemma** |
| expected weighted fixed-`N` main scale | `N/log^2 N` times local singular factor | **heuristic** |
| uniform `o(N/log N)` for every fixed even `N` | not proved by the checked standard absolute-sieve inputs | **open** |
| a fixed-`N` lower/main example `>=cN/log N` | not found | **open/negative search result only** |

The gap
\[
 \frac{N}{\log^2N}
 \quad\text{versus}\quad
 \frac{N}{\log N}
\tag{8.1}
\]
is exactly one prime-density logarithm, matching the short-product-modulus obstruction in Section 4.

A minimal useful new input would be a pointwise-in-`N` average over balanced prime products giving, schematically,
\[
 \sum_{p_1,p_2\asymp Q}
 \left(
  1_{\{N\bar a\bmod p_1p_2\}\in I_B}
  -\frac{B}{p_1p_2}
 \right)
 \ll \frac{B}{\log^{2+\eta}N}
\tag{8.2}
\]
after the correct outer averaging/weights, or an equivalent bilinear dispersion statement strong enough that summing all outer balanced-semiprime moduli yields an additional `log^{-eta}` beyond (3.12). The exact normalization would depend on the chosen smoothing and which variables are averaged first.

---

## 9. Primary sources independently checked

1. **James Maynard**, *Primes in arithmetic progressions to large moduli III: Uniform residue classes*, arXiv:2006.08250 (2020). The paper proves mean-value prime distribution beyond `x^{1/2}` for moduli with conveniently sized divisors, uniformly in residue classes. Relevant as a positive example of the additional factorable-modulus distribution needed beyond naive sieve remainders; the Route097 balanced-semiprime complement does not satisfy the source-certified selected-divisor window.

2. **Sandro Bettin and Vorrapan Chandee**, *Trilinear forms with Kloosterman fractions*, arXiv:1502.00769 (2015). Gives nontrivial reciprocal-phase trilinear estimates for arbitrary coefficients. Relevant as possible dispersion machinery, not as a direct absolute upper-sieve theorem for (0.1).

3. **Natalie Evans**, *Correlations of almost primes*, Mathematical Proceedings of the Cambridge Philosophical Society **174** (2023), 301–344, DOI 10.1017/S0305004122000251. Theorem 1.1 gives a restricted-`E_2` correlation asymptotic for almost all shifts down to polylogarithmic shift ranges; Theorem 1.3 treats general `E_2` correlations for almost all shifts in a larger range. The introduction explicitly notes the parity obstruction for counting integers with exactly two prime factors by sieve alone. These are average-shift results, not the fixed growing-residue theorem required here.

4. **Kevin Henriot**, *Nair–Tenenbaum bounds uniform with respect to the discriminant*, Mathematical Proceedings of the Cambridge Philosophical Society **152** (2012), 405–424; arXiv:1102.1643. Theorems 1/3 give short-interval upper bounds for suitable nonnegative multiplicative/submultiplicative functions of polynomial values. Checked as a possible way around the short progression; the exact “two distinct prime divisors in this fixed power interval” factorial moment is not an off-the-shelf multiplicative input retaining the required `log^{-2}` factor.

5. Standard prime-pair upper-bound sieve reference used in Evans, Lemma 2.1: **H. L. Montgomery and R. C. Vaughan**, *Multiplicative Number Theory I: Classical Theory*, Cambridge Studies in Advanced Mathematics 97 (2007), Corollary 3.14 and exercises. This supplies the standard comparison point for what a genuine two-prime linear-form sieve can do when the base progression has the required length/distribution.

Primary/source pages were checked independently on 2026-08-30; project route notes were used only to reconstruct the exact Route086/097/098 exponent geometry and target.

---

## 10. Final hostile assessment for the parent

- **Do not delete Route098 balanced-semiprime cells by saying “dimension four, hence four logs.”** That skips the level-of-distribution/remainder condition and is mathematically unjustified.
- **It is safe to record the pointwise absolute estimate `W_N=O_t(N/log N)`** for fixed-share balanced boxes, by the elementary three-log argument above.
- **The cell is not shown to be genuinely main-order `N/log N`.** Its natural and average-attained scale is instead `N/log^2 N` up to singular factors.
- **Therefore G205 does not produce a counterexample to the hoped-for `o(N/log N)` statement.** It identifies the exact missing theorem: one more logarithm of pointwise product-modulus distribution in the short-progression regime `p_1p_2>B`, uniformly for the fixed Goldbach target.
- **No Goldbach conclusion follows.**

No Lean/lake command was run. No push was performed.
