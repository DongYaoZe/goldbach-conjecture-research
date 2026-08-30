# G72 RESULT — fine cells move the F4 pair-energy logarithm into cross-cell correlations; they do not save it

Date: 2026-08-29  
Durable child: `goldbach-g72-260829`  
Logical session: `s_66041c143b867e208e4e2a42`

Status: **hostile audit complete; no-free-lunch certificate for all post-Cauchy/square-function fine-cell routes considered here**.

## Executive verdict

Let `P=x^(1/4)` be the quarter-factor scale, `q=pr~P^2=x^(1/2)` with `p,r~P` prime, and let a fine factor cell have length

\[
H=\delta P.
\]

For the short-interval multiplicative energy

\[
E(I)=\#\{a,b,c,d\in I:ab=cd\},\qquad I=[P,P+H)\cap\mathbb Z,
\]

the exact reduced-ratio parameterization gives a permutation baseline `2H^2-H` and, in the polylogarithmic localization regime relevant to this project,

\[
\boxed{
E(I)=2H^2-H+
\Theta\!\left(\frac{H^3}{P}\log\frac{H^2}{P}\right)
}
\tag{E}
\]

whenever `delta >= (log P)^(-C)` for fixed `C` (hence `H^2/P=P delta^2 -> infinity`).  Equivalently,

\[
\boxed{
E(I)=H^2\bigl(2+\Theta(\delta\log P)\bigr)
}
\tag{E-polylog}
\]

up to the immaterial `O(log log P)` difference between `log(P delta^2)` and `log P`.

Thus the true diagonal/off-diagonal transition is exactly where the parent probe suggested:

\[
\boxed{\delta\log P\asymp1.}
\]

There is also an exact geometric onset statement: a genuine non-permutation collision requires `H>2 sqrt(P)`.  Hence for `H<=2 sqrt(P)` one has exactly `E(I)=2H^2-H`.

The hoped-for logarithmic gain from taking `delta~1/log P` is nevertheless **not real after recombining cells**.  At that scale each individual pair cell has essentially diagonal `L2` energy, but the missing coarse `P^2 log P` energy sits in positive cross-cell correlations along product/anti-diagonal bands.  Any square-function synthesis inequality must pay a factor

\[
\boxed{
C_\delta\ \gtrsim\ \frac{\log P}{1+\delta\log P}
\asymp \min(\log P,\delta^{-1})
}
\tag{SF-loss}
\]

in squared norm.  At the nominal optimum `delta~1/log P`, this is a full factor `log P`; its square root on each of the two `tau_2` sides restores exactly the logarithm that fine localization appeared to save.

Exact character orthogonality makes the obstruction stronger, not weaker.  For the coarse nonnegative pair coefficient `A(u)`,

\[
\frac1{\phi(q)}\sum_{\chi\ne\chi_0}|A(\chi)|^2
=
\sum_{u\equiv v\,(q)\atop(uv,q)=1}A(u)A(v)
-rac1{\phi(q)}\left|\sum_{(u,q)=1}A(u)\right|^2.
\tag{Char}
\]

The equality subterm `u=v` already contributes `~P^2 log P`, while the principal-character subtraction is only `~P^2`.  The same equality correlations occur for essentially every balanced semiprime modulus in the family.  Therefore averaging over `q`, vector-valued large sieve, smooth partitions, multiplicative short intervals, Mellin/DFT reorganization, or Cotlar/Bessel almost-orthogonality cannot turn the coarse pair norm into the diagonal cell square function with an `O(1)` constant.

After all logs are counted once, the conclusion is even more negative.  Write `L=log P`.  An **optimistic true-family-size** balanced-semiprime quadratic constant gives, after the `1/phi(q)` normalization, the factor

\[
P^2/L^2.
\]

For the actual central F4 split, one pair carries the distinguished Heath--Brown logarithm, so

\[
\|A_{\log}\|_2^2\asymp P^2L^3,
\qquad
\|B\|_2^2\asymp P^2L.
\]

Hence even the ideal family-size large sieve gives the unweighted-in-`q` F4 discrepancy only on scale

\[
\frac{P^2}{L^2}\sqrt{P^2L^3\,P^2L}
\asymp P^4=x.
\]

The outer Route006 factor `log q~L` then gives `xL`.

If one grants the **false fantasy of perfect cell orthogonality** and chooses `delta<=1/L`, the diagonal cell square functions would reduce the preceding `x` to `x/L`, but the outer `log q` immediately raises it back to `x`.  This is still far above the safe `o(x/log^2 x)` target.  Once the mandatory synthesis loss `(SF-loss)` is restored, even that fantasy logarithm disappears and the coarse `x` (then `xL` after the outer weight) returns.

Therefore:

\[
\boxed{
\textbf{Fine localization + square-function/orthogonality does not provide the missing root-endpoint logarithm.}
}
\]

This is a no-go only for architectures that separate the two `tau_2` halves into quadratic norms (including vector-valued/mellinized versions).  It does **not** refute a genuinely pre-Cauchy signed dispersion/Kloosterman/spectral estimate that couples both halves and the modulus variables before either pair energy is exposed.  That remains the viable analytic direction.

Goldbach remains open.

---

## 1. Exact energy parameterization

Write

\[
a=gr,\qquad c=gs,\qquad (r,s)=1.
\]

From `ab=cd` one gets `rb=sd`, hence

\[
b=st,\qquad d=rt
\]

for a unique positive integer `t`.  Thus, with

\[
L_I(r,s)=\#\{k:kr,ks\in I\},
\]

there is the exact identity

\[
\boxed{E(I)=\sum_{(r,s)=1}L_I(r,s)^2.}
\tag{1}
\]

For `r=s`, coprimality forces `r=s=1`, contributing `H^2`.  For `r!=s`, the terms with the two multipliers equal (`g=t`) are exactly the swapped permutation solutions `(a,b,c,d)=(a,b,b,a)` with `a!=b`, totaling `H^2-H`.  Therefore

\[
\boxed{
E(I)=2H^2-H+
\sum_{r\ne s\atop(r,s)=1}L_I(r,s)(L_I(r,s)-1).
}
\tag{2}
\]

By symmetry, put `s=r+h`, `h>=1`.  Then

\[
L_I(r,r+h)
=
\#\left(\mathbb Z\cap
\left[\frac P r,\frac{P+H}{r+h}\right)
\right),
\tag{3}
\]

and the real length of this interval is

\[
\ell(r,h)
=
\frac{Hr-Ph}{r(r+h)}.
\tag{4}
\]

Hence `ell>0` requires

\[
h<\delta r,
\qquad \delta=H/P.
\tag{5}
\]

If `L_I(r,r+h)>=2`, the half-open interval (3) has real length `>1`.  Then

\[
Hr-Ph>r(r+h),
\]

so, since `h>=1`,

\[
r(H-r)>P.
\tag{6}
\]

But `r(H-r)<=H^2/4`.  Thus

\[
\boxed{H<=2\sqrt P\Longrightarrow E(I)=2H^2-H.}
\tag{7}
\]

This exact onset is stronger than what is needed at polylogarithmic cell widths.

---

## 2. Upper bound for the off-diagonal energy

Let

\[
E_{\rm off}=E(I)-(2H^2-H).
\]

A nonzero term in (2) has

\[
P/H\ll r<H,
\qquad 1<=h<\delta r.
\]

Also `L<=ell+1`, and on the terms with `L>=2`, `ell>1`, so

\[
L(L-1)\ll \ell^2+\ell.
\]

Using `r+h>=r` and (4),

\[
\sum_{h<\delta r}\ell(r,h)^2
\ll
\frac{P^2}{r^4}
\sum_{h<\delta r}(\delta r-h)^2
\ll
\frac{P^2\delta^3}{r}.
\]

Summing over `P/H<r<H` gives

\[
\sum\ell^2
\ll
\frac{H^3}{P}
\left(1+\log\frac{H^2}{P}\right).
\tag{8}
\]

Similarly,

\[
\sum_{h<\delta r}\ell(r,h)\ll P\delta^2=H^2/P
\]

for each `r`, so the total linear error is `O(H^3/P)`.  Therefore, uniformly for `H<=P`,

\[
\boxed{
E_{\rm off}
\ll
\frac{H^3}{P}
\left(1+\log_+\frac{H^2}{P}\right).
}
\tag{9}
\]

In particular `E_off/H^2 << delta(1+log P)`.  So whenever `delta log P ->0`, the permutation diagonal is dominant regardless of finer arithmetic irregularities near the `sqrt(P)` onset.

---

## 3. Matching lower bound in the polylog-fine regime

Now assume

\[
(\log P)^{-C}\le\delta\le1
\]

for fixed `C`.  Then `P delta^2 -> infinity`, indeed by a power of `P` up to polylog factors.

Choose dyadic `r`-blocks

\[
R<r<=2R
\]

lying well inside

\[
\delta^{-1}\ll R\ll H.
\]

For `h` in a fixed subinterval, say

\[
\frac14\delta r<h<\frac12\delta r,
\]

formula (4) gives

\[
\ell(r,h)\asymp H/r.
\]

Discard the first `O(log log P)` dyadic blocks so that `delta R >> log P`.  Elementary Möbius inversion for visible lattice points gives

\[
\#\{(r,h):R<r<=2R,\ c_1\delta r<h<c_2\delta r,\ (r,h)=1\}
\asymp \delta R^2
\tag{10}
\]

uniformly on the remaining blocks.  Also keep `R<=cH`, so `ell` is bounded below by an absolute constant and `L(L-1)\gg ell^2` after shrinking the constants once.

Thus every such dyadic block contributes

\[
\gg
(\delta R^2)\frac{H^2}{R^2}
=
\delta H^2
=
\frac{H^3}{P}.
\]

The number of admissible dyadic blocks is

\[
\asymp\log\frac{H}{P/H}
=
\log\frac{H^2}{P},
\]

up to the discarded `O(log log P)` edge blocks.  Hence

\[
\boxed{
E_{\rm off}
\gg
\frac{H^3}{P}\log\frac{H^2}{P}
}
\tag{11}
\]

throughout the project-relevant polylogarithmic localization range.  Combining (9) and (11) proves (E).

A more refined Möbius/Riemann summation predicts the leading logarithmic density factor

\[
\frac{12}{\pi^2}P^2J(\delta),
\qquad
J(\delta)=\int_0^\delta\frac{(\delta-t)^2}{(1+t)^2}\,dt
=2\delta+\delta^2-2(1+\delta)\log(1+\delta),
\]

so `J(delta)~delta^3/3` for small `delta`; G72 does not need this sharper constant, and it is not used in any proof claim below.

---

## 4. The exact transition

From (E),

\[
\frac{E_{\rm off}}{H^2}
\asymp
\delta\log(P\delta^2).
\tag{12}
\]

For `delta` a power of `1/log P`,

\[
\log(P\delta^2)=\log P+O(\log\log P),
\]

so:

- `delta log P ->0`: `E(I)~2H^2`, diagonal dominated;
- `delta~c/log P`: diagonal and genuine off-diagonal are comparable;
- `delta log P ->infinity`: off-diagonal multiplicative collisions dominate;
- `delta=1`: `E([P,2P))\asymp P^2 log P`, the familiar coarse localized-`tau_2` energy.

This explains the parent finite probe without invoking a heuristic logarithm.

The exact probe `energy_scaling.py`/`energy_scaling.tsv` reproduces the transition.  For example at `P=100000`, `H=8686` (`delta log P=1.00001`), the genuine off-diagonal is `0.1572 H^2`, while for `delta=0.05` it is `0.0706 H^2`; the finite constants are still far from their asymptotic values, but the predicted scale is stable.

---

## 5. Fine pair cells and the square-function trap

Partition a coarse quarter range `J=[P,2P)` into

\[
K\asymp\delta^{-1}
\]

smooth or sharp cells `I_i` of relative width `delta`.  Define

\[
A_{ij}(u)=\sum_{ab=u}1_{I_i}(a)1_{I_j}(b),
\qquad
A(u)=\sum_{i,j}A_{ij}(u).
\tag{13}
\]

For one fine pair cell, the same reduced-ratio argument (with two comparable base points) gives

\[
\|A_{ij}\|_2^2
\ll H^2(1+\delta L),
\qquad L=\log P.
\]

Consequently the diagonal cell square function satisfies

\[
S_{\rm cell}:=\sum_{i,j}\|A_{ij}\|_2^2
\ll P^2(1+\delta L).
\tag{14}
\]

For `delta<=1/L`, the trivial representation diagonal also gives `S_cell\gg P^2`, so `S_cell\asymp P^2`.

But the recombined coefficient is the ordinary localized `tau_2` pair and

\[
\|A\|_2^2\asymp P^2L.
\tag{15}
\]

Therefore any proposed square-function synthesis bound

\[
\left\|\sum_{i,j}A_{ij}\right\|_2^2
\le C_\delta\sum_{i,j}\|A_{ij}\|_2^2
\tag{16}
\]

must satisfy

\[
\boxed{
C_\delta\gg \frac{L}{1+\delta L}.
}
\tag{17}
\]

This is the missing logarithm.  At `delta~1/L`, the individual cells have successfully suppressed their internal off-diagonal energy, but (17) says that the cross-cell Gram matrix has total mass a full factor `L` larger than its diagonal.

The geometry is transparent in logarithmic cell coordinates.  Pair cells `(i,j)` and `(k,l)` have overlapping product support primarily when

\[
i+j\approx k+l.
\]

Thus the dangerous correlations live along anti-diagonal product bands.  Grouping by `i+j` gives genuine bounded-overlap product support, but each band contains `~K` factor-cell pairs and their internal correlations restore the multiplicative-energy logarithm.  One may move the log between “within a cell” and “between cells”; one does not remove it.

The exact finite probe `cell_correlation_probe.py/.txt` gives, for `P=800`, `K=7` (`delta~1/log P`):

- coarse pair energy `2,050,984`;
- diagonal fine-cell square sum `797,022`;
- **61.1% of the coarse energy is cross-cell**;
- coarse/diagonal-cell ratio `2.573` already at this small `P`;
- anti-diagonal product-band square sums recover `83.4%` of the coarse energy.

The weighted pair with one `log a` has essentially the identical coarse/diagonal ratio (`2.569`), confirming that the distinguished log does not create a compensating sign.

---

## 6. Exact character orthogonality does not decorrelate the cells

For a nonnegative pair coefficient `A(u)` and a reduced residue problem modulo `q`, exact orthogonality over **all** Dirichlet characters gives

\[
\frac1{\phi(q)}\sum_{\chi\bmod q\atop\chi\ne\chi_0}|A(\chi)|^2
=
\sum_{u\equiv v\pmod q\atop(uv,q)=1}A(u)A(v)
-
\frac1{\phi(q)}
\left(\sum_{(u,q)=1}A(u)\right)^2.
\tag{18}
\]

The first term is nonnegative term-by-term and contains the equality contribution

\[
\sum_{(u,q)=1}A(u)^2.
\tag{19}
\]

For the central pair range and `q=pr~P^2`, `p,r~P`, deleting pair products divisible by `p` or `r` costs only `P^{1+o(1)}` energy: in a fixed comparable interval an integer factor can be a multiple of `p` or `r` only `O(1)` ways.  Hence (19) is

\[
P^2L+O(P^{1+o(1)}).
\]

The principal subtraction in (18) is only

\[
\frac{(P^2+O(P))^2}{\phi(q)}\asymp P^2.
\]

Therefore

\[
\boxed{
\frac1{\phi(q)}\sum_{\chi\ne\chi_0}|A(\chi)|^2
\gg P^2L.
}
\tag{20}
\]

The equality energy itself forces the logarithm inside the nonprincipal character norm.  It is not an artifact of the classical large-sieve inequality.

With the distinguished logarithm

\[
A_{\log}(u)=\sum_{ab=u}(\log a)w(a)w(b),
\]

one has `log a=L+O(1)` on the central box, so

\[
\boxed{
\frac1{\phi(q)}\sum_{\chi\ne\chi_0}|A_{\log}(\chi)|^2
\gg P^2L^3.
}
\tag{21}
\]

The finite `P=800`, `q=809*811` probe found the nonprincipal character average equal to `0.8005` times the coprime equality energy; the lost `~20%` is almost entirely the principal subtraction at this small scale.  Asymptotically that subtraction is one logarithm smaller.

Averaging over balanced semiprime `q` cannot help: the equality `u=v` occurs for every modulus, and almost every modulus is coprime to a fixed pair product.  Thus the same cross-cell Gram mass is repeated across the modulus family.

This rules out an `O(1)` cell-orthogonality theorem at exactly the place where one would need it.

---

## 7. Log budget at the root endpoint

Let

\[
P=x^{1/4},\qquad Q=P^2=x^{1/2},\qquad L=\log P.
\]

Balanced semiprime moduli `q=pr~P^2` have

\[
\#\{q\}\asymp P^2/L^2,
\]

and total character-family size

\[
\asymp P^4/L^2.
\]

Grant the strongest generic family-size quadratic constant one could hope for:

\[
\sum_{q}\frac q{\phi(q)}\sum_{\chi}^{*}|A(\chi)|^2
\ll \frac{P^4}{L^2}\|A\|_2^2.
\tag{22}
\]

After dividing by `q~P^2` in the discrepancy and applying Cauchy, (22) contributes the common factor

\[
\frac{P^2}{L^2}.
\tag{23}
\]

For a coarse F4 `2+2` split, one pair contains the distinguished HB logarithm and one does not:

\[
\|A_{\log}\|_2^2\asymp P^2L^3,
\qquad
\|B\|_2^2\asymp P^2L.
\]

Hence

\[
\frac{P^2}{L^2}
\sqrt{P^2L^3\,P^2L}
\asymp P^4=x.
\tag{24}
\]

The two logarithms of prime-pair family sparsity have now been used **exactly once**.  One is consumed by the distinguished F4 logarithm and the other by the square root of the two pair-energy logarithms.

Route006 contributes an additional outer

\[
\log q\asymp L,
\]

so the absolute post-Cauchy bound is on scale

\[
\boxed{xL.}
\tag{25}
\]

No heuristic logarithm has been counted twice in (24)-(25).

### Even the false perfect-orthogonality fantasy is insufficient

Suppose, contrary to Sections 5-6, that at `delta<=1/L` the pair cells were perfectly orthogonal.  Then

\[
\sum\|A_{\log,ij}\|_2^2\asymp L^2P^2,
\qquad
\sum\|B_{ij}\|_2^2\asymp P^2.
\]

Replacing the coarse norms in (24) by these diagonal square functions would give only

\[
\frac{P^2}{L^2}(LP^2)=\frac{x}{L}
\]

before the Route006 weight, and therefore merely

\[
x
\]

after multiplying by `log q~L`.

So even impossible `O(1)` orthogonality would still miss the safe `x/L^2` scale by two logarithms.  The actual synthesis loss (17) then removes even the fantasy `1/L` improvement and restores (24)-(25).

This is the decisive log-budget certificate.

---

## 8. Dyadic, multiplicative-short, Mellin, and almost-orthogonality tests

### Ordinary dyadic cells

The balanced quarter box itself is one fixed dyadic cell.  Its pair energy is `~P^2L`; ordinary dyadic localization does not touch the logarithm.  Refining a dyadic cell further merely enters the short-cell analysis above.

### Multiplicative short intervals

For cells

\[
[P e^{j\eta},P e^{(j+1)\eta}],\qquad \eta\asymp\delta,
\]

the reduced-ratio proof is unchanged after constant rescaling.  Product support depends on `j+k`, so the cross correlations become even more visibly anti-diagonal.  The same transition and synthesis loss hold.

### Smooth partitions

Replacing sharp indicators by nonnegative smooth partition-of-unity weights changes only constants and introduces derivative losses `delta^{-O(1)}` in theorem interfaces.  Since the no-go already holds in the fictitiously cost-free sharp model, these smoothness losses cannot improve the conclusion.

### Mellin/DFT partition

A unitary Fourier transform in the cell index only diagonalizes translations of the partition.  The original coefficient is the **zero-frequency** cell combination:

\[
\sum_j S_j(\chi).
\]

Parseval controls the average over Mellin frequencies, not the distinguished zero mode.  Evaluation at zero frequency carries exactly the synthesis norm from (17).  The positive equality term `u=v` is nonoscillatory and sits in that mode.  Thus Mellinizing moves the cross-cell correlation into a large zero-frequency coefficient; it does not cancel it.

### Cotlar/Bessel/almost orthogonality

Any almost-orthogonality claim strong enough to replace the coarse norm by the diagonal cell square function with `O(1)` overlap contradicts (15)-(17).  At `delta~1/L`, the required Bessel/Cotlar constant is at least `cL`.  Grouping product bands can make the inter-band overlap `O(1)`, but then the `~K` cells inside each band must be summed coherently and the logarithm reappears there.

---

## 9. Iwaniec crop and prime-pair density: no hidden extra log

Route043's endpoint crop is not repaired by fine cells.  Iwaniec's endpoint weight is

\[
1-\frac{\log u}{\log N}.
\]

For a balanced pair cell `u~P^2` and an endpoint parameter `N` only a fixed multiplicative factor above the support, this crop is still `Theta(1/L)`.  If `N` is placed only a relative `delta` above a fine cell, the crop is smaller, `O(delta/L)`, and removing it is worse.  To make the crop bounded below by a constant requires a polynomial separation from the endpoint, which exits the balanced root configuration and pays a power loss.  Therefore fine multiplicative localization gives no Iwaniec loophole.

Likewise the two prime factors of the modulus supply only the already-counted density `L^-2`.  Applying a prime-modulus true-order gain sequentially cannot be counted as another independent `L^-2`: at best it reconstructs the same two prime-density logarithms, and Route043 shows the uncropped endpoint does not even attain that black-box ideal.

---

## 10. Scope of the no-go

This audit closes the following proposed mechanism:

> localize each quarter factor finely; use the improved per-cell `tau_2` energy; sum cells by square-function, character orthogonality, Mellin Plancherel, or bounded-overlap almost orthogonality; combine with balanced-prime density to gain the missing logarithm.

It fails for two independent reasons:

1. **actual reason:** cross-cell equality correlations force the synthesis loss `(SF-loss)`, restoring the coarse `P^2 log P` pair energy inside the exact nonprincipal character norm;
2. **even under a false best case:** perfect cell orthogonality would save only one logarithm before the outer `log q`, and therefore would still be far too weak for the parent safe target.

What is **not** ruled out is a pre-Cauchy estimate for

\[
\sum_{q=pr}\frac{\log q}{\phi(q)}
\sum_{\chi\ne\chi_0}
A_{\log}(\chi)B(\chi)\overline{\chi}(a_N)
\]

that uses cancellation between the two halves, the two modulus primes, and/or the Goldbach phase **before** replacing the product by separate quadratic character norms.  Such a dispersion/Kloosterman/spectral theorem would not be constrained by the pair-energy square-function no-go in the same way.  This is the weakest credible analytic escape left by G72.

---

## 11. Classification

| Claim | G72 verdict |
|---|---|
| fine-cell energy is always `H^2 log P` | **refuted** |
| exact permutation baseline | **`2H^2-H`** |
| genuine off-diagonal can occur for `H<=2sqrt(P)` | **refuted** |
| polylog-fine off-diagonal order | **`Theta(H^3/P log(H^2/P))`** |
| transition parameter | **`delta log(P delta^2)`, hence `delta log P` for polylog delta** |
| `delta~1/log P` makes each cell nearly diagonal | **verified** |
| missing coarse log disappears after summing cells | **refuted** |
| cross-cell correlations are negligible | **refuted analytically and by exact finite probe** |
| exact nonprincipal character orthogonality removes equality energy | **refuted; principal subtraction is one log smaller** |
| product anti-diagonal grouping yields a free log | **refuted; it relocates the correlations inside bands** |
| Mellin partition gives zero-mode cancellation | **refuted; original coefficient is the zero mode** |
| Iwaniec endpoint crop improves on fine cells | **refuted; crop stays `O(1/log P)` or worsens to `O(delta/log P)`** |
| prime-pair density supplies more than the two already-counted logs | **refuted** |
| perfect (counterfactual) cell orthogonality would close safe target | **refuted; after outer `log q` it gives only scale `x`** |
| actual post-Cauchy fine-cell route gains a logarithm | **refuted** |
| all possible specialized F4 dispersion estimates are impossible | **not claimed** |
| Goldbach conjecture | **open** |

## Bottom line

The fine-cell idea identifies a real local transition but no global saving.  At `delta~1/log P` it converts the pair-energy logarithm from **within-cell multiplicative collisions** into **between-cell coherent product collisions**.  Exact character orthogonality preserves those collisions at the root modulus.  Square-function, Mellin, and almost-orthogonality reorganizations therefore cannot supply the missing endpoint logarithm after Cauchy.

The next useful theorem, if this route is pursued, must be genuinely pre-Cauchy and sign/phase-sensitive rather than a sharper quadratic norm estimate for independently localized `tau_2` halves.

No Lean/lake command was run. No push was performed.
