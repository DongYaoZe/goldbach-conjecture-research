# Round 1 synthesis — binary Goldbach research

Date: 2026-08-28

Overall status: **[open] no proof and no disproof obtained.**

This synthesis integrates the first mature child results G01, G03, G04, G06 and the parent routes `PARENT_ROUTE_001_parity_fourier.md` and `PARENT_ROUTE_002_exceptional_zero_margin.md`. It deliberately does not promote unfinished children or finite experiments into theorem claims.

## 1. Corrections to the initial exploratory note

Two material corrections are now part of the durable research record.

### 1.1 Exceptional-set exponent

**[literature]** The initial note cited Pintz's `E(X)<X^0.72` as the current power-saving figure. G01/G03 located Genheng Zhao, arXiv:2511.05631v2 (23 Jan 2026), Theorem 1.1, claiming

\[
E(X)=O(X^{7/10}),
\]

ineffectively. Bhowmik–Grimmelt v2 (13 Aug 2026) still uses Pintz's `0.72` as its published/survey baseline and does not incorporate Zhao, so Zhao is kept as the strongest dependable scholarly primary **preprint** bound located, not silently described as peer-reviewed consensus.

An unrefereed July 2026 web manuscript claiming `23/33+epsilon` is quarantined as `[candidate_breakthrough]`, not accepted as established.

### 1.2 Plain lower sieve does not reach `P2`

**[refuted]** The initial note's jump

`z=N^(1/4-epsilon) rough => at most two prime factors`

is false.

G04 proved the exact plain-sieve feasibility rule. If the usable distribution level is `D=N^(theta-o(1))`, the one-dimensional lower linear sieve is positive only when

\[
\alpha<\theta/2,
\]

for cutoff `z=N^alpha`. Roughness alone forces `P_r` only once

\[
\alpha\ge 1/(r+1).
\]

Thus plain lower sieve + roughness can reach `P_r` only if

\[
r+1>2/\theta.
\]

At the Bombieri–Vinogradov exponent `theta=1/2`, the first possible `r` is **4**, not 2. Standard Richert weighting improves this to `P3`; Chen's `P2` needs extra switching/structured distribution information.

Even a hypothetical full natural level `theta=1` leaves prime detection `z=sqrt(N)` at `s=2`, exactly where the lower linear-sieve function is zero. Thus the final prime-vs-semiprime obstruction is genuinely parity-sensitive, not a missing distribution exponent below 1.

These corrections are recorded in `claims/CORRECTIONS_SESSION001.md`.

## 2. What the 2025–2026 major-arc frontier actually gives

G01 audited Bhowmik–Grimmelt 2026 and the Pintz framework.

### 2.1 Classical local positivity is real but insufficient

For even `N`,

\[
\mathfrak S(N)=2C_2\prod_{p\mid N,\ p>2}\frac{p-1}{p-2}
\]

is uniformly positive. Thus finite local congruence obstructions do not explain a hypothetical counterexample.

However **[refuted]** the complete major-arc expression need not inherit this sign. Generalized singular-series coefficients attached to near-1 Dirichlet zeros can be negative or complex. In the exceptional-real-character case, when its conductor divides `N`,

\[
\mathfrak S(\widetilde\chi,\widetilde\chi,N)
=\widetilde\chi(-1)\mathfrak S(N).
\]

Therefore classical singular-series positivity cannot by itself prove `r_2(N)>0`.

### 2.2 The first explicit all-`N` major-arc gap

Pintz/Bhowmik–Grimmelt reduce the retained dangerous-zero packets to a strict weighted pair inequality of the schematic form

\[
\sum_N' N^{-\delta_1-\delta_2}\le 1-c.
\]

Current proofs establish such a gap only after grouping by conductor classes and **discarding** classes with large lcm. The discarded integers are few because the lcm divides a bounded multiple of `N`, but “few” is not “none”. Zhao improves the numerical single-modulus zero inequality and hence the exceptional-set exponent, but does not remove the large-lcm discard mechanism.

So one precise major-arc research target is:

> prove the strict dangerous-zero gap for each fixed even `N`, exploiting that all relevant conductors divide a bounded multiple of that same `N`, without replacing large-lcm classes by a cardinality exception.

### 2.3 Fully explicit all-zero formula still hides averaging

Bhowmik–Grimmelt Proposition 7.5 gives a fully explicit smoothed zero expansion but controls its residual only in second moment:

\[
\sum_{N\le X}|\Delta_{BG}(N;R)|^2
\ll (X^{3-\vartheta}+X^{13/5})(\log X)^5.
\]

**[refuted route]** Taking square roots or applying Chebyshev cannot produce a useful uniform pointwise `o(N)` estimate for every `N`; it only yields another exceptional set.

## 3. Pointwise minor arcs are an independent obstruction

G01/G03 emphasize that the minor arcs are also controlled in mean square / outside a sparse exceptional set. Therefore even a complete resolution of the signed major-arc zero terms would not by itself prove binary Goldbach.

This gives the most persistent common pattern in Round 1:

\[
\boxed{\text{average/}L^2/\text{almost-all control} \quad\not\Rightarrow\quad \text{every fixed even }N.}
\]

The same logical failure recurs in exceptional-set theorems, Fourier-model approximation, shifted-prime Liouville averages, and short-interval results.

## 4. A sharper exceptional-zero observation from the parent

The dangerous odd exceptional character gives the leading combination

\[
\mathfrak S(N)N\bigl[1-B(1-\delta,1-\delta)N^{-2\delta}\bigr].
\]

The parent proved:

**[proved_lemma]** for `0<delta<=1/4`,

\[
B(1-\delta,1-\delta)N^{-2\delta}
\le e^{-2\delta(\log N-4/3)}<1
\]

when `N>e^(4/3)`. Consequently the two dominant terms never exactly cancel; the surviving positive margin is

\[
\gg \mathfrak S(N)N\min(1,\delta\log N)
\]

for large `N`.

This converts one qualitative sign worry into a quantitative precision problem. Bhowmik–Grimmelt Proposition 8.1 only supplies an error of relative size `(delta log N)^{c'}` for some `c'>0`, plus other errors, and does not state `c'>1`. Therefore the existing error may exceed the genuine `delta log N` positive gap in the most delicate regime.

New narrow target:

\[
E(N)=o\bigl(\mathfrak S(N)N\min(1,\delta\log N)\bigr)
\]

pointwise in the relevant exceptional-zero case. This would solve only that piece, not the whole conjecture.

## 5. Parity route: exact Chen-to-Goldbach interface

G06 and the parent independently isolated a clean algebraic criterion.

Suppose `c_N(p)>=0` is supported on primes `p` with

\[
q=N-p>1,\qquad \Omega(q)\le2.
\]

Set

\[
A_N=\sum_p c_N(p),\qquad
B_N=\sum_p c_N(p)\lambda(N-p),
\]

and let `G_N` be the same weighted mass restricted to prime complements. Then

\[
\boxed{G_N=\frac{A_N-B_N}{2}.}
\]

Thus a Chen-type positive `P2` family plus any pointwise one-sided parity gap

\[
B_N<A_N
\]

already forces a prime complement; quantitatively `B_N<=(1-delta)A_N` gives a positive proportion of weighted prime complements.

This is a useful exact formulation of the missing information: ordinary sieve data can produce almost-prime mass, but Goldbach asks to prove that the mass is not concentrated entirely on the even `Omega=2` parity class.

### Rough-set version

If `z>N^(1/3)`, every `z`-rough `q<N` has `Omega(q)<=2`; on that set

\[
\mathbf1_{q\in\mathbb P}
=\frac{1-\lambda(q)}2.
\]

But reaching that roughness threshold uniformly with a lower sieve is itself beyond the ordinary BV lower-sieve range (`s=3/2`). Hence the identity exposes rather than bypasses parity.

## 6. Why modern parity-breaking theorems do not yet fill this interface

G06 surveyed Helfgott–Radziwiłł, Pilatte, Lichtman, Mangerel, and Matomäki–Radziwiłł–Tao.

The strongest available results miss at least one of the three properties needed simultaneously:

1. **fixed-sum geometry** `p+(N-p)=N`;
2. **thin prime/P2 support**;
3. **pointwise validity for every target `N`**.

Examples:

- Liouville/Chowla breakthroughs control fixed/small translations or short intervals, often averaged over interval centers;
- Lichtman obtains Möbius/Liouville cancellation on shifted primes averaged over the shift;
- Mangerel attacks the reflected fixed-sum Liouville problem but on full multiplicative-function support, where `lambda=-1` does not mean prime;
- Matomäki–Radziwiłł–Tao already gives the expected `Lambda*Lambda` asymptotic in the correct fixed-sum geometry for almost every `N` in sufficiently long short intervals, but still leaves exceptional targets.

Hence an especially economical parity research target is not necessarily to handle every `N` from scratch:

> obtain the exact P2-supported Liouville inequality only on the thin set of targets left exceptional by an existing almost-all Goldbach theorem.

This hybrid criterion is rigorous, but no known theorem currently supplies the needed pointwise exceptional-target estimate.

## 7. Fourier/Cramér-model route

Let `r` be a nonnegative rough/Cramér model and `f=Lambda-r`. The exact identity is

\[
\Lambda*\Lambda-r*r=f*\Lambda+r*f.
\]

A crude coefficient bound gives

\[
|\Lambda*\Lambda(N)-r*r(N)|
\lesssim \|\widehat f\|_\infty\sqrt{N\log N}.
\]

Therefore the simple norm argument would require roughly

\[
\|\widehat{\Lambda-r}\|_\infty=o\!\left(\sqrt{N/\log N}\right)
\]

to obtain an `o(N)` pointwise convolution error. Current power-saving rough-model approximation is far above this benchmark; it is designed for exceptional-set results.

The likely place for a genuinely new idea is not a small exponent improvement in uniform Fourier norm but a **phase-sensitive / frequency-localized bilinear estimate** that controls the single coefficient

\[
\int \widehat f(\alpha)(\widehat\Lambda(\alpha)+\widehat r(\alpha))e(-N\alpha)\,d\alpha
\]

without taking absolute values globally. G08 is assigned to attack this precisely.

## 8. What has been ruled out as insufficient

Round 1 gives relatively high confidence that the following alone do not solve binary Goldbach:

- positivity of the classical singular series;
- merely improving ordinary linear-sieve constants;
- merely reaching distribution exponent `theta=1` for the same local sieve data;
- an exceptional-set exponent below `0.7` that still tends to infinity;
- a second-moment fully explicit formula without pointwise residual control;
- full-support Liouville sign changes;
- averaged shifted-prime Möbius/Liouville cancellation;
- a Cramér-model Fourier approximation that is only power-saving but far above pointwise coefficient scale;
- finite verification, regardless of how high the bound is, unless paired with an effective theorem above that bound.

## 9. Highest-priority research targets after Round 1

### Target A — fixed-`N` signed major arcs

Exploit the special divisor relation `cond(chi_i)|C N` directly, without a large-lcm discard, and retain signs/phases rather than applying an absolute-value pair sum whenever possible.

### Target B — exceptional-zero precision

Improve the error in the odd exceptional-character case below the newly isolated positive `delta log N` margin. The parent refinement using the standard ineffective Siegel bound shows that, when the exceptional conductor divides `N`, the displayed `N^(1-epsilon_0)` and `N r/phi(r)^2` errors are asymptotically lower order relative to this margin; the sharp displayed major-arc obstruction is therefore the `(delta log N)^{c'}` Deuring–Heilbronn truncation error, together with the separate target exceptional set.

### Target C — pointwise minor-arc / fixed-shift coefficient

Find a mechanism materially stronger than the current mean-square exceptional-set argument, using internal-variable bilinear/dispersion structure rather than averaging over the external target `N`. G11 isolates a concrete packet family

`T_{M,K}(N)=sum_{m~M} Lambda(m) sum_{k~K} c_V(k) Lambda(N-mk)`

whose signed asymptotic must be controlled uniformly in all hard dyadic ranges. Cauchy expansion leads to simultaneous primality of reflected linear forms and loses the crucial Möbius signs if treated only by upper bounds.

### Target D — Chen-support parity

Prove a one-sided Liouville inequality on a genuine nonnegative `p+P2` family, preferably only at targets not already handled by an almost-all Goldbach theorem.

### Target E — frequency-localized / fixed-reflection transference

Replace the crude global `Fourier L-infinity x Fourier L1` comparison by a phase-sensitive localized inequality at one fixed coefficient. Parent route 003 proves that if a positive model has second moment `O(N log N)`, then a sufficiently small target-uniform normalized reflection correlation of order `1/log N` already suffices; a full `o(1/log N)` bound is more than enough. G09 independently arrives at the same type of missing input through its BR2 bilinear minor-spectrum criterion.

## 10. Research status ledger

- `G01` — mature/complete: 2025–2026 major-arc frontier and exact missing inequalities.
- `G03` — mature/complete: Pintz/Zhao exceptional-set structure and why individual exceptions survive.
- `G04` — mature/complete: corrected quantitative sieve thresholds, P4/P3/P2 hierarchy, endpoint parity barrier.
- `G06` — mature/complete: modern parity-breaking audit and exact P2-supported Liouville criteria.
- `G09` — mature/complete: exact two-vs-three transference exponent obstruction; sub-2 sparse restriction refuted; BR2 pair-specific pointwise criterion isolated. RESULT SHA-256 `14d123c81c903ce51a6d79a342e2708a516d697d29ab37635f23459da977bfe1`.
- `G11` — mature/completion bookkeeping essentially finished: Vaughan/Heath-Brown decomposition shows Type-I modulus averaging is compatible with fixed target `N`, while the hard packet is the signed fixed-shift Type-II correlation `sum_{m,k} Lambda(m)c_V(k)Lambda(N-mk)`; standard exponential Type-II estimates do not apply merely by name. RESULT SHA-256 `f77ec3ab50a2fa3a01c3fafae1f0f9a0fc9927fed25e94a60809c4ad472ce1ef`.
- `PARENT_ROUTE_001` — open reduction: rough/Cramér Fourier and parity interfaces.
- `PARENT_ROUTE_002` — proved local lemma + open bridge: exceptional-zero near-cancellation leaves a positive but currently unresolved margin; Siegel-bound refinement isolates the `(delta log N)^{c'}` error more sharply.
- `PARENT_ROUTE_003` — proved sufficient reduction + open estimate: fixed-reflection correlation needs only a logarithmic saving relative to Cauchy, and matches G09's BR2 target.
- other children — not promoted here until their RESULT/Goal completion is independently checked.

## 11. Bottom line

The first round did not produce a proof, but it substantially narrowed what a proof would have to do.

The strongest common diagnosis is:

\[
\boxed{\text{binary Goldbach needs genuinely pointwise information at a fixed target }N,\text{ together with parity/sign sensitivity.}}
\]

Current tools repeatedly achieve two out of the necessary properties — strong average distribution, precise local models, parity-breaking in another geometry, or almost-prime support — but not all of them simultaneously. The next round should therefore emphasize **interfaces** between these technologies rather than re-running isolated classical methods with better constants.
