# G268 RESULT — Circle method attack B

## Verdict

**Negative certificate (norm-only circle method).**

For the current Route085/Route116 obstruction, a standard circle-method split followed by any separated black-box use of the available/benchmark `L^2`, `L^4`, or logarithmically saved `L^infty` bounds does **not** reach the required pointwise scale
\[
o(N/\log N)
\]
for every fixed even target `N`.

The sharpest of the tested black-box choices is ordinary `L^2 x L^2` Cauchy. On Route116 it is still above the target by at least a growing logarithmic factor (benchmark deficit `L^{3/2}` with `L=log N`); on the Route085 centered minor it exposes the binary `S_Lambda^2` term and is at the benchmark scale `N L`, a factor `L^2` above `N/L`. Moving toward `L^4` or `L^infty` does not help: with length-`N` sums, the higher norm itself costs a positive power of `N`, while Davenport/Vaughan-type improvements supply only arbitrary **fixed logarithmic** savings.

Opening `Lambda=mu*log` before Cauchy can create an internal average over a factor variable, but then the missing input is a uniform fixed-target two-linear-form Möbius correlation. Ordinary `q`/`k` localization isolates the Route121 `q=1`, `k=2` fixed-target two-Möbius slice. Thus the circle method does not remove the current obstruction; it either reproduces the binary Goldbach minor or asks for a Chowla-strength fixed-target theorem.

This is a certificate against the tested **separated norm architecture**, not a theorem that no future circle-method argument can work. A successful circle argument would need a genuinely mixed estimate that uses the arithmetic coupling before absolute values/Hölder.

---

## Averaging source

### Direct circle split: none

Let
\[
S_\Lambda(\alpha)=\sum_{n<N}\Lambda(n)e(n\alpha),\qquad
S_{\nu_R}(\alpha)=\sum_{n<N}\nu_R(n)e(n\alpha),
\]
with
\[
R=\exp((\log\log(3N))^3),\qquad
\nu_R(n)=\mu(n)1_{s_R(n)\le R}.
\]
Route116 leaves exactly
\[
\boxed{
\mathcal P_R(N)=\int_0^1S_\Lambda(\alpha)S_{\nu_R}(\alpha)e(-N\alpha)\,d\alpha.
}
\tag{1}
\]
Splitting `[0,1]` into major/minor arcs does not average the target. The integral extracts the **single Fourier coefficient at the already fixed `N`**.

Likewise Route085 gives the centered minor
\[
\boxed{
\mathcal R_{\rm cent,\mathfrak m}(N)
=
\int_{\mathfrak m}S_\Lambda(\alpha)
\bigl(S_\Lambda(\alpha)+\mathfrak S(N)S_\mu(\alpha)\bigr)
e(-N\alpha)\,d\alpha.
}
\tag{2}
\]
Again there is no target family.

### Cauchy after opening `Lambda`: an internal variable appears, but not a target average

For the Route121/111 `q=1` hard core, dyadic pieces have the form
\[
T_{D,K}(N)
=
\sum_{d\asymp D}\mu(d)
\sum_{k\asymp K}(\log k)\mu(N-dk),
\qquad DK\lesssim N.
\tag{3}
\]
Cauchy in `d` creates the genuine average
\[
\sum_{d\asymp D}
\mu(N-dk_1)\mu(N-dk_2),
\tag{4}
\]
but `N` remains a fixed common intercept and `k_1,k_2` may grow with `N`. Thus fixed `N` is not cured; the required theorem is a uniform two-linear-form Möbius correlation at that fixed intercept.

Cauchy in `k` produces a still harder four-Möbius correlation. Averaging over `N` itself would genuinely remove the fixed-target obstruction, but then one has at best an almost-all-target statement unless a separate exceptional-set elimination theorem is supplied.

---

## Fixed-N audit

### Route116

A major/minor decomposition of (1) can at most move the selector face onto the minor arcs. Even granting, as a stress test, an arbitrary-fixed-log uniform bound of Davenport shape
\[
\|S_{\nu_R}\|_\infty\ll_A N L^{-A}
\tag{5}
\]
and standard polylogarithmic major arcs of total measure `L^{O(1)}/N`, the major contribution is arbitrary-log negligible after taking `A` large. This is favorable to the circle method.

The remaining object is nevertheless the fixed coefficient
\[
\int_{\mathfrak m}S_\Lambda S_{\nu_R}e(-N\alpha),
\tag{6}
\]
and separated norms do not reach `o(N/L)` (ledger below).

### Route085

Equation (2) contains the ordinary binary Goldbach minor `S_Lambda^2` literally. If one separates the two terms, the first is exactly the unresolved binary minor. If one keeps them coupled but applies Cauchy/Minkowski, then
\[
\|S_\Lambda+\mathfrak S(N)S_\mu\|_2
\le
\|S_\Lambda\|_2+|\mathfrak S(N)|\|S_\mu\|_2,
\tag{7}
\]
which remains on the prime-weight `L^2` scale. Thus norm coupling does not exploit the sign interaction that Route085 says must be preserved.

### Localized `q=1,k=2` diagnostic

Route121 proves that ordinary smooth/dyadic `q` localization can isolate the `q=1` atom. If a prospective theorem is also stable under `k` localization, it includes the fixed `k=2` slice
\[
\boxed{
-(\log2)
\sum_{N^{1/2}L^{-B}<d<N/2}
\mu(d)\mu(N/2-d)
1_{N/2-d\ {\rm odd}}.
}
\tag{8}
\]
This is already a fixed-target additive two-Möbius correlation. A circle representation has two length-`N` Möbius-type factors; Cauchy gives `O(N)`, still a factor `L` above `N/L`. Any localization-stable circle theorem that claims substantially more has therefore imported a fixed-target Chowla-strength input.

---

## Quantitative ledger

Put
\[
L=\log N,\qquad \ell=\log\log(3N),\qquad
R=e^{\ell^3}.
\]
Route118's selector correction is confined, up to arbitrary-log error, to
\[
q=1\quad\text{or}\quad R<q\le Q_A,
\qquad Q_A=\exp(O_A(\ell^4))=N^{o(1)}.
\tag{9}
\]
The hard `q=1` Type-I collar begins at
\[
Q_{\rm BV}=N^{1/2}L^{-B}.
\tag{10}
\]
The target throughout is
\[
\boxed{o(N/L).}
\tag{11}
\]

### Exact `L^2` identities

Define
\[
V_\Lambda:=\sum_{n<N}\Lambda(n)^2.
\]
Parseval gives exactly
\[
\|S_\Lambda\|_2^2=V_\Lambda,
\qquad
\|S_\mu\|_2^2=\sum_{n<N}\mu(n)^2\le N,
\qquad
\|S_{\nu_R}\|_2^2\le N.
\tag{12}
\]
For numerical comparison below, substitute the standard favorable prime-weight scale
\[
V_\Lambda\asymp N L.
\tag{13}
\]
The negative certificate only becomes stronger if one uses a cruder larger bound.

### Direct Cauchy

For Route116,
\[
|\mathcal P_{R,\mathfrak m}(N)|
\le
\|S_\Lambda\|_2\|S_{\nu_R}\|_2
\le
\sqrt{V_\Lambda N}.
\tag{14}
\]
At (13),
\[
\sqrt{V_\Lambda N}\asymp N L^{1/2}.
\]
Relative to `N/L`, the deficit is
\[
\boxed{L^{3/2}.}
\tag{15}
\]

Even if one grants the much more favorable selector-density norm
\[
\|S_{\nu_R}\|_2^2\ll N/\log R,
\tag{16}
\]
Cauchy would only give
\[
N\sqrt{L/\log R},
\]
whose ratio to `N/L` is
\[
\boxed{L^{3/2}/\sqrt{\log R}
=L^{3/2}/\ell^{3/2}\to\infty.}
\tag{17}
\]
So even optimistic support sparsity is insufficient.

For the binary part of Route085,
\[
\left|\int_{\mathfrak m}S_\Lambda(\alpha)^2e(-N\alpha)d\alpha\right|
\le V_\Lambda
\asymp N L,
\tag{18}
\]
a deficit
\[
\boxed{L^2.}
\tag{19}
\]
The prime–Möbius piece is at best
\[
\|S_\Lambda\|_2\|S_\mu\|_2
\ll N L^{1/2},
\tag{20}
\]
up to the harmless parent singular-series factor, and does not cancel (18) under separated absolute values.

For the localized two-Möbius slice (8), Cauchy is
\[
O(N),
\tag{21}
\]
a deficit `L`.

### `L^infty` threshold and power deficit

A sup-on-prime-factor argument gives
\[
|T|\le \|S_\Lambda\|_{\infty,\mathfrak m}\|S_{\nu_R}\|_1
\le \|S_\Lambda\|_{\infty,\mathfrak m}\sqrt N.
\tag{22}
\]
To imply (11), it would need
\[
\boxed{
\|S_\Lambda\|_{\infty,\mathfrak m}
=o(N^{1/2}/L).
}
\tag{23}
\]
A logarithmic minor-arc bound `N L^{-K}` instead gives
\[
N^{3/2}L^{-K},
\tag{24}
\]
whose ratio to `N/L` is
\[
\boxed{N^{1/2}L^{1-K}.}
\tag{25}
\]
For every fixed `K`, the power `N^{1/2}` wins.

Putting the sup on the Möbius/selector factor gives
\[
|T|\le \|S_{\nu_R}\|_\infty\|S_\Lambda\|_1
\le \|S_{\nu_R}\|_\infty\sqrt{V_\Lambda}.
\tag{26}
\]
At (13), closure would require
\[
\boxed{
\|S_{\nu_R}\|_\infty=o(N^{1/2}L^{-3/2}).
}
\tag{27}
\]
A Davenport-shaped `N L^{-K}` bound remains larger by a factor `N^{1/2-o(1)}`.

### General Hölder interpolation: Cauchy is optimal among the tested separated inputs

Let `T=integral_m A B e(-N alpha)`. For `p>=2`, set
\[
\theta=1-2/p,
\qquad p'=p/(p-1)\le2.
\]
Interpolation and monotonicity on the unit circle give
\[
\|A\|_p
\le
\|A\|_2^{1-\theta}\|A\|_\infty^\theta,
\qquad
\|B\|_{p'}\le\|B\|_2.
\]
Hence
\[
\boxed{
|T|
\le
\|A\|_2\|B\|_2
\left(\frac{\|A\|_\infty}{\|A\|_2}\right)^\theta.
}
\tag{28}
\]
For a length-`N` sum with only an arbitrary-fixed-log sup improvement,
\[
\|A\|_\infty/\|A\|_2
\asymp N^{1/2-o(1)}\to\infty.
\tag{29}
\]
Therefore every `theta>0` worsens the available numerical upper bound; the minimum is `theta=0`, namely direct Cauchy. This also excludes a `p(N)->2` loophole inside this input class.

### `L^4` choices

Grant the favorable standard length-`N` benchmark
\[
\|S\|_4\ll N^{3/4}L^C.
\tag{30}
\]
Then:

1. `(4,4/3)` Hölder with only the generic `\|B\|_{4/3}\le\|B\|_2` gives
   \[
   O(N^{5/4}L^C),
   \]
   i.e. at least a
   \[
   \boxed{N^{1/4}/\operatorname{polylog}(N)}
   \]
   power deficit from (11).

2. `(4,4,2)` Hölder with the minor-arc indicator gives
   \[
   \|A\|_4\|B\|_4|\mathfrak m|^{1/2}
   =N^{3/2}\operatorname{polylog}(N)
   \tag{31}
   \]
   because standard minor arcs have measure `1-o(1)`. This has an `N^{1/2}` power deficit.

3. Interpolating arbitrary-fixed-log `L^infty` savings into an `L^4` bound changes only logarithms and cannot cancel the `N^{1/4}` or `N^{1/2}` losses.

Thus the fourth moment is not a hidden rescue for a binary two-factor integral.

### Bilinear/pre-Cauchy ledger

For (3), Cauchy in `d` gives exactly
\[
|T_{D,K}(N)|^2
\le
D\sum_{k_1,k_2\asymp K}
(\log k_1)(\log k_2)
\sum_{d\asymp D}
\mu(N-dk_1)\mu(N-dk_2).
\tag{32}
\]
The diagonal `k_1=k_2` is not the obstruction; a square-root gain would be possible if the off-diagonal sums in (32) had strong uniform cancellation. But that required cancellation is precisely a two-linear-form Möbius theorem with:

- fixed intercept `N`;
- slopes `k_1,k_2` varying up to the dyadic `K` range;
- uniformity as those parameters depend on `N`;
- an unweighted/macroscopic `d` average strong enough after the `D K^2` aggregation.

Route122 records that current common-shift polynomial-Möbius theorems do not provide this fixed-target interface. Therefore (32) is a theorem near-miss, not a proof.

---

## Primary-source ledger

**No external theorem is invoked as a proof input in this negative certificate.**

The argument uses:

- exact parent/project identities from Routes085, 111, 116, 118, 121, 122;
- Parseval, Hölder, Cauchy–Schwarz, norm monotonicity/interpolation;
- the elementary bound `|nu_R|<=1`;
- favorable *stress-test grants* of standard norm shapes such as `V_Lambda ~ N log N`, `L^4 <= N^{3/4} polylog`, or `L^infty <= N/log^K`.

Those benchmark grants are not imported to deduce a positive estimate; the point is that **even granting them**, the separated norm route remains too weak. Consequently no external literature theorem, theorem number, residue-class hypothesis, coefficient condition, or uniformity range is needed for the proved no-go statement itself.

The only literature-facing statement made is negative and inherited structurally from Route122: the internal average (32) would require a fixed-target two-linear-form Möbius theorem outside the currently mapped common-shift interface. G268 does not strengthen that literature claim beyond the parent source map.

Project sources independently read for this audit: `00_RESEARCH_PROTOCOL.md`, Routes082/085/111/116/117/118/120/121/122. G267 was not read.

---

## Reusable statement

### Lemma (two-factor norm barrier at fixed target)

Let `E_N subset T` have measure at most `1`, and let `A_N,B_N` be trigonometric polynomials of length `O(N)`. Suppose a proposed fixed-target estimate for
\[
T_N=\int_{E_N}A_N(\alpha)B_N(\alpha)e(-N\alpha)d\alpha
\]
uses only separated upper bounds for `L^p` norms obtained from:

1. `L^2` coefficient norms;
2. `L^4` bounds of the natural length-`N` scale `N^{3/4} polylog(N)`;
3. `L^infty` bounds that improve the trivial length-`N` scale by arbitrary but fixed powers of `log N`, with no `N^{-delta}` saving;
4. Hölder/Cauchy/interpolation and the measure bound `|E_N|<=1`.

Then, in the benchmark regimes below, if the available `L^2 x L^2` Cauchy bound already exceeds `N/log N` by a growing logarithmic factor, replacing one or both factors by only the stated natural-scale `L^4` bounds or arbitrary-fixed-log `L^infty` bounds cannot repair that deficit through Hölder/interpolation alone. In particular:

- if `||A_N||_2||B_N||_2 ~ N log(N)^{1/2}`, Cauchy misses by `log(N)^{3/2}`;
- if both prime-weight factors have `L^2` scale `(N log N)^{1/2}`, it misses by `log(N)^2`;
- any fixed move from `p=2` toward `p>2` using only a logarithmically saved sup introduces a positive power of `N` and is asymptotically worse;
- `L^4`/`L^{4/3}` introduces an `N^{1/4}` power loss unless an independent sub-`L^2` estimate for the conjugate norm is supplied.

**Proof.** Direct Cauchy gives the first two assertions. For `p>=2`, (28) shows that interpolating toward a length-`N` sup whose ratio to the `L^2` norm is `N^{1/2-o(1)}` multiplies the Cauchy bound by a factor `>=1` that is power-sized for fixed positive interpolation weight. The `L^4` statements follow from Hölder with exponents `(4,4/3)` or `(4,4,2)` and the stated moment scale. `QED`.

### Corollary for G268

Applied to Route116, this rules out closure of the reflected prime-selector face by separated circle norms. Applied to Route085, it leaves the binary Goldbach minor visible. Applied after Route121 localization, it leaves the fixed `q=1,k=2` two-Möbius slice. Therefore a genuine improvement must supply one of the following non-black-box ingredients:

- a mixed norm/correlation estimate exploiting the simultaneous prime–selector arithmetic before absolute values;
- a fixed-target two-linear-form Möbius theorem with the necessary growing-parameter uniformity;
- or a new exact algebraic cancellation that removes the `q=1` hard slice without localization-stable estimates.

No such ingredient is proved here.

---

## Goldbach

**OPEN.** G268 proves only the norm-method no-go/near-miss certificate above and makes no claim of closure.
