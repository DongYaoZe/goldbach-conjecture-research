# Parent Route 069 — audited eta phase, minimal survivor, and the signed cross-sector target

Date: 2026-08-29

Status: **promoted eta=1/3 signed-phase synthesis after G128. The rough-positive endpoint is certified, but current Wu/Runbo/Matomaki-Zuniga switching is sign-illegal and misses an explicit negative semiprime band of certificate weight zero; ordinary lower beta sieve still has f(s)=0. No Goldbach closure.**

## 1. Two exact phase thresholds

For a fixed-power admissible cutoff
\[
\alpha=N^\eta,\qquad 0<\eta<1/2,
\]
there are two different thresholds.

1. Route062/G108 low-k transition support is power-negligible only when
\[
\eta<1/4,
\]
because a boundary high divisor satisfies `d<=alpha^2` and hence below the Route011 threshold
\[
m<\alpha^2\sqrt N\,\log^R N=N^{1/2+2\eta+o(1)}.
\]
The endpoint `eta=1/4` is not included.

2. G121/G123 prove that the alpha-rough squarefree composite sign becomes favorable at
\[
\eta=1/3
\]
**including the endpoint**. Strict roughness gives
\[
\Omega(m)\le \left\lceil1/\eta\right\rceil-1,
\]
so at `eta>=1/3` every rough composite is a semiprime, `mu(m)=+1`, `W_high=0`, and the G119/G120 full-centered formula gives
\[
C_{N,\alpha}(m)=+\mathfrak S(N)+o(1).
\]
This sector may be deleted only after the whole mean has been restored.

The two favorable regimes do not overlap.

## 2. G118 correction: small transition modulus does not make the physical packet small

The transition strip
\[
\alpha/p<u\le\alpha
\]
has base high divisor `d=pu<=alpha^2`. That fact only makes its prime progressions distributable.

G118 constructs prime boxes with `p,u` both just above `alpha^{1/2}` for which the exact transition physical packet is one-signed and
\[
\mathcal T_{\rm box}\le -cN+o(N).
\]
Thus classical BV plus a lower linear sieve approximates the packet by a **large factor-restricted sieve main**; it does not make the packet negligible.

This is consistent with G108: low-k transition terms are support-small, while high-k transition terms must be disposed of only as part of the **whole unfiltered Route011 centered block**. A factor-restricted high-k physical packet can itself have order N.

G118 identifies the first surviving transition main as a signed rough Mobius/Buchstab sum of the schematic form
\[
\sum_{p\le\alpha}\frac{V_N(p)}{p-1}
\sum_{\alpha/p<u\le\alpha\atop P^-(u)>p}
\frac{\mu(u)\log(pu)}u\,C_{p,u,N}.
\]
Any smallness must come from genuine cancellation between different `u`-parity sectors, not from BV discrepancy bounds.

## 3. Correct eta=1/3 reduction

At the sign-optimal cutoff
\[
\boxed{\alpha=N^{1/3}},
\]
all primitive rough squarefree composites give positive centered mass. Therefore a Goldbach counterexample's required negative deficit is forced into the **whole nonrough sector** `P^-(m)<=alpha`, modulo the audited negligible prime-power/nonprimitive terms.

G121 refutes the stronger crossing-only localization. Writing
\[
m=ar,\qquad a=\prod_{q\mid m,\,q\le\alpha}q,\qquad P^-(r)>\alpha,
\]
if `a<=alpha` then exactly
\[
W_{\rm low,\alpha}(m)=\Lambda(a),\qquad
W_{\rm high,\alpha}(m)=-\Lambda(a)
\]
for squarefree composite `m`. Hence in the bulk
\[
C_{N,\alpha}(m)=-\Lambda(a)+\mathfrak S(N)\mu(a)\mu(r)+o(1).
\]
If `a` is squarefree composite then `Lambda(a)=0`, but the parity term can still be negative. Thus `W_high=0` does not imply favorable sign outside the rough sector.

## 4. Smallest explicit composite survivor

G123 shows that the first unresolved negative composite need not have Omega 3. For any fixed `eta<1/2`, choose
\[
p\asymp N^{\eta/2},\qquad q\asymp N^{1-\eta/2},\qquad pq\asymp cN<N.
\]
Then `p<=alpha<q` and, on primitive squarefree support,
\[
W_{\rm high,\alpha}(pq)=-\log p,
\qquad \mu(pq)=+1,
\]
so
\[
C_{N,\alpha}(pq)=\mathfrak S(N)-\log p+o(1)<0
\]
for large N.

At `eta=1/3` this becomes the concrete macroscopic geometry
\[
\boxed{p\asymp N^{1/6},\qquad q\asymp N^{5/6}},
\]
with coefficient
\[
\mathfrak S(N)-\tfrac16\log N+O(1)<0.
\]
This is the current **minimal composite survivor**.

It is not covered by the rough positive deletion, Route062 transition support, whole high-k Route011, or the canonical Omega3/Omega4 routes.

## 5. Why a semiprime-only absolute treatment is still too crude

The survivor is structurally simpler, but that does not make an isolated semiprime estimate sufficient. For fixed `p`, the condition that both `q` and `N-pq` are prime is a two-linear-form sieve problem. A positive upper sieve can bound it, but after restoring the derivative `log p` and summing over many p-scales the natural envelope is far larger than the parent reserve `N/log N`.

G118 already demonstrates the same mechanism on the transition strip: distributable prime progressions can have an order-N factor-restricted main.

Therefore a successful proof must preserve **signed cancellation across factor scales and/or Omega layers**. Dropping all positive rough mass and taking absolute values on the nonrough part is too wasteful even though the deletion is formally legal.

## 6. Chen/Wu calibration — G122 certified no-go

G122 completed a hostile source-level audit and found three nested failures of a direct Chen/Wu closure at `eta>=1/3`.

1. **Support failure before constants.** Negative nonrough cells are not P2-only and not crossing-only. The exact cell
\[
m=p_1p_2q,\qquad p_1p_2\le\alpha<q,
\]
can have `W_high=0`, `mu(m)=-1`, hence centered coefficient `-S(N)+o(1)<0`. It lies outside the classical Chen P2 observable.

2. **Exact lower-beta-sieve parity endpoint.** Ordinary BV gives `D=N^{1/2-o(1)}` and therefore
\[
s=\frac{\log D}{\log z}=\frac1{2\eta}+o(1)\le\frac32<2
\]
for `z=N^eta`, `eta>=1/3`. The standard linear lower-sieve function is exactly `f(s)=0` for `s<=2`. A positive ordinary lower sieve would require a legal distribution exponent `theta>2eta>=2/3`. Even the counterfactual value `theta=5/8` remains below the parity threshold, and the exact Route006 weights do not in any case satisfy the special factorability hypotheses of current beyond-root theorems.

3. **For strict `eta>1/3`, Wu large-large is alpha-blind.** Wu's 2008 certificate gives the same exact weight `4` to prime complements and to every semiprime with both factors at least `N^{1/3}`. If `eta>1/3`, one may choose
\[
N^{1/3}<p\le N^\eta<q,
\qquad C_{N,\alpha}(pq)=S(N)-\log p+o(1)<0,
\]
so the same nonnegative certificate weight occurs on both sides of the new alpha-sign boundary. **This particular witness is empty at the endpoint `eta=1/3`.** There the Wu main-scale semiprime profile jumps from weight `3` below `1/3` to weight `4` at/above `1/3`, so the P2 endpoint requires its own signed audit (G128). The other two G122 failures—negative non-P2 Omega3 support and `f(3/2)=0`—remain valid at the endpoint.

G122 also quantifies the budget failure: a standard positive two-linear-form upper sieve on even one fixed `p`-shell naturally carries `S(N)N/log N`; on primorial targets `S(N)~e^gamma loglog N`, already exceeding the entire Route010 reserve by an iterated logarithm. Across a fixed exponent interval, termwise shell bounds lose a further logarithm.

Thus the next input must be a **signed parity-sensitive cross-cell estimate**, not a numerically sharper nonnegative Chen/Wu certificate.


## 6A. Exact eta=1/3 endpoint refinement from G128

G128 independently re-derived the complete smooth-core/rough branch table at `alpha=N^(1/3)` while retaining the full Route006 mean. Two endpoint facts sharpen G122.

1. If the rough residual has `Omega(r)=2`, then necessarily `a<alpha`. Thus the positive rough parent `a=1,r=P2` is a genuine endpoint sector and must be retained in any optimal lower bound.
2. The strict-`eta>1/3` Wu large-large mismatch disappears at the endpoint, but an **earlier** certificate mismatch appears. For
\[
m=pq\asymp N,\qquad p=N^{u+o(1)},\qquad 0<u<\kappa_1=1/11.49,
\]
the exact centered coefficient is
\[
C_{N,\alpha}(pq)=\mathfrak S(N)-\log p+o(1)<0,
\]
while every term in Wu Lemma 2.2 gives this configuration coefficient zero. Hence the record Wu/Runbo Chen certificate is literally blind to the first negative small-factor semiprime band.

Source-level, the mismatch is deeper than this one cell. Wu Lemma 2.2 is obtained through one-sided positivity deletions; Matomaki--Zuniga Alterman explicitly replaces the switched weight by `W^+=max(W,0)` and `|mu|W^+`; Runbo Li's record Chen implementation continues to use one-sided upper/lower switching. These are inequalities for nonnegative almost-prime observables, not arithmetic-function identities. Multiplying them by the sign-changing Route006 smooth-core/Mobius coefficient is illegal.

Even granting Runbo's maximum stated Goldbach distribution level
\[
\theta=19101/32000=0.59690625\ldots,
\]
the ordinary lower linear-sieve parameter at `z=N^(1/3)` is
\[
s=3\theta=1.79071875<2,
\]
so `f(s)=0` exactly. Thus no ordinary lower beta-sieve main survives at the sign-optimal cutoff.

The clean complete theorem target exposed by G128 is therefore a signed coupled Buchstab lower bound for the **whole** endpoint packet, retaining together the positive rough `P2` parent, the negative `a=p,r=P1/P2` children, the alternating composite smooth-core ladder, and the true whole mean. A sufficient scalar form is
\[
\mathcal P_{1/3}(N)\ge-(e^\gamma-\delta)\frac N{\log N}
\]
for some fixed `delta>0`; proving separate absolute bounds for the cells is neither necessary nor compatible with the observed order-N physical mains.

## 7. New constructive direction: average admissible cutoffs

G119/G120 prove
\[
\mathcal E_\triangle(N;\alpha_1)-\mathcal E_\triangle(N;\alpha_2)
=O_A(N/\log^A N)
\]
for admissible cutoffs. Hence for any fixed convex weights `theta_j>=0`, `sum theta_j=1`,
\[
\mathcal E_\triangle(N)
=\sum_j\theta_j\mathcal E_\triangle(N;N^{\eta_j})
+O_A(N/\log^A N).
\]
On squarefree composite bulk, this replaces the sharp physical coefficient by
\[
\sum_j\theta_j W_{\rm high,N^{\eta_j}}(m)
+\mathfrak S(N)\mu(m).
\]
Equivalently the hard cutoff `1_{d<=N^eta}` becomes a monotone smoothed weight in `log d/log N`.

This does **not** break parity by itself; alpha-invariance forbids that. But it may improve theorem interfaces by avoiding a single bad phase boundary. In particular one can mix a boundary-friendly cutoff just below `1/4` with the sign-friendly cutoff `1/3` and ask whether the resulting smoothed divisor derivative admits stronger signed Buchstab/dispersion estimates than either sharp decomposition separately.

This is now a concrete research target rather than a heuristic optimization slogan.

## 8. Parent targets

A next input should do at least one of the following.

1. **Signed Buchstab/Chen theorem:** give a one-sided lower bound for the complete nonrough centered packet at `eta=1/3`, coupling negative P2 cells with positive rough and higher-Omega cells before triangle inequality.
2. **Reflected-quotient dispersion:** estimate the exact least-prime packet with the quotient coefficient retained before Cauchy.
3. **Cutoff-averaged theorem:** exploit a smoothed convex combination of admissible hyperbolae to reduce the worst derivative/boundary geometry while retaining the same global scalar.

Ordinary BV, an isolated factor-restricted sieve main, or an unsigned Chen P2 certificate is insufficient.

Goldbach remains open.



