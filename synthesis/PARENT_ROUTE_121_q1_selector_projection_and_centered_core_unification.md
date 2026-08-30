# Parent Route 121 — q=1 is isolated on selector support; the q>R band is the exclusion projector, not a free hard-support cancellation reservoir

Date: 2026-08-30
Status: **HOSTILE-CERTIFIED by exact Route118 algebra + independent G247 RESULT.** G247 also proves the smooth-localizer/atom no-free-lunch criterion recorded below. Goldbach remains open.

Route116 leaves the reflected prime-selector face
\[
\mathcal P_R(N)=(\Lambda\oplus\nu_R)(N),
\qquad
\nu_R(y)=\mu(y)1_{s_R(y)\le R}.
\]
After `Lambda=mu*log`, exactly
\[
\boxed{
\mathcal P_R(N)=
\sum_{dk+y=N}\mu(d)\nu_R(y)\log k.
}
\tag{121.1}
\]
Route118 also writes
\[
\nu_R=c_R*\mu,
\qquad
c_R(q)=1_{P^+(q)\le R}\sum_{s\mid q,\ s\le R}\mu(s).
\]
Hence, before any Type-I deletion,
\[
\mathcal P_R(N)=
\sum_q c_R(q)
\sum_{dk+qm=N}\mu(d)\mu(m)\log k.
\tag{121.2}
\]

## 1. Exact same-share selector projection
Fix `d,k` and put
\[
y=N-dk>0.
\]
The whole `q` coefficient at this additive share is
\[
\sum_{q\mid y}c_R(q)\mu(y/q)=\nu_R(y).
\tag{121.3}
\]
Now any nonzero correction coefficient with `q>1` satisfies
\[
P^+(q)\le R,
\qquad
\operatorname{rad}(q)>R.
\tag{121.4}
\]
If additionally `q|y`, then
\[
\operatorname{rad}(q)\mid s_R(y).
\]
Therefore
\[
\boxed{
s_R(y)\le R
\quad\Longrightarrow\quad
\text{no nonzero }q>1\text{ correction can divide }y.
}
\tag{121.5}
\]
On every selector-retained share,
\[
\boxed{
\sum_{q\mid y}c_R(q)\mu(y/q)=c_R(1)\mu(y)=\mu(y).
}
\tag{121.6}
\]
Conversely, if `s_R(y)>R`, then `nu_R(y)=0`, so the full correction band exactly cancels the `q=1` coefficient at that same share:
\[
\boxed{
\mu(y)+\sum_{q\mid y,\ q>R}c_R(q)\mu(y/q)=0.
}
\tag{121.7}
\]
Thus the `q>R` family is, coefficientwise, the mechanism that removes selector-excluded shares. It is not an independent same-share source of cancellation on the hard selector support.

## 2. Relation to Route111/117
The `q=1` term in (121.2) is
\[
\sum_{dk+y=N}\mu(d)\mu(y)\log k.
\tag{121.8}
\]
After Route118's `q=1` Möbius-BV collar, its hard part is
\[
T_1(N)=
\sum_{dk+y=N\atop d>N^{1/2}L^{-B}}
\mu(d)\mu(y)\log k.
\tag{121.9}
\]
Up to the harmless `y\le R` endpoint and the choice of spare logarithmic exponent, renaming
\[
d\leftrightarrow a,\qquad k\leftrightarrow b
\]
identifies (121.9) with the affine two-Möbius residual isolated in Route111 and subsequently transformed in Route117.

Hence Routes117 and 118 are not two unrelated centered obstructions. They are two theorem-facing coordinate systems around the same square-root affine two-sign core:

- Route117 transforms the naked `q=1` affine residual and deletes a one-sided `bd` Type-I region;
- Route118 expands the reflected selector, allowing actual-modulus Type-I deletion while retaining the exact selector projection.

This identification is conceptual, not a license to transfer estimates termwise between the two transformed coordinates.

## 3. Effect of Route118 Type-I deletion
After deleting, for each `q`, the actual-modulus Type-I range
\[
d/(d,q)\le (N/q)^{1/2}(\log(N/q))^{-B},
\]
the survivor indicators depend on `q`, so the exact coefficientwise cancellation (121.7) on excluded shares is no longer literally preserved inside the survivor alone. The mismatch belongs to the already-proved aggregate Type-I error plus the high-q tail.

However, (121.5) remains exact even after inserting any survivor indicator: on a retained share `s_R(y)<=R`, there simply is no `q>R` divisor with nonzero `c_R(q)`. Thus the correction band never cancels a `q=1` term **at the same retained additive share**.

One must not overstate this. Numerically, the total sum over different additive shares may still exhibit cancellation between the `q=1` retained-share contribution and correction terms supported on excluded shares. Route121 does not rule out such global cross-share cancellation.

## 4. Consequence for signed-Mellin ideas
Route120 proves that the global reciprocal zero moment
\[
\sum_q c_R(q)/q
\]
is tiny. Route121 explains what that cancellation represents arithmetically: much of it is the global encoding of the selector projector, pairing the `q=1` coefficient with correction terms on shares that the selector removes.

Therefore a strategy that replaces the actual Route118 Type-II kernel by a nearly constant function of `q` and invokes only `C_R(1)\approx0` risks averaging together selector-retained and selector-excluded shares. To produce genuine progress on the hard support it must control the variation in the full additive kernel, not merely the abstract `q` coefficient moments.

This complements Route120's first-log-moment obstruction and gives a stronger structural reason that the signed `q` band is not automatically a new cancellation resource on retained shares.

## 5. Support-gap localizer no-free-lunch
The residual `q` support is the atom `q=1` together with a band contained in `(R,Q_A]`; there is no support in `2<=q<=R`. Therefore an ordinary smooth multiplicative cutoff can satisfy
\[
w(1)=1,\qquad w(q)=0\quad(q\ge R),
\]
and it selects only the `q=1` atom on the actual support. Hence any proposed estimate that is uniform under a standard class of smooth/dyadic `q` localizers automatically contains a singleton `q=1` estimate.

If the same theorem is also stable under localization in `k`, the fixed `k=2` slice is
\[
-(\log2)\sum_{N^{1/2}L^{-B}<d<N/2}
\mu(d)\mu(N/2-d)1_{N/2-d\ \mathrm{odd}},
\]
a parity-restricted fixed-target additive two-Möbius correlation. No audited theorem supplies the required every-target saving.

More generally, if a multiplier class `W` linearly spans the atom selector on `{1} union supp(c_R|_{q>R})`, uniform bounds over `W` already imply control of the singleton `q=1` slice. Thus the only genuinely weaker cross-q theorem is essentially the **single fixed signed `c_R` aggregate itself**, with no ordinary localization-uniformity promise.

This is a no-free-lunch theorem-interface statement, not a lower bound for the atom and not a proof that global cancellation in the one fixed aggregate is impossible.

Goldbach remains open.
