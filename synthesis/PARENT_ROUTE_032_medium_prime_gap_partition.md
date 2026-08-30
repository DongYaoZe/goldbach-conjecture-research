# Parent Route 032 — medium-prime gap partition of the hostile fivefold cell

Date: 2026-08-29

Status: **[proved combinatorial/sieve partition + one isolated analytic lemma]**.  This strengthens Route031 by eliminating the ultra-small-prime nuisance.  It concerns only the fixed `j=5` balanced-semiprime critical box hostile-audited in Route025/G53.

Fix concrete constants
\[
\eta=\frac1{10},\qquad \varepsilon=\frac1{100},
\]
and put
\[
y=\exp((\log x)^\eta),\qquad z=x^\varepsilon.
\]
Thus `eps<1/76<1/72`, leaving a fixed exponent margin inside both the corrected Wright and classical Bettin--Chandee small-variable thresholds from Route031.

## 1. Partition

For each original variable `n_i~x^(1/5)`, call a prime divisor `s|n_i` **medium** if
\[
y\le s\le z.
\]
Partition the fivefold tuples into:

- `G` (good/extractable): at least one `n_i` has a medium prime divisor;
- `E` (gap-sifted exceptional): none of the five variables has any prime divisor in `[y,z]`.

This is an exact partition.  Unlike the earlier all-`z`-rough split, `E` includes integers built from ultra-small primes `<y`; hence no separate ultra-small-factor band remains.

## 2. Sieve bound for one gap-sifted variable

Let `X_i~x^(1/5)`.  By the dimension-one Selberg/Brun upper-bound sieve applied only to the prime set `[y,z]`, uniformly for each fixed localized interval,
\[
\#\{n\asymp X_i:(n,\prod_{y\le p\le z}p)=1\}
\ll X_i\prod_{y\le p\le z}\left(1-\frac1p\right)+O(x^{o(1)}z^{O(1)}).
\]
Mertens' product formula gives
\[
\prod_{y\le p\le z}\left(1-\frac1p\right)
\asymp \frac{\log y}{\log z}
\asymp (\log x)^{-9/10}.
\]
Since `z=x^(1/100)` is far below `X_i=x^(1/5)`, the sieve remainder is absorbed.  Hence
\[
\boxed{
|E_i|\ll \frac{x^{1/5}}{(\log x)^{9/10}}.
}
\tag{E1}
\]

Multiplying the five independent interval counts,
\[
\boxed{
\#E\ll \frac{x}{(\log x)^{9/2}}.
}
\tag{E5}
\]

## 3. Balanced-semiprime divisor multiplicity

For a fixed tuple put `m=n_1...n_5`.  In a fixed near-balanced modulus box `q=pr`, with `p,r>=x^(1/4-rho)`, the condition `m==N (mod q)` gives `q|(N-m)`.

If `N-m!=0`, an `O(x)` integer contains only `O_rho(1)` prime factors in that size range and therefore only `O_rho(1)` such balanced semiprime divisors.  If `N=m`, the exact diagonal contributes at most `tau_5(N) x^(1/2+o(1))=x^(1/2+o(1))` before logarithmic weights.

For the centered mean term,
\[
\sum_{q=pr\ \mathrm{in\ box}}\frac1{\phi(q)}\ll1
\]
trivially.  Thus both actual and mean pieces inherit the tuple bound (E5).

Restoring the one Heath--Brown logarithm and the one Route006 high-divisor logarithm yields
\[
\boxed{
E\text{-contribution}
\ll \frac{x}{(\log x)^{5/2}}+x^{1/2+o(1)}
=o(x/\log x).
}
\tag{E-gap}
\]
This is unconditional for the localized critical box.

## 4. Separable medium-prime extraction

The good set `G` must be decomposed without making the long coefficient depend on the exact extracted prime.  Use Fouvry--Radziwill's fine multiplicative partition.  Let
\[
\Delta=(\log x)^{-B}
\]
with a fixed large `B` (say `B=20`) and partition `[y,z]` into
\[
I_\ell=[Y_\ell,(1+\Delta)Y_\ell).
\]

First remove the tuples for which some `n_i` has two (not necessarily distinct) medium prime factors in the same `I_l`.  For one interval,
\[
\sum_{r,s\in I_\ell\atop r,s\ prime}\frac1{rs}
\ll \left(\frac{\Delta}{\log Y_\ell}\right)^2.
\]
Summing over `l` gives `O(Delta/log y)`; the integral main term contributes
\[
O\left(X_i\frac{\Delta}{\log y}\right),
\]
while the integer-counting `+1` errors contribute at most `x^{2eps+o(1)}` for that variable.  After multiplying by the four remaining interval lengths and restoring the two log weights, the repeated-cell exceptional tuples contribute
\[
O\left(x(\log x)^2\frac{\Delta}{\log y}
ight)
+x^{4/5+2\varepsilon+o(1)}
=o(x/\log x)
\]
for `B=20`.

On the remaining good tuples, choose the first original variable (under a fixed order) containing a medium prime and the first occupied fine interval `I_l`.  Uniqueness in that interval gives a factorization
\[
n_i=s t,\qquad s\in I_\ell\text{ prime},
\]
where the conditions imposed on `t` and on the other four variables depend on the **interval index** `l` but not on the exact prime `s`.  Thus each cell is a separable convolution
\[
\beta_\ell(s)*\alpha_\ell(m),
\qquad
\beta_\ell(s)=1_{s\in I_\ell\ \mathrm{prime}},
\]
with
\[
S=Y_\ell\in[y,z],\qquad S=x^{\nu},\quad o(1)\le\nu\le1/100.
\]
The long coefficient is divisor-bounded (with fixed-order divisor bounds) after the ordinary finite Buchstab/inclusion conditions.

The number of fine cells is only `O((log x)^(B+1))`, so any fixed power saving in each analytic cell absorbs the partition count.

## 5. Exact remaining analytic lemma

It remains to prove the following source-level statement.

> **Medium-prime arithmetic-modulus lemma (MP-AM).**  Uniformly for every fine cell above, with short prime length `S=x^nu`, `o(1)<=nu<=1/100`, and Goldbach-sized reflected residue, the balanced-semiprime arithmetic-modulus discrepancy occurring in the Route021/ABL Section-4 geometry has a fixed power saving after the exact Poisson/Cauchy normalization.

The exponent audit is favorable:

- classical Bettin--Chandee, retaining the Poisson frequency `h`, has corrected final threshold `nu<1/72`;
- Wright's August-2026 partially-fixed-denominator raw theorem, inserted back into the large-residue ABL geometry, has corrected final threshold `nu<1/76`;
- `1/100` lies strictly below both thresholds.

What remains is **not exponent geometry** but theorem-hypothesis bookkeeping: exact coefficient separability, gcd restrictions, diagonal `s_1=s_2`, smooth weights, auxiliary ABL variables, and uniformity through the fine interval endpoints.  Wright's packaged AP theorem cannot be substituted because it restricts the residue to `|a|<=X/12`; the Goldbach application needs the raw theorem inside ABL's large-shift architecture.  Classical Bettin--Chandee is preferable for an unconditional published route if its complete source hypotheses survive the mapping.

## 6. Consequence if MP-AM is verified

Combining `(E-gap)`, the repeated-fine-cell bound, and MP-AM would remove the entire fixed `j=5` balanced-semiprime direct-theorem-interface obstruction of Route025:
\[
\boxed{
\text{Route025 hostile cell}
=
\text{medium-prime analytic cells}
+
\text{absolutely negligible gap-sifted cells}.
}
\]

This would **not** prove Goldbach: all other Heath--Brown/parity cells, cross-`j` bookkeeping, and the global Route006 signed high-divisor aggregate would still have to be covered.


## 7. Bounded arithmetic modulus weights through the centered dispersion

The next source audit removes a structural concern that was not settled by the exponent calculation alone.  Let
\[
\lambda_q\in\mathbb C,\qquad |\lambda_q|\le1,
\]
be an arithmetic modulus weight (in the intended application, supported on a localized balanced-semiprime family).  After Cauchy the modulus pair carries
\[
\lambda_{q_1}\overline{\lambda_{q_2}}.
\]
Drappeau's original dispersion proof shows that this bounded pair weight is compatible with all three centered pieces.

### 7.1 `S_2` and `S_3`

Both terms are pairwise sums with the same factor `gamma(q_1)gamma(q_2)`.  Their Poisson zero frequencies are `X_2` and `X_3`.  Character orthogonality gives
\[
\boxed{X_2(q_1,q_2)=X_3(q_1,q_2)}
\]
at the pair level before summing over the moduli.  Multiplying both by `lambda_{q_1} overline{lambda_{q_2}}` therefore preserves the identity exactly.  The nonzero-frequency errors in the published proof are already estimated after absolute values; inserting `|lambda|<=1` cannot enlarge them.

### 7.2 `S_1` zero frequency and `X_1-X_3`

Drappeau writes
\[
X_1-X_3=
\sum_{q_1,q_2}
\frac{\gamma(q_1)\gamma(q_2)}{[q_1,q_2]}
\sum_{n_1,n_2}\overline{\beta_{n_1}}\beta_{n_2}
\,u_R(n_1\overline{n_2};(q_1,q_2)).
\]
After Möbius inversion and conductor expansion, the modulus variables enter an absolute reciprocal sum
\[
\sum_{\substack{q_1,q_2\asymp Q\\rd_j\mid q_j}}\frac1{q_1q_2}
\ll \frac1{r^2d_1d_2}.
\]
Hence any bounded factors `lambda_{q_1}overline{lambda_{q_2}}` may simply be discarded in absolute value.  The same multiplicative-large-sieve argument gives
\[
\boxed{
X_1-X_3\ll (\log x)^{O(1)}(N+N^2R^{-2})
}
\]
with the arithmetic modulus weight present.  Thus the zero-frequency/main-term cancellation is stable under arbitrary bounded modulus weights.

### 7.3 Short-copy diagonal

After extracting `q_0=(q_1,q_2)` and `n_0=(n_1,n_2)`, the remaining short copies satisfy `(n_1,n_2)=1`.  In the relevant range the short support is `N>=x^eta>1` (in Route032, even `N>=exp((log x)^(1/10))`).  Therefore the equality `n_1=n_2` would force `n_1=n_2=1`, outside the support.  The dangerous short-copy diagonal is consequently absent from the nonzero-frequency Kloosterman form.

These three points imply that the only genuinely new analytic work caused by the semiprime modulus restriction is the **nonzero `S_1` frequency with bounded denominator coefficients**; the centered zero frequencies themselves do not obstruct the weight.

## 8. Low-conductor remainder after medium-prime extraction

The ABL/Drappeau `u_R` form controls only characters of conductor `>R`.  The full progression discrepancy also contains nonprincipal characters of conductor `<=R`, so MP-AM is not complete until these are treated.

This is exactly where the extracted medium prime is useful.  On a fine cell
\[
s\in I_\ell=[S,(1+\Delta)S),\qquad S\ge y=\exp((\log x)^{1/10}),
\]
with `Delta=log^-20 x`, the prime coefficient
\[
\beta_\ell(s)=1_{s\in I_\ell\ \mathrm{prime}}
\]
is Siegel--Walfisz uniformly for every polylogarithmic conductor.  Indeed the usual fixed-modulus Siegel--Walfisz theorem at the two endpoints gives an error
\[
O\big(S\exp(-c\sqrt{\log S})\big),
\]
and
\[
\exp(-c\sqrt{\log S})
\le \exp(-c(\log x)^{1/20})
=o((\log x)^{-B})
\]
for every fixed `B`.  This is far smaller than the fine-cell width `Delta S=S/log^20 x`.

Thus, after factoring the separable convolution, every nonprincipal primitive character of conductor `<=R=(log x)^B` gains arbitrary logarithmic saving from the short-prime factor while the long factor may be bounded trivially by a fixed divisor-function moment.  Summing induced low-conductor characters over `q~Q` with the factor `1/phi(q)` costs only polylogarithmic factors per primitive conductor together with the standard reciprocal-modulus sum.  Consequently the low-conductor portion is expected to be `O_A(x/log^A x)` for arbitrary fixed `A`.

**Status warning.**  The previous paragraph gives the correct mechanism, but the exact induced-character multiplicity with the arithmetic semiprime weight and the product-support smoothing must still be written out before this low-conductor statement is promoted to a proved lemma.  In particular MP-AM remains open until both this bookkeeping and the weighted nonzero-frequency Bettin--Chandee map are completed.

## 9. Rejected shortcut

A tempting shortcut was to say that the balanced-semiprime subset is dominated by ABL's full-modulus theorem.  This is false: ABL Type-II/PrimeAp estimates a **signed sum over moduli** (or a high-conductor `u_R` sum), not an `L^1` sum of absolute progression discrepancies.  A subset cannot be discarded from such a signed estimate.  The arithmetic modulus weight is genuinely necessary.


## 10. Rough semiprime moduli eliminate the low-conductor remainder exactly

The previous low-conductor discussion can be sharpened drastically on the actual balanced-semiprime support.  Suppose the modulus weight is supported on squarefree
\[
q=pr,
\qquad p,r\ge x^{1/4-\rho}
\]
for some fixed sufficiently small `rho>0`.  Choose
\[
R=x^{\rho_0},\qquad 0<\rho_0<1/4-\rho.
\]
Every Dirichlet character modulo `q` is induced from conductor `1`, `p`, `r`, or `pr`.  Hence every nonprincipal character has conductor `>R`.  Therefore, **pointwise on the weighted modulus support**, Drappeau's high-conductor projector is exactly the full centered progression kernel:
\[
\boxed{u_R(n;q)=u_1(n;q).}
\tag{rough-conductor}
\]
There is no nonprincipal low-conductor remainder to estimate.  This removes a whole layer of induced-character bookkeeping from MP-AM.

## 11. A support-adapted gcd cutoff

On one medium-prime fine cell the short variable has size
\[
S\in[y,z],\qquad y=\exp((\log x)^{1/10}),\quad z=x^{1/100}.
\]
After the dispersion Cauchy step there are two short prime copies `s_1,s_2` and two weighted modulus copies.  Let
\[
K=S^{1/2}.
\]

Because the short variables are prime, their gcd is either `1` or their common prime.  Thus the genuine diagonal `s_1=s_2` has gcd `~S>K` and is assigned to the large-gcd tail.  Likewise, two distinct balanced-semiprime moduli can have a nontrivial common divisor only by sharing one of their large prime factors, so any nontrivial modulus gcd is at least `x^(1/4-rho)>>K`.  Consequently the small-gcd main region satisfies exactly
\[
\boxed{n_0=(s_1,s_2)=1,\qquad q_0=(q^{(1)},q^{(2)})=1.}
\tag{small-gcd}
\]

The generic dispersion large-gcd bound has variance scale `<< MN^2/K` (up to divisor/log factors).  Here `M~x/S`, `N~S`, so this is `xS/K=xS^(1/2)`.  Relative to the natural variance scale `MN^2=xS` it gains `K^{-1}=S^{-1/2}`.  After Cauchy this gives a gain at least `S^{-1/4}`, i.e.
\[
\exp(-c(\log x)^{1/10}),
\]
which beats every logarithmic loss.  Hence the short diagonal and shared-modulus-prime configurations are harmless even though `S` may be sub-power in `x`.

This cutoff is tailored to the sub-power lower endpoint and avoids incorrectly applying a fixed `x^delta` gcd cutoff when `S<x^delta`.

## 12. Candidate simplification: keep `(q,a_1)=1` inside the modulus coefficient

ABL Möbius-inverts `(q_1q_2,a_1)=1`, creating small factors `delta_1,delta_2|a_1`, because its original theorem has an unweighted modulus sum.  In the desired weighted proposition one may instead define
\[
\lambda_q=\mathbf 1_{\text{balanced semiprime box}}\mathbf 1_{(q,a_1a_2)=1}\,\omega_q,
\qquad |\omega_q|\le1,
\]
and carry `lambda_q` as part of the arbitrary modulus coefficient from the start.  Cauchy then produces the pair weight
\[
\lambda_{q^{(1)}}\overline{\lambda_{q^{(2)}}},
\]
so the coprimality with `a_1a_2` is already enforced and no Möbius expansion is algebraically necessary.

This simplification is **not yet promoted** until every ABL use of the removed Möbius factors has been checked.  If valid, then on the support-adapted small-gcd region one has simultaneously
\[
q_0=n_0=1,
\]
and there are no `delta_1,delta_2`.  The large-residue ABL Poisson phase simplifies dramatically.  The first rational term is flat with only the harmless factor `(1+|a_1|/x)`.  The second ABL phase that is constant modulo a small denominator becomes trivial.  The remaining oscillatory phase for fixed distinct short primes is of Bettin--Chandee type:
\[
e\!\left(a_1h(s_1-s_2)\frac{\overline{s_2q_1}}{s_1q_2}\right).
\]
Taking BC variables
\[
a=h,\quad m=s_2q_1,\quad n=s_1q_2,\quad \vartheta=a_1(s_1-s_2),
\]
one has `(m,n)=1` in the small-gcd region and the large-shift factor
\[
1+\frac{|\vartheta|A}{MN}=x^{o(1)}.
\]
The arbitrary BC denominator coefficients can absorb the bounded arithmetic weights in `q_1,q_2`.

At the concrete upper endpoint `S=x^(1/100)`, the worse BC geometric exponent is
\[
\frac{39}{40}+\frac95\frac1{100}=0.993,
\]
leaving an inner fixed power margin `7/1000`.  Thus there is ample room for polylogarithmic fine-cell costs and sub-power gcd tails, provided the coefficient-separation step survives the full source audit.

A remaining technical coupling is the smooth factor `alpha(xi q_1q_2)` arising after Fourier inversion.  Since it is smooth on a dyadic product box, Mellin inversion separates it as a rapidly convergent integral of factors `q_1^{it}q_2^{it}`; these unit-modulus factors can be absorbed into the two BC coefficient sequences.  This costs only a rapidly decaying integral / polylogarithmic derivatives, not a power of `x`.
