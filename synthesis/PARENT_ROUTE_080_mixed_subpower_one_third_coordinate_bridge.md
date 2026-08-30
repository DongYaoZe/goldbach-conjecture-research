# Parent Route 080 — mixed subpower / one-third physical bridge

Date: 2026-08-29

Status: **proved by G148 from the promoted G116 subpower infrastructure plus the repaired whole-physical Route011 theorem. The eta=1/3 and subpower pictures are two coarse coordinates for the same global physical obstruction up to arbitrary-log error. No sectorwise conclusion and no Goldbach closure.**

## 1. Two cutoffs

Set
\[
\alpha_0=\exp((\log\log(3N))^3),
\qquad
\alpha_1=N^{1/3}.
\]
For the complete squarefree physical high-divisor scalar
\[
P(\alpha)
=-\sum_{d>\alpha}\mu(d)\log d
\sum_{k<N/d}\mu^2(dk)\Lambda(N-dk),
\tag{1.1}
\]
G148 proves, for every fixed `A>0`,
\[
\boxed{
P(\alpha_1)-P(\alpha_0)
=O_A(N/\log^A N).
}
\tag{1.2}
\]
This is a genuine mixed-endpoint extension of Route072/G133: the lower cutoff tends to exponent zero and is handled by G116 rather than by fixed-power compact uniformity.

## 2. Exact mixed annulus

Raising the cutoff deletes exactly
\[
\alpha_0<d\le\alpha_1,
\]
so
\[
P(\alpha_1)-P(\alpha_0)
=
\sum_{\alpha_0<d\le\alpha_1}
\mu(d)\log d
\sum_{k<N/d}\mu^2(dk)\Lambda(N-dk).
\tag{2.1}
\]
The sign and endpoints are exact. Primitive/nonprimitive differences are restored only globally through the already-audited negligible prime-power packet.

## 3. Proof is non-tautological

Choose
\[
K_{BV}=\sqrt N(\log N)^R.
\]

### Low `k`
If `k<K_BV` and `d<=alpha1=N^(1/3)`, then the number of physical incidences is at most
\[
N^{1/3}K_{BV},
\]
so after the logarithmic weights
\[
T_{01}^{low}
\ll
N^{5/6}(\log N)^{R+2}
=O_A(N/\log^A N).
\]

### High `k`
Use common dyadic `k` blocks. For every block,
\[
T_{01,H}=P_H(\alpha_1)-P_H(\alpha_0).
\]
The upper-cutoff whole physical block is controlled by the repaired fixed-power Route011 theorem. The lower-cutoff whole physical block is separately controlled by G116's physical-side proof, including its subpower top blocks.

The unequal natural tops cause no gap:

- below `N/alpha1`, both blocks exist;
- between `N/alpha1` and `N/alpha0`, the `alpha1` block is empty and the difference is just `-P_H(alpha0)`;
- the two partial top blocks are covered by their respective exact endpoint formulas.

After asking for spare logarithms and summing `O(log N)` blocks, the high range is arbitrary-log small.

No use is made of the tautological relation to `S_1(alpha1)-S_1(alpha0)`.

## 4. Subpower top-block coefficient audit

The delicate lower-cutoff physical AP main uses
\[
U_N(R)
=
\mathcal A(N)
\sum_{d\le R,(d,N)=1}\mu(d)h(d)\log d,
\]
\[
V_N(R)
=
\mathcal A(N)
\sum_{d\le R,(d,N)=1}
\frac{\mu(d)h(d)\log d}{d}.
\]
G116 proves uniformly for `R>=alpha0`
\[
U_N(R)=O_A(R/\log^A N),
\]
while G106/Huang--Li gives
\[
V_N(R)=-\mathfrak S(N)+O_A(\log^{-A}N).
\]
The common `-S(N)` constants cancel **inside endpoint differences before estimating errors**. The branch `alpha0<D<2alpha0` has its own exact formula, so no fixed-power assumption is hidden in the final top block.

## 5. Strongest physical packet relation

For squarefree `m`, write
\[
W_{high,\alpha}(m)
=-\sum_{d|m,d>\alpha}\mu(d)\log d.
\]
Then G148 gives
\[
\boxed{
\sum_{m<N}\Lambda(N-m)\mu^2(m)W_{high,N^{1/3}}(m)
=
\sum_{m<N}\Lambda(N-m)\mu^2(m)W_{high,\alpha_0}(m)
+O_A(N/\log^A N).
}
\tag{5.1}
\]
At the subpower cutoff, rough squarefree composites have physical coefficient zero exactly. If a canonical least prime `p<=alpha0` is exposed, Route062/G108 rewrites the remaining physical coefficient using only subpower divisor sums; in the clean rough-remainder case it is simply `-log p`.

Thus the `eta=1/3` signed-Buchstab physical picture and the subpower least-prime physical picture are rigorously the same **global scalar** to arbitrary-log accuracy.

## 6. Centered bridge

Physical transport alone does not transport the mean term pointwise. The exact centered cutoff difference contains an off-divisor mean shell.

However the independently audited mean asymptotics at both cutoffs are the same:
\[
M_\triangle(N;\alpha_i)
=-\mathfrak S(N)C_\mu(N)+O_A(N/\log^A N),
\]
with the cutoff-dependent nonprimitive corrections negligible. Hence globally
\[
\boxed{
\mathcal E_\triangle(N;N^{1/3})
-
\mathcal E_\triangle(N;\alpha_0)
=O_A(N/\log^A N).
}
\tag{6.1}
\]
So Route070 may legitimately be viewed as a theorem-facing coordinate system for the same global obstruction seen in Routes069/073/075 at `eta=1/3`.

## 7. What the bridge does not imply

No termwise correspondence follows. In particular, (5.1)--(6.1) do not imply:

- semiprime-sector invariance;
- `Omega`-layer invariance;
- least-prime-band invariance;
- factor-restricted centered cancellation;
- smallness of the Route070 `q=pc` subpacket;
- cancellation after Cauchy or absolute values.

Indeed Route076 proves that some isolated negative semiprime boxes genuinely have `N/log N`-scale or larger wrong-sign mains, while the whole annulus can still be arbitrary-log small. The bridge certifies that these large cells are canceled elsewhere in the complete packet; it does not localize that cancellation.

## 8. Strategic consequence

There is no longer a reason to treat the one-third signed-Buchstab route and the subpower least-prime/pre-Cauchy route as competing architectures. They are two coordinate systems for one global centered scalar.

This suggests a stricter theorem-design criterion:

> A useful new grouping should be recognizable in **both** coordinates, preserve the whole Route072/080 cross-sector cancellation, and expose a theorem-facing subpower structure without isolating a one-third semiprime or `Omega` sector whose main is known to be large.

Route079 supplies one such cross-coordinate clue: full hyperbolic prime-divisor peeling has a rough harmonic Möbius major coefficient which can only decay asymptotically when the least-prime scale is subpower. G149 tests whether that major coefficient is indeed arbitrary-log small at the promoted `alpha0` scale.

Goldbach remains open.
