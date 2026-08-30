# G283 — Average source: dyadic slope blocks

Date: 2026-08-30
Status: **proved no-go lemma / negative certificate for the positive second-moment route; Goldbach OPEN.**

## Verdict

**Negative certificate, with a reusable positive interface.**

Averaging the Route111 residual over the quotient/slope `b` is a real averaging operation, but the naive positive second moment
\[
\sum_b\left|\sum_a\mu(a)\mu(N-ba)\right|^2
\]
does **not** manufacture orthogonality. After the square is expanded, every off-diagonal pair is another fixed-`N` two-linear-form Möbius correlation in the same variable `b`. Moreover, any positive second-moment estimate strong enough to close the original weighted slope sum and containing `b=2` automatically gives a strong pointwise estimate for the fixed `b=2` atom. Excluding the first slopes does not make them negligible: even `b=2` is order `N` under the trivial bound and is exactly a parity-restricted fixed-target additive two-Möbius correlation.

Thus slope second moments are a useful **theorem interface** for large blocks, but not an escape from the fixed-target obstruction. A future proof would need either a genuinely new fixed-`N` two-Möbius input (which then also controls the small atom), or a signed first-moment mechanism that exploits cancellation across slopes without passing through a positive second moment.

Classification: the algebraic identities and no-go implications below are **proved_lemma**; the required second-moment cancellation itself is **open**.

## Averaging source

The exact averaging variable is the quotient/slope `b` from Route111. Keep the even target `N` fixed throughout. Write
\[
L=\log N,\qquad
Q=N^{1/2}L^{-B_0},\qquad
B_{\max}=N/Q=N^{1/2}L^{B_0},
\]
and
\[
S_b(N):=\sum_{Q<a<(N-R)/b}\mu(a)\mu(N-ba).
\tag{283.1}
\]
Then the certified Route111 residual is
\[
\mathcal R(N)=\sum_{2\le b\le B_{\max}}(\log b)S_b(N).
\tag{283.2}
\]
For a dyadic slope block `B<=b<2B`, define
\[
M_2(B;N):=\sum_{B\le b<2B}|S_b(N)|^2.
\tag{283.3}
\]
No averaging over `N` is introduced.

## Fixed-N audit

### 1. What square expansion actually gives

Expanding (283.3) exactly,
\[
M_2(B;N)
=\sum_{a_1,a_2}\mu(a_1)\mu(a_2)
\sum_b\mu(N-a_1b)\mu(N-a_2b),
\tag{283.4}
\]
with the inherited endpoint conditions `Q<a_i<(N-R)/b`.

For a fixed pair `a_1,a_2`, put
\[
y_i=N-a_i b.
\]
Then
\[
\boxed{a_2y_1-a_1y_2=N(a_2-a_1)}
\tag{283.5}
\]
and
\[
y_2-y_1=(a_1-a_2)b.
\tag{283.6}
\]
These are affine-line relations, not orthogonality. There is no exponential phase in the `b`-sum and therefore no Kronecker delta forcing `a_1=a_2`. For `a_1\ne a_2`, the inner sum remains
\[
\sum_b\mu(N-a_1b)\mu(N-a_2b),
\tag{283.7}
\]
a fixed-intercept two-linear-form Möbius correlation.

The only immediate gcd consequence,
\[
\gcd(y_1,y_2)\mid N(a_2-a_1),
\tag{283.8}
\]
restricts local support but gives no sign cancellation. Replacing the Möbius signs by absolute values or squarefree indicators would discard precisely the cancellation needed and does not meet the target scale.

Hence the fixed target `N` survives the second-moment expansion intact.

### 2. The fixed `b=2` atom

The first slope is
\[
S_2(N)=\sum_{Q<a<(N-R)/2}\mu(a)\mu(N-2a).
\tag{283.9}
\]
Writing `N=2M`, the elementary identity
\[
\mu(2m)=-\mu(m)1_{m\text{ odd}}
\]
gives
\[
\boxed{
S_2(N)=-\sum_{Q<a<M-R/2}
\mu(a)\mu(M-a)1_{M-a\text{ odd}}.
}
\tag{283.10}
\]
This is exactly the parity-restricted fixed-target additive two-Möbius slice already diagnosed structurally in Route121.

Therefore the slope family contains a hard fixed atom before any averaging starts.

## Quantitative ledger

The original residual has

- `a` lower cutoff: `Q=N^(1/2)L^(-B0)`;
- slope range: `2<=b<=Bmax=N^(1/2)L^(B0)`;
- for fixed `b`, number of admissible `a`: at most `N/b`;
- dyadic block cardinality: `O(B)` slopes for `B<=b<2B`;
- coefficient weight: `log b`, with
  \[
  \sum_{B\le b<2B}(\log b)^2\ll B\log^2(2B).
  \tag{283.11}
  \]

For
\[
T_B:=\sum_{B\le b<2B}(\log b)S_b(N),
\]
Cauchy gives the exact loss
\[
\boxed{
|T_B|\le
\Big(\sum_{B\le b<2B}(\log b)^2\Big)^{1/2}M_2(B;N)^{1/2}
\ll \sqrt B\log(2B)M_2(B;N)^{1/2}.
}
\tag{283.12}
\]

This loss is potentially affordable. For example, a uniform square-root-scale moment
\[
M_2(B;N)\ll N L^C
\tag{283.13}
\]
would imply throughout the whole allowed slope range
\[
|T_B|\ll \sqrt{BN}\,L^{C/2+1}
\le N^{3/4}L^{B_0/2+C/2+1}
=o(N/L),
\tag{283.14}
\]
for each dyadic block (and the extra `O(L)` blocks are still absorbed by the power saving in `N`). Thus the *size* of the Cauchy loss is not the obstruction.

The obstruction is what (283.13) would already contain. Because `M_2` is a sum of nonnegative squares, any family containing `b=2` satisfies
\[
M_2\ge |S_2(N)|^2.
\tag{283.15}
\]
In particular, if one applies one global Cauchy inequality over `2<=b<=Bmax`, then
\[
\sum_{b\le B_{\max}}(\log b)^2\asymp B_{\max}L^2,
\]
so making (283.2) `o(N/L)` through that positive second moment requires a bound of the scale
\[
M_2^{\rm global}(N)
=o\!\left(\frac{N^2}{B_{\max}L^4}\right).
\tag{283.16}
\]
By (283.15) this would force
\[
|S_2(N)|
=o\!\left(\frac{N}{\sqrt{B_{\max}}L^2}\right)
=o\!\left(N^{3/4}L^{-B_0/2-2}\right),
\tag{283.17}
\]
which is far stronger than the already-missing `o(N/L)` estimate for the fixed atom.

At the other extreme, deleting fixed small slopes from the averaging family does not remove them from (283.2). Trivially,
\[
|S_b(N)|\le N/b,
\tag{283.18}
\]
so even one fixed slope gives only `O(N)`, and for a fixed cutoff `B_1>=2`,
\[
\sum_{2\le b\le B_1}(\log b)|S_b(N)|
\le N\sum_{2\le b\le B_1}\frac{\log b}{b},
\tag{283.19}
\]
which is `O(N)` with a nonvanishing constant and not `o(N/L)`. Small slopes are therefore not negligible by cardinality or support length.

Target throughout: `o(N/log N)`.

## Does orthogonality create a tractable divisor equation?

**No.** The exact equation created by matching the same slope is (283.5), a rank-one affine relation. It does not collapse the off-diagonal square to a divisor count, nor does it create an independent shift average. The `b`-sum still samples the two Möbius values along the one-dimensional line
\[
(N-a_1b,\,N-a_2b).
\]

One can reinterpret the difference as a shift
\[
h=(a_1-a_2)b,
\]
but then the base point is simultaneously constrained by
\[
y_1=N-a_1b;
\]
`h` and the base point are coupled through the same `b`. Thus an averaged-shift theorem requiring an independent average over a base variable is not obtained merely by changing coordinates. This is the same fixed-target/common-shift mismatch highlighted abstractly by Route122.

## Primary-source ledger

**No external theorem is newly invoked in G283.** The no-go result uses only exact algebra, Cauchy--Schwarz with its full stated loss, and the already-certified parent reduction defining the residual. Therefore there is no external theorem whose statement/page/uniformity must be imported here.

Project sources read independently for context: `00_RESEARCH_PROTOCOL.md` and parent Routes111, 116, 117, 118, 120, 121, 122. In particular, Route111 is used only as the certified source of (283.1)--(283.2); its external Möbius-BV input is not re-used as a new theorem in this child.

## Reusable statement

### Lemma 283.A — slope-square expansion preserves the fixed-target two-sign obstruction

Let `N` be fixed, let `I_b` be any finite slope set, and let
\[
S_b=\sum_{a\in A_b}\alpha_a\mu(N-ba)
\]
with arbitrary coefficients `alpha_a` (in G283, `alpha_a=mu(a)`). Then
\[
\sum_{b\in I_b}|S_b|^2
=\sum_{a_1,a_2}\alpha_{a_1}\overline{\alpha_{a_2}}
\sum_{b\in I_b\cap I(a_1,a_2)}
\mu(N-a_1b)\mu(N-a_2b).
\]
For `a_1\ne a_2`, setting `y_i=N-a_i b` yields exactly
\[
a_2y_1-a_1y_2=N(a_2-a_1).
\]
No delta relation in `a_1,a_2` follows. Thus the off-diagonal part is a family of fixed-`N` affine two-Möbius correlations, not a divisor-orthogonality term.

**Status: proved_lemma.**

### Lemma 283.B — positive slope-moment atom no-go

Let `w_b` be weights and `I` a slope family containing `b_0`. Put
\[
M_2(I)=\sum_{b\in I}|S_b|^2.
\]
Then
\[
\left|\sum_{b\in I}w_bS_b\right|
\le \|w\|_2M_2(I)^{1/2},
\qquad
|S_{b_0}|^2\le M_2(I).
\]
Consequently, any proof that closes a weighted slope aggregate solely by a sufficiently strong upper bound for the **positive** second moment necessarily proves the corresponding pointwise upper bound for every included fixed slope. For the Route111 family, inclusion of `b_0=2` therefore imports (283.10). If fixed slopes are excluded, their original contribution remains and is not `o(N/L)` by the trivial estimate.

This no-go does **not** rule out a special signed first-moment theorem for the one fixed weight `(log b)` that exploits cancellation between different slopes. It rules out the claim that ordinary positive `b`-averaging by itself removes the fixed-target hard atom.

**Status: proved_lemma / reusable no-go.**

## Goldbach

**OPEN.** G283 provides no closure of the binary Goldbach conjecture.
