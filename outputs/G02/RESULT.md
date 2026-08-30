# G02 RESULT — Cramér/rough-number Fourier route for binary Goldbach

Date: 2026-08-28

Overall status: **open** (Goldbach not proved)

Primary outcome: the session001 naive global Fourier-sup route is **refuted as attainable for the raw error `Lambda-r_P`**, and several natural norm/localization variants are also ruled out. The remaining viable target is a genuinely phase-sensitive, target-specific correlation estimate for the residual self-convolution after small-prime local structure has been removed.

## 1. Executive verdict

Let `M` be a large even target and choose a dyadic scale `X` with `M` safely in the interior of sums of two points from `I=(X/2,X]`; for example `X=2M/3` at the formal level, with harmless integer rounding. Define

- `A(n)=Lambda(n) 1_I(n)`,
- `B(n)=r_P(n) 1_I(n)`,
- `f=A-B`,
- `F(alpha)=sum_n f(n)e(alpha n)`.

The imported session001 argument observed the correct identity

`A*A(M)-B*B(M) = integral_T F(alpha)(Ahat(alpha)+Bhat(alpha))e(-M alpha)dalpha`

and from Cauchy/Parseval derived the sufficient condition

`||F||_infty = o(sqrt(X/log X))`.

The decisive new point is that this condition is impossible for the stated error `f=Lambda-r_P` in the parameter range where the Cramér model is currently available. In fact,

`||F||_infty >= ||F||_2 = ||f||_2 asymp sqrt(X log X)`.

For fixed `P=X^delta`, `0<delta<=1/5`, one can sharpen this to

`||f||_2^2 = (1-e^gamma delta+o(1)) |I| log X`,

so the lower bound is structural, not an artifact of a loose estimate. Thus the original required sup norm is smaller than the unavoidable Parseval floor by a factor of order `log X`.

**[refuted]** The session001 global-sup threshold cannot be the mechanism proving binary Goldbach for the raw Cramér error `Lambda-r_P`.

This does **not** invalidate the 2026 Grimmelt–Teräväinen Fourier approximation. Their power-saving sup error is on a much larger scale, and it is extremely useful after averaging over target sums; their Lemma 4.2 explicitly obtains an exceptional-set conclusion, not a result for a prescribed target.

## 2. Corrected support and exact pointwise reduction

**[proved_lemma] Target-compatible dyadic reduction.**

The session001 note quoted a Fourier approximation on `(X/2,X]` but informally spoke of representing the same number `X` as a sum of two variables from that interval, which is impossible. The repair is to separate the target `M` from the dyadic scale `X`. Taking `M≈3X/2` places both summands in `(X/2,X]`, exactly as in Grimmelt–Teräväinen Definition 2.4, where the target range is `[5X/4,7X/4]`.

For finitely supported `A,B` on this interval and `f=A-B`, Fourier inversion gives

`A*A(M)-B*B(M)=f*A(M)+B*f(M)`

`= integral_T F(alpha)(Ahat(alpha)+Bhat(alpha))e(-M alpha)dalpha`.

Hence

`|A*A(M)-B*B(M)|`
`<= ||F||_infty (||Ahat||_1+||Bhat||_1)`
`<= ||F||_infty (||A||_2+||B||_2)`.

No convolution term is missing: equivalently

`(B+f)*(B+f)-B*B = 2B*f+f*f`,

and `f*A+B*f` already contains `f*f`.

The dyadic von-Mangoldt second moment satisfies

`||A||_2^2 = O(X log X)`.

For

`r_P(n)=C_P 1_{(n,W_P)=1}`,
`C_P=prod_{p<P}(1-1/p)^(-1)`,

we have the exact pointwise identity `r_P(n)^2=C_P r_P(n)`. Its mean is `1+o(1)` when `log X/log P` is large, so

`||B||_2^2 asymp X C_P asymp X log P`.

Thus the formal sufficient threshold from this absolute-value argument is indeed `o(sqrt(X/log X))`; the error in session001 was not the inequality but the failure to check whether its hypothesis is compatible with Parseval.

## 3. Structural second moment and the Parseval no-go

**[proved_lemma] Second moment of the raw Cramér error.**

Assume `P=X^delta` with fixed `0<delta<=1/5`. Standard PNT and Mertens estimates give, with `L=|I|`,

`sum_I Lambda(n)^2 ~ L log X`,

`C_P ~ e^gamma log P = e^gamma delta log X`,

`sum_I r_P(n)^2 ~ C_P L`,

and

`sum_I Lambda(n)r_P(n) ~ C_P L`.

The last relation holds because every prime in the dyadic interval is larger than `P` and hence has `r_P(p)=C_P`, while proper prime powers are lower order. Therefore

`||Lambda-r_P||_2^2`
`= sum Lambda^2 - 2 sum Lambda r_P + sum r_P^2`
`= L(log X-C_P+o(log X))`
`= (1-e^gamma delta+o(1))L log X`.

For all `delta<=1/5`, the coefficient remains positive; at `delta=1/5` it is approximately `1-e^gamma/5≈0.644` before multiplying by the interval-length ratio.

Parseval then forces

`||hat f||_infty >= ||hat f||_2 = ||f||_2 >= c sqrt(X log X)`.

**[refuted]** Any proposal requiring `||hat f||_infty=o(sqrt(X/log X))` for this raw error is asymptotically impossible.

This also shows that simply “improving the exponent” in a power-saving Fourier approximation cannot approach the session001 threshold without simultaneously changing the physical second moment of the approximation error. A model whose pointwise variance really matches the primes would have to encode much more of prime structure; the current theorem only allows `P<=X^(1/5)`.

## 4. Exact spectrum of the periodic rough-number model

**[proved_lemma] Denominator-energy identity.**

Let `W=prod_{p<P}p` and regard `r_P` periodically on `Z/WZ`, normalized by `C_P=W/phi(W)`. Its normalized Fourier coefficient at frequency `a/W` is

`c_W(a)/phi(W)`.

If `q=W/gcd(a,W)` is the reduced denominator, then because `W` is squarefree the Ramanujan-sum formula gives

`rhat_P(a/W)=mu(q)/phi(q)`.

There are exactly `phi(q)` frequencies of reduced denominator `q`, so the total normalized `L2` energy carried by denominator `q` is exactly

`1/phi(q)`.

Summing over `q|W`,

`sum_{q|W} 1/phi(q)`
`= prod_{p<P}(1+1/(p-1))`
`= prod_{p<P} p/(p-1)`
`= C_P`,

matching the physical mean square.

After normalizing these weights to total mass one, prime `p<P` is included independently in `q` with probability `1/p`; hence

`E(log q)=sum_{p<P}(log p)/p`,

`Var(log q)=sum_{p<P}(1/p)(1-1/p)(log p)^2`.

This shows that the Cramér model's variance is distributed over many rational denominators, rather than being concentrated only at denominator 1 or a tiny family of major arcs.

**[heuristic / finite diagnostic]** A small exact enumeration for `P<=47` was saved in `spectral_model_experiment.py`. For `P=11,17,23,31,43,47`, the fractions of denominator energy with `q<=P` were approximately `0.838,0.794,0.760,0.748,0.748,0.740`; with `q<=P^2` they were approximately `0.995,0.985,0.976,0.973,0.968,0.966`. These values are diagnostic only, not an asymptotic theorem.

## 5. Frequency localization: a stronger no-go than expected

A formal localized sufficient condition is

`|A*A(M)-B*B(M)|`
`<= sum_j ||F||_{L2(Omega_j)} ||Ahat+Bhat||_{L2(Omega_j)}`

for any measurable partition `T=union_j Omega_j`.

At first sight this seems weaker than a global sup condition because it could exploit spectral separation. For the actual pair `(Lambda,r_P)`, however, such magnitude-only separation is impossible at the level needed.

**[proved_lemma] Partitioned-Cauchy lower bound.**

Write `H=Ahat+Bhat`. For every measurable partition,

`sum_j ||F||_{2,Omega_j}||H||_{2,Omega_j}`
`>= |integral_T F(alpha) conjugate(H(alpha))dalpha|`
`= |sum_n (A(n)-B(n))(A(n)+B(n))|`
`= |sum_n A(n)^2-sum_n B(n)^2|`.

In the present parameter range this last expression is `asymp X log X`. Therefore

**[refuted]** No frequency partition followed only by taking absolute values and applying `L2` Cauchy on each cell can give an `o(X)` pointwise error bound.

The target convolution contains the non-conjugated product and the oscillatory phase `e(-M alpha)`. Any viable localization must exploit that phase/correlation, not merely redistribute Fourier energy.

The same obstruction is even clearer after

`A*A-B*B=2B*f+f*f`:

piecewise `L2` Cauchy on `f*f` costs exactly

`sum_j ||F||_{2,Omega_j}^2=||f||_2^2 asymp X log X`.

## 6. L2/L4 interpolation and restriction estimates

### 6.1 Global L2

**[refuted as sufficient]** Pure Cauchy gives

`|f*(A+B)(M)| <= ||f||_2||A+B||_2 = O(X log X)`,

one logarithmic factor above the `X` main scale. The second-moment calculation proves this log loss is structural in the norm, not just an artifact of a crude upper bound.

### 6.2 Interpolation with the global sup norm

Let

`U=||F||_infty`, `A2=||F||_2`, `B2=||Ahat+Bhat||_2`.

Interpolating `L2` and `Linf` for `F`, while using monotonicity on the probability torus for the conjugate exponent of the other factor, gives bounds of the form

`B2 A2^(1-t) U^t`, `0<=t<=1`.

If `U>A2`, the best endpoint is the `L2 x L2` estimate. If `U<A2`, Parseval forbids this for the raw error in the regime under discussion. Hence no intermediate exponent removes the endpoint obstruction.

### 6.3 L4

**[proved_lemma] Exceptional-set mechanism.**

For `c_m=f*f(m)`, Parseval gives

`sum_m |c_m|^2 = integral_T |F(alpha)|^4 dalpha`.

If `||F||_infty<=U`, then

`||F||_4^4 <= U^2||F||_2^2`.

Thus

`#{m: |f*f(m)|>epsilon X}`
`<= U^2||f||_2^2/(epsilon^2 X^2)`.

With the current schematic Fourier saving `U<<X R^(-1/3)` and `||f||_2^2 asymp X log X`, this becomes

`O_epsilon(X log X R^(-2/3))`.

This is exactly the kind of mechanism that turns Fourier closeness into an almost-all result after target averaging.

**[refuted as pointwise tool]** A bare pointwise estimate

`|f*f(M)|<=||F||_4^2`

cannot close the problem, since on the probability torus `||F||_4>=||F||_2` and hence this norm budget is at least of order `X log X`. L4 controls the distribution of bad targets; it does not select a prescribed target.

### 6.4 Green–Tao restriction

**[literature]** Green–Tao Theorem 1.1 gives prime/sieve exponential-sum `L^p` bounds for every fixed `p>2`, and explicitly notes logarithmic failure at the endpoint `p=2`.

**[refuted as a direct Hölder fix]** In a dyadic von-Mangoldt normalization, the prime transform has scale approximately

`||Ahat||_q << X^(1-1/q)` for fixed `q>2`.

The conjugate exponent is `<2`, for which the only generic input on the error is no better than its `L2` norm `asymp sqrt(X log X)`. Direct Hölder therefore has scale

`X^(3/2-1/q) sqrt(log X)`,

which is polynomially larger than `X` for every fixed `q>2`. The theorem is on the wrong dual side for a two-factor pointwise binary convolution. Its own endpoint remark is consistent with the remaining logarithmic obstruction.

## 7. Weighted convolutions and asymmetric decompositions

**[refuted as generic fixes]**

- Smooth physical cutoffs remove boundary artifacts but preserve the prime sparsity variance. On an effective window of length `H`, the von-Mangoldt `L2` scale is `sqrt(H log X)` while the binary main term is `H`; the same relative log gap remains.
- Shortening the interval does not improve the ratio.
- Replacing von Mangoldt weights by prime indicators only rescales both main terms and norm floors; the obstruction is invariant under this normalization change.
- A nonnegative prime-supported minorant with substantially lower variance and enough additive mass would be ideal, but standard sieve lower weights are signed and standard nonnegative majorants include almost-primes. This is the familiar sieve parity barrier rather than a free Fourier optimization.
- Averaging over nearby targets or over weights can produce positive average representation counts, but it does not force positivity at a specified `M` unless the averaging is arranged so that every positive contribution still corresponds to that same target; such rearrangements do not remove the residual correlation variance.

## 8. Rough-model main term

**[proved_lemma: local factor; literature: uniform sieve asymptotic]**

For the two-factor rough model define

`nu_p(M)=1` if `p|M`, and `nu_p(M)=2` otherwise.

The local density for simultaneous roughness of `n` and `M-n` is

`prod_{p<P}(1-nu_p(M)/p)`.

After the normalization `C_P^2`, the truncated Goldbach singular factor is

`S_P(M)=C_P^2 prod_{p<P}(1-nu_p(M)/p)`.

For even `M`,

`S_P(M)`
`=2 prod_{3<=p<P}(1-1/(p-1)^2)`
`   * prod_{3<=p<P, p|M}(p-1)/(p-2)`.

Therefore

`S_P(M) >= 2 C_2 > 0`,

where

`C_2=prod_{p>2}(1-1/(p-1)^2)`

converges absolutely and positively.

So the rough model has no local obstruction for even targets. A dimension-2 fundamental-lemma sieve turns this density into a uniform additive asymptotic when `log X/log P` is sufficiently large. Grimmelt–Teräväinen Section 6 develops precisely such additive fundamental-lemma technology (Lemma 6.2 and Proposition 6.3 in their four-factor Chen-prime setting).

## 9. A cleaner asymmetric reduction: isolate the true hard term

Write again

`A*A = B*B + 2B*f + f*f`.

The mixed term can be rewritten

`B*f=B*A-B*B`.

For a slowly growing roughness level `P` with `log X/log P -> infinity`, a standard beta-sieve plus Bombieri–Vinogradov argument should evaluate the mixed prime/rough convolution `B*A` uniformly in `M`: after replacing the roughness indicator by sieve weights of level below `X^(1/2)/(log X)^B`, the inner prime sum is in the single progression `M (mod d)`, and Bombieri–Vinogradov is uniform in the reduced residue class.

The same small-prime local factors occur in `B*A` and `B*B`.

**[conditional / literature]** With the necessary beta-sieve bookkeeping, one expects

`B*A(M)=B*B(M)+o(X)`

uniformly for an admissible slowly growing `P`, hence

`B*f(M)=o(X)`.

This particular two-factor statement was not re-proved coefficient-by-coefficient here, so it is not promoted to `proved_lemma`.

If this mixed asymptotic is accepted, the route reduces binary Goldbach to the residual self-correlation

`f*f(M)=o(X)`

(or a one-sided lower bound strong enough that it cannot cancel the positive rough-model main term).

**[open]** This residual correlation is the exact remaining obstacle. It is the correlation of the part of the prime weight not explained by small-prime local congruence structure. Proving it uniformly for every even target is essentially where the binary parity/correlation difficulty re-enters.

The correct next question is therefore not “can the global sup norm be pushed below `sqrt(X/log X)`?”—Parseval says no—but rather:

> Can one obtain a phase-sensitive estimate for the fixed Fourier coefficient of `F(alpha)^2` (and, if needed, `Bhat(alpha)F(alpha)`) that saves a full logarithm over absolute-value `L2` bounds, uniformly in the prescribed even target?

Any continuation of G02 should attack that correlation directly, using arithmetic phase/cancellation, dispersion, or a genuinely new bilinear structure; magnitude-only norm interpolation cannot succeed.

## 10. Current 2026 Cramér approximation: what it does and does not give

**[literature]** Grimmelt–Teräväinen Theorem 1.2, in the no-exceptional-zero case, assumes

`exp((log X)^(1/2)) <= R^40 <= P <= X^(1/5)`

and gives an arithmetic function `E` with

`sup_alpha |sum_{X/2<n<=X}(Lambda(n)-r_P(n)-E(n))e(alpha n)| << X R^(-1/3)`

plus a strong physical-space bound for `E`.

The full Theorem 7.9 handles both unexceptional and exceptional-zero cases.

This corrects two oversimplifications in the imported session001 idea:

1. The theorem approximates `Lambda` by `r_P+E` in the unexceptional case, not by raw `r_P` alone.
2. In the exceptional-zero case the principal model is character-corrected and the sign of `E` changes in the displayed residual: equation (7.23) controls
   `Lambda - r_P(1-chi n^(beta-1)) + E`.

The error term `E` must therefore be handled separately in a pointwise Goldbach application. Its physical-space estimate may allow it to be made negligible for suitable parameter choices, but this does not alter the Parseval obstruction for the raw prime-vs-rough residual and does not solve the self-correlation problem.

**[literature]** Grimmelt–Teräväinen Definition 2.4 and Lemma 4.2 explicitly define approximation only outside a power-saving exceptional set of target sums. Their proof introduces a third Fourier factor associated with the bad target set and applies Parseval/Cauchy. This is hidden averaging if one tries to reinterpret the conclusion as a theorem for one prescribed target; such a reinterpretation is invalid.

## 11. Exceptional-zero issue

**[open / literature]** The no-exceptional-zero form cannot be assumed unconditionally. Theorem 7.9 gives a corrected model involving

`r_P(n)(1-chi(n)n^(beta-1))`

when an exceptional real zero exists. The factor is nonnegative for real `chi`, but it can substantially reduce the expected additive main term, and the correction `E` is not sign-definite.

Grimmelt–Teräväinen explicitly state in their exceptional-case sketch that the number of expected representations can be reduced by a factor related to `(1-beta)log X`. Bhowmik–Grimmelt's 2026 survey/explicit-formula work likewise keeps exceptional-zero secondary terms rather than discarding them.

A genuine pointwise proof through this model must either

- establish a uniform positive convolution lower bound for the character-corrected model including `E`, or
- independently eliminate the relevant exceptional zero.

Neither is done here.

## 12. Mandatory proof stress tests

### Hidden averaging

**Pass for internal lemmas; blocker for imported application.** The exact convolution identities are pointwise. The literature's `approx` relation is exceptional-set based and was not promoted to pointwise.

### Parity/local factors

**Pass for the rough model.** Only even `M` are considered. The `p=2` local factor is positive and the truncated singular series is uniformly bounded below.

### Uniformity

**Partial.** Norm/no-go identities are uniform. Uniform two-factor sieve asymptotics are standard but were not completely reconstructed here. Exceptional-zero dependence remains a separate uniformity blocker.

### Sign

**Pass in bookkeeping; blocker in corrected model.** `r_P` is nonnegative, but `E` can have either sign. The exceptional-zero Fourier residual has a different sign convention for `E`; no positivity is inferred without absolute control.

### Convergence

**Pass.** Fourier objects are finite trigonometric polynomials. The only infinite local Euler product used for a lower bound converges absolutely because its logarithm is `O(sum p^(-2))`.

### Prime powers

**Pass for any eventual positive main-term theorem.** The contribution to `Lambda*Lambda(M)` with at least one proper prime power is `O(sqrt(M) log^2 M)=o(M)`. Thus a lower bound `cM+o(M)` would imply an actual prime+prime representation for large `M`.

### Finite exceptions/effectivity

**Open.** Even a sufficiently-large-`M` theorem would require an explicit/effective threshold and finite verification below it to prove the full conjecture. No large computation was used in G02.

## 13. Small numerical diagnostics

**[heuristic only]** Three modest scripts were saved:

- `spectral_model_experiment.py`
- `convolution_scale_experiment.py`
- `convolution_P_sweep.py`

They do not perform exhaustive Goldbach verification.

At `X=300000`, central target `M=3X/2`, sweeping `P=7,11,17,29,47,79,127,199` produced

`f*f(M)/X ≈ -0.128,-0.075,-0.046,-0.014,-0.0078,0.0027,0.0084,-0.0014`.

Meanwhile the global second moment remained much larger, confirming empirically that the desired effect is target-specific cancellation, not small global energy. This pattern is compatible with the heuristic that the rough model captures more local singular-series factors as `P` grows. It is not evidence of a uniform theorem.

## 14. Primary literature checked

### Grimmelt–Teräväinen

**[literature]** Lasse Grimmelt and Joni Teräväinen, *The Exceptional Set in Goldbach's Problem with two Chen Primes*.

- arXiv: `2508.16400v2`
- submitted: 22 Aug 2025
- v2: 29 Jul 2026
- URL: https://arxiv.org/abs/2508.16400
- DOI (arXiv/DataCite): `10.48550/arXiv.2508.16400`
- material used: Theorem 1.2; Definition 2.4; Lemma 4.2; Lemma 5.9; Lemma 6.2; Proposition 6.3; Theorem 7.9, equations (7.21)–(7.24).

### Bhowmik–Grimmelt

**[literature]** Gautami Bhowmik and Lasse Grimmelt, *The exceptional set of the Goldbach problem*.

- arXiv: `2607.27282v2`
- submitted: 29 Jul 2026
- v2: 13 Aug 2026
- URL: https://arxiv.org/abs/2607.27282
- DOI (arXiv/DataCite): `10.48550/arXiv.2607.27282`
- status: to appear in *Analysis Mathematica*
- material used: Section 5.1 / Proposition 6 (Gallagher-type zero-density estimate and the explicit observation that its exponential saving at power-sized `R` cannot compensate even a logarithmic loss); Proposition 10 (Pintz exceptional-set record); Section 7 explicit major-arc formula and smoothing framework.

### Green–Tao restriction theory

**[literature]** Ben Green and Terence Tao, *Restriction theory of the Selberg sieve, with applications*.

- arXiv: `math/0405581v2`
- v1: 30 May 2004; v2: 10 May 2005
- URL: https://arxiv.org/abs/math/0405581
- journal: *Journal de Théorie des Nombres de Bordeaux* 18 (2006), 147–182
- DOI: `10.5802/jtnb.538`
- material used: Theorem 1.1 (`L^p`, `p>2`) and the endpoint remark that the `p=2` analogue is expected to fail logarithmically.

## 15. Final claim-status table

| Claim | Status | Conclusion |
|---|---|---|
| Target-compatible dyadic support repair | proved_lemma | Use target `M≈3X/2`, not target `X` with both variables in `(X/2,X]`. |
| Original convolution/norm inequality | proved_lemma | Correct as an inequality. |
| `||Lambda-r_P||_2^2 asymp X log X` for `P<=X^(1/5)` | proved_lemma | More precisely `(1-e^gamma delta+o(1))L log X` for `P=X^delta`. |
| `||hat f||_infty=o(sqrt(X/log X))` for raw `f=Lambda-r_P` | refuted | Impossible by Parseval: `||hat f||inf>=c sqrt(X log X)`. |
| Frequency partition + magnitude-only L2 Cauchy can yield `o(X)` | refuted | Partition-independent Cauchy budget is `Omega(X log X)`. |
| Bare L4 norm closes one fixed target | refuted | L4 naturally controls target averages/exceptional sets. |
| Standard Green–Tao `p>2` restriction closes the pointwise binary convolution by direct Hölder | refuted | Wrong dual side; endpoint has logarithmic obstruction. |
| Smooth/short/asymmetrically normalized weights alone fix the variance gap | refuted | Main/error rescale together; prime sparsity remains. |
| Exact periodic Cramér denominator spectrum `mu(q)/phi(q)`, energy `1/phi(q)` | proved_lemma | Shows rough-model energy extends across many rational denominators. |
| Rough model has uniform positive local Goldbach factor for even `M` | proved_lemma | `S_P(M)>=2C_2>0`. |
| Uniform additive rough-model asymptotic | literature | Standard fundamental-lemma sieve; modern additive implementation in Grimmelt–Teräväinen Section 6. |
| Uniform mixed `r_P*Lambda=r_P*r_P+o(X)` for a suitable slowly growing `P` | conditional | Strongly supported by standard beta-sieve + Bombieri–Vinogradov, but not fully reconstructed here. |
| Current 2026 Cramér Fourier approximation | literature | Theorem 1.2 / 7.9; includes `E` and exceptional-zero correction. |
| `f*f(M)=o(X)` uniformly for every even `M` | open | This is the phase-sensitive residual binary correlation isolated by G02. |
| Goldbach conjecture proved | open | **No.** |
| Candidate breakthrough | open | None claimed. The main advance here is a rigorous no-go diagnosis and a sharper residual target. |

## 16. Recommended continuation target

Do **not** spend another session trying to improve the raw global sup threshold `o(sqrt(X/log X))`; it contradicts Parseval for this model. Do **not** repeat frequency partitions that end by absolute values plus `L2` Cauchy; the partition-independent lower bound rules them out.

A productive continuation would instead focus on one of the following genuinely phase-sensitive questions:

1. Prove or disprove a uniform one-sided estimate for the residual correlation
   `sum_n (Lambda(n)-r_P(n))(Lambda(M-n)-r_P(M-n))`
   after choosing `P` to grow slowly enough that all mixed/rough terms are rigorously evaluable.
2. Seek a dispersion/bilinear identity for that correlation that uses the fixed shift/reflection `M-n`, rather than a global Fourier magnitude norm.
3. Determine whether an explicit zero expansion can identify all potentially large contributions to this residual coefficient and whether their signs/local factors permit a uniform lower bound; exceptional zeros must remain visible.
4. If a new approximant is proposed, check its **physical second moment first**. Any model whose error still has `Omega(X log X)` second moment cannot support a sub-`sqrt(X log X)` global Fourier sup estimate.

That is the cleanest remaining research frontier exposed by G02.
