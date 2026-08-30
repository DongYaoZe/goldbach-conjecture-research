# G93 TRACE — maximal excisable composite survivor audit

Date: 2026-08-29
Durable child: `goldbach-g93-260829`
Logical session: `s_97dec7f73745b918d43ab3f3`
Run: `r_510af66536ef97fc48e34b52`

Scope discipline: only `outputs/G93` is written by this child. No Lean/lake command is used. No push is performed.

## 0. Task and protocol

Read in full:

- `00_RESEARCH_PROTOCOL.md`
- `tasks/G93.md`
- Routes 031–040
- Routes 051–056
- completed G57–G81 `RESULT.md` files, with selected critical `TRACE.md` files inspected directly.

Audit-completeness caveat: `outputs/G64` and `outputs/G66` have no `RESULT.md`/`TRACE.md`; `outputs/G68` has only intermediate audit scripts/text files and no final result/trace. I treated those children as incomplete rather than imputing conclusions to them. Their task packets/intermediate context were inspected where relevant.

Critical child traces read directly include G57, G60, G61 and the factor-scale / averaging portions of G78, G79, G80. The self-contained completed results G57–G63, G65, G67, G69–G81 were read.

## 1. Primary-source checkpoints

Direct local primary/source checks used in this audit:

1. Maynard, *Primes in arithmetic progressions to large moduli III: Uniform residue classes*, local archive `literature/maynard_2006.08250_source.tar`, member `Uniform.tex`.
   - The introduction explicitly says the uniform setup still cannot handle convolutions of four terms each of length `x^(1/4+O(delta))` without extra residue-class structure.
   - The paper's Heath–Brown decomposition is a convolutional decomposition of the prime-side summation variable. It is not a statement about the raw factorization of the complement `m=N-n`.
2. Lichtman, local archive `literature/lichtman_2309.08522_source.tar`, member `primesAPGold2.tex`.
   - The source defines `z0=x^(1/(loglog x)^3)` and carries rough-support conditions through its HB/dispersion reductions.
   - Again these factors belong to the decomposed prime-side variable, not to the complement factorization.
3. Huang–Li primary TeX at `outputs/G35/hl_v2_src/Huang-Li_CANT_2019_updated.tex`.
   - The initial-sum lemma requires `log N << log R` and gives the singular-series and zero initial sums with `exp(-c sqrt(log R))` error.
   - This supports the already-audited global root-block mean removal, but does not give factor-restricted means for arbitrary excised cells.
4. Standard two-linear-form Selberg/Brun sieve input as audited against Vaughan's Selberg-sieve notes in G57: for `t` and `N-At`, the generic local dimension is two; when `(A,N)=1`, the local factor is the usual Goldbach/twin-prime product with the `A,N` correction, at most a polylogarithmic (`O(loglog N)`) loss in the uses below.

## 2. Exact Route056 algebra rechecked

For every integer `m>1`,

\[
-\sum_{d\mid m}\mu(d)\log d=\Lambda(m).
\]

For squarefree composite `m`, the right side is zero. With

\[
W_{\rm low}(m)=-\sum_{d\mid m,\ d\le\alpha}\mu(d)\log d,
\qquad
W_{\rm high}(m)=-\sum_{d\mid m,\ d>\alpha}\mu(d)\log d,
\]

we therefore have the exact pointwise identity

\[
W_{\rm low}(m)+W_{\rm high}(m)=0.
\]

Multiplication by the common nonnegative reflected weight `Lambda(N-m)` preserves this identity. Thus Route056's sector-excision identity is algebraically valid for **any set of raw squarefree composite complements** `B_N`.

The only nontrivial issue is price: deleting `B_N` from the low side is safe for the global Route008 reserve only if its positive low-side mass is `o(N/log N)` uniformly in `N`.

## 3. Global budget rechecked

Route008 gives the unconditional project baseline

\[
\mathfrak S(N)(1-\mathcal A(N))N\gg N/\log N.
\]

The primorial-like extremizer shows this logarithmic order is sharp for that baseline mechanism. Hence an excision price merely `O(N/log N)` is **not** harmless: it can consume the whole guaranteed reserve. G93 therefore needs a genuine little-o against `N/log N`, not just a finite constant upper bound of that order.

## 4. A useful fixed-cell price ledger

Consider a raw complement sector in one fixed multiplicative factor cell

\[
m=p_1\cdots p_r,
\]

with `r>=3` fixed, all displayed factors prime and the reflected `N-m` required to be prime/proper-prime for the dominant part. Suppose `|W_low(m)|<<log N`.

Fix `r-1` complement primes and use a dimension-two upper sieve on the last prime `t` and `N-At`. The last pair contributes two prime-density logarithms; the outer `r-1` primes contribute `r-1` logarithms. Restoring `Lambda(N-m)` and `W_low` costs at most two logarithms. Thus one fixed factor cell has the schematic upper scale

\[
\boxed{S_{1,B}(\text{cell})\ll
N(\log\log N)^C/(\log N)^{r-1}.}
\tag{4.1}
\]

For `r=3` this is `N/log^2 N` up to iterated logs, safely `o(N/log N)`. For `r=4` it is `N/log^3 N`, even safer.

But (4.1) is only a cell bound. If the sector contains `M_r(N)` independent factor-scale cells, absolute aggregation gives roughly

\[
N(\log\log N)^C M_r(N)/(\log N)^{r-1}.
\tag{4.2}
\]

Therefore a sufficient safe condition is

\[
M_r(N)=o\!\left((\log N)^{r-2}/(\log\log N)^C\right).
\tag{4.3}
\]

The critical scale is `M_r(N)~(log N)^(r-2)`. This is exactly where fixed-cell prime-density savings are spent by factor-scale volume.

## 5. Literal narrow quarter Omega=3 core: safely excisable

Take a genuinely narrow Route056 core with

\[
p_1,p_2=N^{1/4}(\log N)^{O(1)},
\qquad p_3=N^{1/2}(\log N)^{O(1)},
\]

and `p1p2>alpha`, `p3>alpha`. The low divisors are `1,p1,p2`, so

\[
W_{\rm low}(m)=\log(p_1p_2)>0.
\]

The three prime scales occupy only `O_L((loglog N)^3)` ordinary dyadic cells. Applying (4.1) with `r=3`, or directly the same two-linear-form sieve used in G78/G79, gives

\[
S_{1,B_3^{\rm narrow}}
\ll_L N(\log\log N)^C/\log^2N
=o(N/\log N).
\]

Thus a **polylogarithmically narrow** quarter-quarter-half raw complement core is safely excisable.

Important notation warning: the bare phrase `N^(1/4+o(1))` is not by itself quantitative enough. If the exponent window shrinks too slowly, the number of factor-scale cells can be much larger than a power of `loglog N`. The safe statement is a quantitative shrinking window such as the polylogarithmic shell above, or any window satisfying an analogue of (4.3).

## 6. First dense sector: scale-integrated canonical/root Omega=3

The full current root-semiprime factor split is broader. G79 computed the Wu/canonical lower exponent

\[
g=1/2-3/11.49=0.238903394\ldots
\]

and the ordered internal semiprime-scale integral

\[
J_0=\int_g^{1/4}\frac{dt}{t(1/2-t)}>0.
\]

Equivalently, there are `Theta(log N)` ordinary dyadic internal `p1` scales across a fixed exponent interval. This already predicts that summing the fixed-cell `N/log^2N` price reaches `N/log N`.

I made this obstruction unconditional by a varying-target PNT construction, avoiding any fixed-target prime-pair lower bound.

### 6.1 Construction

Let `X->infinity`. Choose primes satisfying

\[
X^{0.240}\le p_1\le X^{0.245},
\]

\[
0.40\sqrt X\le p_1p_2\le0.41\sqrt X,
\]

\[
0.45\sqrt X\le p_3\le0.46\sqrt X,
\]

and choose a prime

\[
X\le q\le1.01X.
\]

Set

\[
m=p_1p_2p_3,\qquad N=m+q.
\]

Then

\[
0.18X\le m\le0.1886X,
\qquad
1.18X\le N\le1.1986X.
\]

For large `X`, all four selected primes are odd, so `N` is even. The `p1` range is inside the Wu/canonical interval because `0.240>g` and `0.245<1/4`. The induced `p2` exponent lies in `[0.255,0.260]`, so `p1<p2<p3`. The selected ranges are disjoint, hence factorization multiplicity is one.

Since

\[
\alpha(N)=\sqrt N/(\log N)^L=o(\sqrt X),
\]

we have `p1,p2<alpha` but `p1p2>alpha` and `p3>alpha` for large `X`. Every divisor involving `p3` is also high. Thus the only low divisors with nonzero logarithm are `p1,p2`, and

\[
\boxed{W_{\rm low}(m)=\log(p_1p_2)=(1/2+o(1))\log X>0.}
\tag{6.1}
\]

Also `q>m`, hence `(m,N)=(m,q)=1` and the reflected von Mangoldt weight is the proper prime weight `Lambda(q)=log q`.

### 6.2 Counting the complement pairs

For a fixed admissible `p1`, the allowed `p2` interval has length `0.01 sqrt(X)/p1` and lies at size `X^(0.255+O(.005))`. PNT in fixed-ratio intervals gives

\[
\#\{p_2:0.40\sqrt X/p_1\le p_2\le0.41\sqrt X/p_1\}
\gg \frac{\sqrt X}{p_1\log X}.
\]

PNT/Mertens over `p1 in [X^.240,X^.245]` gives

\[
\sum_{X^{.240}\le p_1\le X^{.245}}\frac1{p_1}
\to\log(0.245/0.240)>0.
\]

Therefore

\[
\#\{(p_1,p_2)\}\gg\frac{\sqrt X}{\log X}.
\tag{6.2}
\]

Similarly

\[
\#\{p_3\in[.45\sqrt X,.46\sqrt X]\}
\gg\frac{\sqrt X}{\log X}.
\]

Hence the selected raw `Omega=3` complements satisfy

\[
\#\{m\}\gg X/\log^2X.
\tag{6.3}
\]

### 6.3 Average the low-side price over targets

By PNT in `[X,1.01X]`,

\[
\sum_{X\le q\le1.01X\atop q\ prime}\log q\asymp X.
\]

Each tuple contributes `W_low(m) log q` to `S1^B(N)` for its even target `N=m+q`. Summing over all even `N` in `[1.18X,1.1986X]` and using (6.1)–(6.3),

\[
\sum_N S_{1,B_3^{\rm broad}}(N)
\gg
\frac{X}{\log^2X}\,(\log X)\,X
=\frac{X^2}{\log X}.
\tag{6.4}
\]

There are only `O(X)` even targets in the interval. Therefore some even `N` satisfies

\[
\boxed{S_{1,B_3^{\rm broad}}(N)\gg N/\log N.}
\tag{6.5}
\]

Taking disjoint dyadic `X` gives infinitely many such even targets.

This proves that a uniform estimate

\[
S_{1,B_3^{\rm broad}}(N)=o(N/\log N)
\]

is false. No conjectural prime-pair lower bound is used; the target varies and is defined from independent primes.

### 6.4 Interpretation

This is the **first dense sector requested by G93**. The obstruction appears already at raw `Omega=3`, once the whole fixed-exponent root-semiprime factor split is excised. Route056's narrow polylog quarter core is cheap, but extending it across the full internal `p1` scale consumes a main-scale fraction of the global Route008 reserve.

This exactly resolves Route056 audit question 2: the factor-box loss can be a full power of `log N`, not merely `(loglog N)^O(1)`.

## 7. Raw Omega=4: narrow core safe, broad all-gap root-pair sector main-scale

### 7.1 Narrow canonical quarter core

For a raw squarefree complement with four quarter-shell prime factors in polylogarithmic windows, `|W_low(m)|<<log N`. A fixed factor cell has price `N/log^3N` by (4.1), and only `(loglog N)^O(1)` cells occur. Hence

\[
S_{1,B_4^{\rm quarter}}
\ll N(\log\log N)^C/\log^3N
=o(N/\log N).
\]

This is compatible with Route035/G57, which independently shows the corresponding canonical physical `Omega=4` high sector is already much smaller than the dyadic endpoint.

### 7.2 Broad F4-shaped **raw-complement analogue**

A second PNT construction shows that one cannot promote the narrow conclusion to all noncanonical raw `Omega=4` root sectors.

Choose

\[
X^{.170}\le p_1\le X^{.175},
\qquad
X^{.185}\le p_2\le X^{.190},
\]

then choose primes `p4,p3` by

\[
.40\sqrt X\le p_1p_4\le.41\sqrt X,
\qquad
.40\sqrt X\le p_2p_3\le.41\sqrt X.
\]

Thus

\[
p_3=X^{.310\text{--}.315},
\qquad
p_4=X^{.325\text{--}.330},
\]

and `p1<p2<p3<p4`. Let `q in [X,1.01X]` be prime and set

\[
m=p_1p_2p_3p_4,\qquad N=m+q.
\]

Then

\[
.16X\le m\le.1681X,
\qquad
1.16X\le N\le1.1781X.
\]

All four complement primes exceed `X^.17`, hence lie above Route032/037's medium-prime cutoff `z=x^.01`; this is an all-gap raw-prime sector.

The low/high divisor geometry is stable with fixed power margins. Low are the four single primes and exactly the pairs `p1p2` and `p1p3`; the root pairs `p1p4,p2p3` exceed `alpha`, and every larger listed pair/triple is high. Therefore

\[
\begin{aligned}
W_{\rm low}(m)
&=(\log p_1+\log p_2+\log p_3+\log p_4)
-\log(p_1p_2)-\log(p_1p_3)\\
&=\boxed{\log(p_4/p_1)}\\
&\ge(0.15+o(1))\log X>0.
\end{aligned}
\tag{7.1}
\]

Each root-pair family `(p1,p4)` and `(p2,p3)` has `>>sqrt(X)/log X` choices by the same reciprocal-prime/PNT argument as (6.2). Consequently

\[
\#\{m\}\gg X/\log^2X.
\]

Averaging over the independent prime `q` again gives

\[
\boxed{S_{1,B_4^{\rm broad}}(N)\gg N/\log N}
\]

for infinitely many even `N`.

Thus a broad raw `Omega=4` all-gap root-pair sector can also be too expensive to excise. This is the raw-complement manifestation of the factor-scale aggregation warning found independently in G60/G72/G73.

## 8. Critical distinction: raw complement Omega versus HB F4

This distinction is mandatory.

- Route056 excision is indexed by the actual complement `m=N-n` and uses the exact divisor identity in `m`.
- The Route039/040/051 `F4` object is a four-effective-factor **Heath–Brown convolution layer on the prime-side summation variable**. Its factors are decomposition variables of the HB identity.
- Therefore `F4` does **not** imply `Omega(m)=4`, and a raw `Omega(m)=4` excision does not delete the generic F4 term.
- Conversely, one cannot define `B` by the HB artificial factors and invoke `W_low(m)+W_high(m)=0`; the excision identity has no such factor labels.

Maynard's primary text directly confirms that the difficult four-factor convolution is a HB/prime-distribution decomposition issue. G61 independently showed that its stable four-effective-factor layer contains a relative-open nonquarter region, including shapes near `(0.18,0.18,0.32,0.32)`. Route035 only handles a much narrower **raw complement** `Omega=4` quarter-shell sector.

The G93 raw `Omega=4` construction above is deliberately called an **analogue** of the F4 geometry, not an identification with it.

## 9. Higher fixed raw Omega sectors

No blanket statement of the form “fixed `Omega>=4` is cheaply excisable” follows from prime density alone.

The correct quantity is factor-scale dimension. For a raw `Omega=r` microcell, (4.1) gives `N/log^(r-1)` up to local/iterated-log factors. If a candidate sector requires `s` independent logarithmic factor-scale dimensions, aggregate price behaves schematically like

\[
\frac{N}{(\log N)^{r-1-s}}.
\tag{9.1}
\]

Thus:

- `s<r-2`: safely below `N/log N` (with ordinary fixed polylog losses);
- `s=r-2`: critical `N/log N` price;
- `s>r-2`: potentially larger and certainly not dismissible by this ledger.

The raw `Omega=3` broad root sector has `(r,s)=(3,1)` and is critical. The broad root-paired raw `Omega=4` example has `(4,2)` and is critical. Higher fixed `Omega` can likewise be critical if the surviving geometric constraints leave enough scale freedom.

Therefore the maximal excisable set cannot be characterized by `Omega` alone. It must be characterized by a proved low-side price estimate after **all factor-scale aggregation**.

## 10. Relation to G80

G80's varying-target construction proves that the isolated low-complement canonical `Omega=3` remainder reaches `N/log^2N` for infinitely many even targets in a fixed-ratio quarter-quarter-half box. That is fully compatible with Route056's observation that such a fixed box is still cheap against the larger global `N/log N` reserve.

G93 adds one more independent scale integration. The allowed root semiprime `p1p2` is integrated across a fixed exponent interval, giving `Theta(log N)` factor-scale volume. This promotes the same basic positive physical mechanism from `N/log^2N` to the critical `N/log N` excision price.

## 11. Hostile conclusion reached

Route056's algebra is sound, but its ambitious extension fails.

1. **Safely excisable:** quantitatively narrow raw composite cells whose total factor-scale multiplicity is small enough for (4.3), including the polylogarithmic quarter `Omega=3` core and canonical quarter `Omega=4` core.
2. **First dense non-excisable-by-price sector:** the scale-integrated raw canonical/root `Omega=3` semiprime-times-prime family. Its positive low-side price is `Omega(N/log N)` on infinitely many even targets.
3. **Also dense:** a broad raw `Omega=4` all-gap/root-pair family has the same main-scale price.
4. **Not a legal excision label:** the generic HB F4 artificial factorization. It is not the complement factorization.
5. Hence one cannot excise all present composite root-endpoint survivors while preserving the Route008 positivity reserve and then declare that only prime/prime-power complements remain.

Goldbach remains open. The next viable use of Route056 is selective: excise only cells with an independently proved aggregate `o(N/log N)` price, then retain/couple the scale-integrated composite sectors in a signed or counterexample-specific argument.

## 12. Reproducibility notes

A dependency-free inline Python arithmetic check (no file written) verified the exponent windows used above:

- broad `Omega=3`: induced `p2` exponent `[.255,.260]`, `m/X in [.18,.1886]`, `N/X in [1.18,1.1986]`, and positive harmonic scale constant `log(.245/.240)`;
- broad `Omega=4`: induced `p3` exponent `[.31,.315]`, `p4` exponent `[.325,.33]`, low pairs `p1p2,p1p3` stay below exponent `.5`, root pairs `p1p4,p2p3` are high, and `W_low/log X >= .15+o(1)`.

These checks only guard bookkeeping. The asymptotic lower bounds use PNT/Mertens as written above.

Final hash/completion record will be appended after `RESULT.md` is written and hashed.

## 13. Final hash record

`RESULT.md` SHA-256:

`c5a69d63704de6dd7733850f8a2cd9f33cb14d9b44d9f998509bef79506b1d5c`

Durable completion reference:

`outputs/G93/RESULT.md#sha256=c5a69d63704de6dd7733850f8a2cd9f33cb14d9b44d9f998509bef79506b1d5c`
