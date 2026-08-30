# G283 TRACE — dyadic slope-block averaging

Date: 2026-08-30
Role: research
Write scope: `outputs/G283/` only.

## Sources read independently

- `tasks/G283.md` (SHA-256 `834a18b2b36c25786239ad284366cb09c49ae0d69cca6ae17b517a2459aba3d3`).
- `00_RESEARCH_PROTOCOL.md` (SHA-256 `67fac6d6ac80dd8ba8158a0b240474d182701bcbe4b7fbc4e40ee5d4687e7ad3`).
- Parent Route111 (SHA-256 `fd13a3e30755e0222c2b477323a76a60b358bceda04ff275ae018334fa1e85ea`).
- Parent Route116 (SHA-256 `b0715d4554c9390c11117c47ca9dffd92c1b09c20881475ea467eb0667e0a952`).
- Parent Route117 (SHA-256 `0327a2ba1c239a9c366b7a7ac6196fef4e1876c20faaa404df8a2d26930dd3ba`).
- Parent Route118 (SHA-256 `39d2753d51674a508fdf45cc87417fda1809d127184a74589e9663020730401f`).
- Parent Route120 (SHA-256 `4e124cda8b9f536865a03ce3a7473cde5c3a21186038a15dda09d4158110d9df`).
- Parent Route121 (SHA-256 `821b316fb705ba603c24aab7bad33fd54ee7635d54fbe5ac47df1e783866e871`).
- Parent Route122 (SHA-256 `1370455d5a8841fde8fab1c2cb4c6e11b13185162fd34378752960187f20c801`).

No sibling RESULT/TRACE was read.

## Exact object under attack

Route111 leaves, with `L=log N`, `Q=N^(1/2)L^(-B0)`, and `Bmax=N^(1/2)L^(B0)`,

\[
\mathcal R(N)=\sum_{2\le b\le B_{\max}} (\log b)S_b(N),\qquad
S_b(N)=\sum_{Q<a<(N-R)/b}\mu(a)\mu(N-ba).
\]

This preserves the fixed even target `N`; the proposed averaging variable is the slope/quotient `b`.

## Dyadic second moment

For `B<=b<2B`, set
\[
M_2(B;N)=\sum_{B\le b<2B}|S_b(N)|^2.
\]
Expanding the square gives exactly
\[
M_2(B;N)=\sum_{a_1,a_2}\mu(a_1)\mu(a_2)
\sum_b \mu(N-a_1b)\mu(N-a_2b),
\]
with the inherited endpoint constraints on `a_i,b`.

For an off-diagonal pair `a_1 != a_2`, putting `y_i=N-a_i b` yields only
\[
a_2y_1-a_1y_2=N(a_2-a_1),
\]
and equivalently `y_2-y_1=(a_1-a_2)b`. This is a one-dimensional affine two-Mobius correlation in `b`, not an orthogonality relation. Summing over `b` creates no Kronecker delta in `a_1,a_2`.

The common-divisor consequence
\[
\gcd(y_1,y_2)\mid N(a_2-a_1)
\]
is only a support/local-factor restriction; it does not cancel the Mobius signs.

## Cauchy ledger

For a dyadic block
\[
T_B=\sum_{B\le b<2B}(\log b)S_b,
\]
Cauchy gives
\[
|T_B|\le \Big(\sum_{B\le b<2B}(\log b)^2\Big)^{1/2}M_2(B;N)^{1/2}
\ll \sqrt{B}\log(2B)\,M_2(B;N)^{1/2}.
\]
A square-root/off-diagonal-cancellation scale `M_2(B;N) << N L^C` would be more than sufficient throughout `B<=Bmax`: it gives
\[
|T_B|\ll \sqrt{BN}\,L^{C/2+1}
\le N^{3/4}L^{B0/2+C/2+1}=o(N/L).
\]
But proving such a positive second moment for a family containing `b=2` would automatically imply the pointwise estimate `|S_2| <= M_2^{1/2} << N^{1/2}L^{C/2}`, far beyond the missing fixed-target two-Mobius estimate.

## Fixed small-slope atom

The `b=2` term is exact:
\[
T_2=(\log2)\sum_{Q<a<(N-R)/2}\mu(a)\mu(N-2a).
\]
Writing `N=2M`,
\[
\mu(N-2a)=\mu(2(M-a))=-\mu(M-a)1_{M-a\ \mathrm{odd}},
\]
so
\[
T_2=-(\log2)\sum_{Q<a<M-R/2}\mu(a)\mu(M-a)1_{M-a\ \mathrm{odd}}.
\]
Thus any second-moment theorem including the first slope block and strong enough to close the Goldbach-scale total already contains a parity-restricted fixed-target additive two-Mobius estimate. If one deletes fixed small slopes from the averaging family, those atoms remain in the original residual and are not negligible by cardinality: the trivial bound for one fixed `b` is `|S_b|<=N/b`, which is order `N` for `b=2` and does not reach `o(N/L)`.

## Current direction

The emerging result is a negative certificate/no-free-lunch statement: positive slope averaging can be useful only after the fixed-small-slope atoms are separately controlled. Expanding its second moment does not manufacture an independent averaging variable; it replaces the original correlation by a family of two-linear-form Mobius correlations in the same slope variable, with fixed `N` still in both intercepts.


## Final sharpening

Two reusable consequences were frozen into `RESULT.md`:

1. The square expansion preserves a fixed-`N` family of affine two-Mobius correlations; the relation `a2*y1-a1*y2=N(a2-a1)` is linear and supplies no orthogonality delta.
2. Positivity of the second moment gives the atom obstruction `M2 >= |S_2|^2`. A second-moment bound strong enough to close the weighted full slope range via Cauchy would therefore imply a pointwise `b=2` estimate substantially stronger than `o(N/log N)`. Removing the small slopes from the moment leaves them unbounded at theorem scale.

No external theorem was newly invoked. Goldbach remains OPEN.


## Freeze and scope validation

- `RESULT.md` frozen read-only after final reread.
- Frozen SHA-256: `4576e7a4b0db644e700650108be311b97caf10e904af99a801fa9720bfbc12e7`.
- Sidecar: `RESULT.sha256`.
- Final project write set from this child: `outputs/G283/TRACE.md`, `outputs/G283/RESULT.md`, `outputs/G283/RESULT.sha256` only.
- `git status --porcelain -- outputs/G283` reports only the untracked `outputs/G283/` directory; there is no tracked diff under that scope.
- No Lean/lake command was invoked. No git push command was invoked.
