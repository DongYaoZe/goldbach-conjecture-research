# G16 RESULT — positive smoothing and the localization barrier in binary Goldbach

## Bottom line

**Status: open. No proof of the binary Goldbach conjecture is obtained.**

The most useful positive weights split into two very different classes.

1. **Target-variable smoothing** can make the circle method dramatically stronger. Among the sources checked, a global Cesàro weight gives the smallest published remainder after explicit zeta-zero terms, while a symmetric triangular/Fejér weight gives the best documented compromise between positivity, compact support, Fourier decay, and short-interval localization. Under RH, the latter is effective on a scale roughly larger than `log^2 N`.
2. **Summand-variable smoothing at fixed total** preserves the exact equation `a+b=N`, so positivity would genuinely imply a representation of that exact `N` (after removing prime-power contamination). But this does not average over the difficult output coefficient. A naive minor-arc `L^2` bound is of size `N log N` against a desired main term of size `N`, so the classical binary minor-arc/parity obstruction remains.

The central conclusion is therefore a localization barrier: **positivity of broad nonnegative target-smoothed sums, by itself, cannot be converted into positivity of the exact coefficient at every even `N`.** To reach `N` itself one must either (i) make the target kernel collapse to a delta while retaining an error smaller than the pointwise main term, or (ii) keep the target exact and obtain genuinely new binary minor-arc cancellation. Neither bridge is supplied by the smoothing theorems surveyed here.

---

## 1. Set-up

Let

`R(N) = sum_{a+b=N} Lambda(a)Lambda(b)`.

This is the standard von-Mangoldt weighted binary Goldbach convolution. It includes prime powers. A primes-only version can be obtained by replacing `Lambda` by the prime-supported Chebyshev weight `theta` at the coefficient level.

There are two distinct ways to smooth.

- **Target smoothing:** `A_w(N)=sum_m w_N(m) R(m)` with `w_N(m)>=0`, usually concentrated near `m=N`.
- **Summand smoothing at exact target:** `R_v(N)=sum_{a+b=N} Lambda(a)Lambda(b)v(a/N)v(b/N)` with `v>=0`.

They should not be conflated. The first improves averaging in the coefficient variable but loses exact localization; the second keeps exact localization but retains the hard binary coefficient problem.

---

## 2. Positive weights with especially strong documented errors

### [literature] Global Cesàro cutoff — analytically strongest remainder surveyed

Alessandro Languasco and Alessandro Zaccagnini, **“A Cesàro Average of Goldbach numbers”**, arXiv:1206.0251, submitted 2012-06-01, *Forum Mathematicum* 27 (2015), 1945–1960, DOI `10.1515/forum-2012-0100`.

Primary URLs:
- https://arxiv.org/abs/1206.0251
- https://doi.org/10.1515/forum-2012-0100

Their **Theorem 1** proves unconditionally, for fixed `k>1`,

`sum_{n<=N} R(n) (1-n/N)^k / Gamma(k+1)`

`= N^2/Gamma(k+3)`

`  - 2 sum_rho Gamma(rho) N^(rho+1)/Gamma(rho+k+2)`

`  + sum_{rho1,rho2} Gamma(rho1)Gamma(rho2) N^(rho1+rho2)/Gamma(rho1+rho2+k+1)`

`  + O_k(N^(1/2)).`

The weight is nonnegative. The `O_k(N^(1/2))` remainder, after the explicit zero terms, is extremely strong compared with the `N^2` main scale.

But this is a very poor localization device for the endpoint coefficient: the weight at `n=N` is exactly zero. The paper also explicitly remarks that its method cannot simply remove the Cesàro weight; at `k=0` the relevant line-integral absolute convergence is not known, and the authors describe the corresponding unsmoothed bound as beyond the method. Thus the same smoothing that creates the excellent error is part of what prevents coefficient recovery.

### [literature] Global exponential weight — cleanest factorization, still global

Daniel A. Goldston and Ade Irma Suriajaya, **“On a Smoothed Average of the Number of Goldbach Representations”**, arXiv:2306.04807v1, submitted 2023-06-07, in *Number Theory in Memory of Eduard Wirsing* (2023), 145–156, DOI `10.1007/978-3-031-31617-3_10`.

Primary URLs:
- https://arxiv.org/abs/2306.04807
- https://doi.org/10.1007/978-3-031-31617-3_10

They use the positive exponential weight

`F_q(N)=sum_{q|n} psi_2(n)e^(-n/N)`.

Their **Theorem 1**, under GRH for Dirichlet `L`-functions modulo `q`, gives

`F_q(N)=F(N)/phi(q)+O(N log N log q)`,

and for `q=1`, under RH,

`F(N)=N^2-2 sum_rho Gamma(rho)N^(rho+1)+O(N)`.

The analytic reason is especially transparent: at `q=1`, the smoothed Goldbach generating function factors as the square of the exponentially smoothed prime generating function.

Their Section 4 does discuss “removing” the smoothing, but the recovered object is a **cumulative average** `G_q(N)`, not the single coefficient `psi_2(N)`. It is therefore not a pointwise localization theorem.

### [literature] Recent exponential-smoothing work

Songlin Han, **“The Error in a Smooth Weighted Prime Number Formula and Zero-free Regions for the Riemann Zeta Function”**, arXiv:2505.23795v1, submitted 2025-05-26, arXiv DOI `10.48550/arXiv.2505.23795`.

Primary URL:
- https://arxiv.org/abs/2505.23795

Han’s **Theorem 1.2** relates the error in a smooth exponentially weighted Goldbach average to zero-free regions for `zeta`. This reinforces the same pattern: exponential smoothing is powerful for global transforms and zero-detection, but it does not provide exact coefficient localization.

Related peer-reviewed background is Keith Billington, Maddie Cheng, Jordan Schettler, and Ade Irma Suriajaya, **“The Average Number of Goldbach Representations and Zero-Free Regions of the Riemann Zeta-Function”**, *International Journal of Number Theory* 21(2) (2025), 289–316, DOI `10.1142/S1793042125500150`, arXiv:2306.09102.

### [literature] Symmetric triangular / Fejér target weight — best local compromise surveyed

Alessandro Languasco and Alessandro Zaccagnini, **“Cesàro average in short intervals for Goldbach numbers”**, arXiv:1606.00869v2, submitted 2016-06-02, revised 2017-01-06, *Proceedings of the American Mathematical Society* 145 (2017), 4175–4186, DOI `10.1090/proc/13645`.

Primary URLs:
- https://arxiv.org/abs/1606.00869
- https://doi.org/10.1090/proc/13645

For

`A_H(N)=sum_{n=N-H}^{N+H} R(n)(1-|n-N|/H)`, `1<=H<=N`,

**Theorem 1**, under RH, gives

`A_H(N) = HN - (explicit second-difference sum over zeta zeros)`

`         + O( N log^2(2N/H) + H(log N)^2 log(2H) ).`

The paper also bounds the zero-dependent term under RH by

`O(H N^(1/2)(log N)^2 + N)`.

The triangular weight is special because its unnormalized Fourier kernel is exactly a Fejér square. With

`t_H(j)=H-|j|` for `|j|<=H`,

one has

`sum_j t_H(j)e(j alpha) = |sum_{r=1}^H e(r alpha)|^2`,

so

`|sum_j t_H(j)e(j alpha)| <= min(H^2, ||alpha||^(-2)).`

This is **Lemma 5** in the paper (with the center phase restored in their notation). Their **Theorem 2** and the remark following Lemma 5 show why this full symmetric kernel is materially better than a truncated window: the partial-window kernel only has an essentially sharp bound `H min(H,1/||alpha||)`. The authors explicitly call this a serious limitation of their method when removing an auxiliary exponential weight.

Among the positive weights inspected, this triangular/Fejér family is therefore the most attractive starting point for *local* positivity, even though its published error still stops far above singleton scale.

---

## 3. What the triangular theorem says about the localization scale

### [proved_lemma] Relative-error consequence under RH

Using the quoted Theorem 1 and its quoted RH bound for the zero term, divide all non-main contributions by `HN`. Their sizes are bounded schematically by

`log^2(2N/H)/H`

`+ (log N)^2 log(2H)/N`

`+ (log N)^2/sqrt(N)`

`+ 1/H`.

Therefore, under RH,

`H / log^2(2N/H) -> infinity`

implies

`A_H(N)=HN(1+o(1))`.

This is a rigorous consequence of the published estimates. It is a statement about the smoothed `Lambda*Lambda` average, not an exact-prime representation of the center.

### [proved_lemma] The family already contains the delta case, and that is exactly where the estimate fails to decide sign

At `H=1`, the triangular endpoint weights vanish, so

`A_1(N)=R(N)`

exactly.

Thus one does not need a limiting argument to reach a singleton. The published theorem is formally valid at `H=1`; what fails is the size of the error. The main term has size `N`, while the displayed error contains `N log^2(2N)`. It therefore gives no positive lower bound for the pointwise coefficient.

This is the cleanest form of the localization barrier found in this task:

> the positive family reaches the exact coefficient algebraically, but the circle-method error stops being subordinate to the main term before the support reaches singleton scale.

### [literature] Current benchmark is still a growing interval under RH

Andrés Chirre and Markus Valås Hagen, **“On Goldbach numbers in short intervals”**, arXiv:2512.23534v1, submitted 2025-12-29, arXiv DOI `10.48550/arXiv.2512.23534`.

Primary URL:
- https://arxiv.org/abs/2512.23534

Their **Theorem 1**, assuming RH, proves that for every `x>=2` there is an even integer in

`(x, x+123 log^2 x]`

that is a sum of two primes. This is a primes-only existence theorem, not merely a `Lambda*Lambda` average. It is consistent with the `log^2` localization scale visible in the triangular error analysis and is far from the even-lattice singleton width needed for the full Goldbach conjecture.

Their proof also illustrates the finite-exception issue: the large-`x` argument is supplemented by known finite Goldbach verification to close the remaining range.

---

## 4. Positivity alone cannot recover the center

### [proved_lemma] Positivity-only localization lemma

Let `a_m>=0` be a nonnegative coefficient sequence and fix `N`. Let `{w_j}` be a finite or countable family of nonnegative, finite-support weights. Suppose every `w_j` has positive mass at at least one index `m!=N`.

Then the collection of statements

`sum_m w_j(m)a_m > 0` for every `j`

**does not imply** `a_N>0`.

**Proof.** Set `a_N=0` and set `a_m=1` at every off-center index that occurs with positive weight in one of the kernels; set the remaining coefficients arbitrarily nonnegative. Every weighted sum has a positive off-center term, while the center stays zero. QED.

This is intentionally an abstract logical lemma. The actual Goldbach coefficients have arithmetic structure, so the lemma does not prove that arithmetic structure can never help. It proves that **positivity of the smoothed sums alone is insufficient**.

### [proved_lemma] Approximate identities do not fix this

Even if a family of positive kernels concentrates to a delta at `N`, strict positivity at every smoothing scale does not force a positive limiting coefficient. For example, let `a_N=0`, `a_{N+2}=1`, and give the off-center point weight `1/H`. The smoothed value is `1/H>0` for every `H`, but tends to zero.

To force the center, one needs a **quantitative** lower bound. If

`S=sum_m w(m)a_m >= L`

and `a_m<=U_m` is known for every `m!=N`, then `a_N>0` follows if

`L > sum_{m!=N} w(m)U_m`.

Broad smoothing makes the circle-method error smaller, but it also makes this off-center tail large. Shrinking the support decreases the tail while returning the analytic problem to the hard pointwise regime.

---

## 5. Why deconvolution / finite differences do not currently evade the barrier

### [proved_lemma] Exact finite-difference identity for triangular windows

Let

`B_H(N)=H A_H(N)=sum_{|j|<H}(H-|j|)R(N+j)`, with `B_0(N)=0`.

Then

`B_{H+1}(N)-2B_H(N)+B_{H-1}(N)=R(N+H)+R(N-H)`.

So differences in the smoothing width recover *boundary shells*. The center itself is simply `B_1(N)=R(N)`.

There is therefore no algebraic inversion miracle: to descend from broad windows to the center, one must control the errors under repeated signed differencing. Published `O(...)` bounds give pointwise magnitude control, not the correlated difference bounds needed to guarantee cancellation of those errors.

### [open] Global Cesàro inversion has the same instability

For integer `k`, multiplying the normalized Cesàro moment by `N^k` turns it into a discrete `k`-fold integral of the coefficient sequence. Finite differences can algebraically invert such integration. But an `O(N^(1/2))` error in the normalized moment becomes an `O(N^(k+1/2))` uncertainty after the `N^k` rescaling; with only a pointwise bound on that remainder, finite differencing need not reduce it. One would need new regularity/correlation estimates for the error itself.

This explains why “the smoothed error is tiny” and “the exact coefficient is controlled” are not equivalent statements.

---

## 6. Parity-preserving positive target kernel

### [proved_lemma] Even-offset Fejér kernel

For an even target `N`, define on target offsets

`w_H(2j)=(1-|j|/H)_+`,

`w_H(2j+1)=0`.

Then

`sum_j w_H(2j)e(2j alpha)`

`= (1/H)|sum_{r=0}^{H-1} e(2r alpha)|^2 >= 0`,

and it satisfies the usual normalized Fejér bound

`<= min(H, 1/(H ||2alpha||^2))`.

Thus it has three attractive features simultaneously: positive physical coefficients, support only on even totals, and a nonnegative Fourier kernel with quadratic decay.

### [open] Published short-interval theorem not automatically transferable

Replacing the all-integer triangular window by this even-offset version introduces the corresponding `alpha=1/2` structure in addition to the `alpha=0` major arc. I did **not** find or derive a complete theorem showing that the Languasco–Zaccagnini error transfers unchanged. Re-running that analysis for the parity-restricted Fejér kernel is a reasonable next subproblem, but even a comparable `N log^2(N/H)` error would still stop at `H` of logarithmic-square size rather than `H=1`.

---

## 7. Exact-total summand smoothing: logically sufficient, analytically still hard

Choose a nonnegative smooth weight `v` and define

`R_v(N)=sum_{a+b=N} Lambda(a)Lambda(b)v(a/N)v(b/N)`.

Let

`S_v(alpha)=sum_n Lambda(n)v(n/N)e(n alpha)`.

Then exactly

`R_v(N)=int_0^1 S_v(alpha)^2 e(-N alpha) d alpha`.

If a primes-only analogue of `R_v(N)` is positive, the represented total is exactly `N`. So this route avoids the target-localization logic entirely.

### [proved_lemma] Naive `L^2` minor-arc estimate misses by a logarithm

For any minor-arc set `m`,

`|int_m S_v(alpha)^2 e(-N alpha)d alpha|`

`<= int_m |S_v(alpha)|^2 d alpha`

`<= int_0^1 |S_v(alpha)|^2 d alpha`

`= sum_n Lambda(n)^2 v(n/N)^2`

by Parseval.

If `v` is nontrivial and bounded below on a subinterval of positive relative length, the prime number theorem plus partial summation gives

`sum_n Lambda(n)^2 v(n/N)^2` of order `N log N`.

For an admissible even `N`, the expected/major-arc Hardy–Littlewood scale is only order `N`. Thus plain positivity and smoothness of the summand weight do not give a small enough minor-arc error; the estimate loses a logarithm. For a summand window of length `L`, the same comparison is `L log N` versus a main scale `L`.

This does not prove that every sophisticated fixed-total smoothing scheme must fail. It proves that the most direct “smooth the summands, then use Parseval” argument does not bridge binary Goldbach.

The Languasco–Zaccagnini short-interval paper contains a closely related diagnostic in its **Lemma 3**: for their exponentially smoothed prime sum, the global `L^2` fluctuation is asymptotic to `(N/2)log N` up to a smaller error. The logarithmic variance is therefore not an artifact of the above crude notation.

---

## 8. Prime powers must be removed quantitatively

### [proved_lemma] Fixed-target prime-power contamination is `O(sqrt(N) log N)`

Let

`Q(x)=sum_{p^k<=x, k>=2} log p`.

The square contribution is `theta(sqrt(x))=O(sqrt(x))` by Chebyshev’s bound. The exponents `k>=3` contribute at most `O(x^(1/3)log x)`. Hence

`Q(x)=O(sqrt(x))`.

For a fixed total `N`, a term in `R(N)` with at least one **nonprime** prime power therefore contributes in total at most

`O(sqrt(N)log N)`

(after multiplying by at most `log N` for the other von Mangoldt factor and allowing both coordinate positions).

Consequently, a pointwise lower bound for `R(N)` that is much larger than `sqrt(N)log N` would force a genuine prime-prime contribution. **Mere positivity of `R(N)` does not.**

---

## 9. Stress-test checklist

### Hidden averaging — [refuted]

The inference “positive smoothed target average => center coefficient positive” is false without additional quantitative information. The positivity-only localization lemma gives an explicit countermodel.

### Parity — [open for the proposed parity-restricted theorem]

All-integer target windows mix odd and even totals. An even-offset Fejér kernel removes that logical leakage, but its full circle-method error analysis remains to be done.

### Uniformity — [open at singleton scale]

The triangular theorem is stated for `1<=H<=N`, but its useful relative error deteriorates like roughly `log^2(2N/H)/H`. Uniform dominance of the main term down to `H=1` is precisely the missing statement.

### Sign — [proved_lemma as a warning]

A nonnegative physical weight does not make the circle-method integrand nonnegative. `S(alpha)^2 e(-N alpha)` is oscillatory; even when a Fejér factor is nonnegative, the remaining factor is not. Zeta-zero terms also oscillate. Positivity follows only after the main term is shown to exceed an absolute error bound.

### Convergence — [literature]

The global Cesàro method explicitly requires smoothing (`k>1` in Theorem 1), and the authors flag the `k=0` convergence problem. Passing `k->0`, interchanging limits, or differentiating the formula to recover a coefficient is therefore not licensed by the theorem.

### Finite exceptions — [open unless separately verified]

Any asymptotic argument leaves a finite range. A full Goldbach theorem would require rigorous coverage of it. No large finite verification was performed in G16.

---

## 10. What would count as a real bridge

The following would be genuinely significant; none is proved here.

1. **[open] Uniform Fejér localization:** improve the short-interval error to `o(HN)` uniformly to `H=1` (or even to bounded `H`) for even targets, with parity and prime-power issues handled. At `H=1` this is essentially a pointwise binary Goldbach asymptotic.
2. **[open] Quantitative tail exclusion:** for a broad positive target kernel, prove a lower bound for the whole smoothed sum larger than a sharp upper bound for every possible off-center contribution. Existing broad averages have off-center mass of the same natural order as their total main term.
3. **[open] Stable multiscale deconvolution:** prove correlated difference/regularity bounds on smoothed errors strong enough that signed inversion of several broad kernels is stable at the lattice scale. Ordinary `O(...)` estimates do not provide this.
4. **[open] Fixed-total binary cancellation:** use positive summand smoothing but obtain a genuine minor-arc saving beyond the `L^2 ~ N log N` barrier. This is the most logically direct route, but it is also closest to the classical unresolved binary parity/minor-arc problem.

### [heuristic] Higher-order positive kernels

Repeated convolutions of triangular kernels (discrete B-spline-type weights) retain nonnegativity and have faster Fourier decay. They are worth testing for constants and secondary log losses. However, improved Fourier tail comes with broader/softer physical localization, and no inspected theorem shows that increasing the smoothing order removes the arithmetic `~log^2 N` localization barrier to a singleton. This is a technique refinement, not a candidate breakthrough.

---

## 11. Final assessment

- **[literature]** Global Cesàro smoothing (`k>1`) gives the strongest remainder after explicit zeta-zero terms among the positive weights surveyed: `O_k(N^(1/2))`, unconditionally.
- **[literature]** Exponential smoothing gives exceptionally clean factorization and `O(N)` error under RH in the Goldston–Suriajaya formula, but remains global.
- **[literature]** Symmetric triangular/Fejér smoothing is the best documented positive *local* weight surveyed: compact support plus quadratic Fourier decay; under RH its effective localization is on a scale comparable to or larger than `log^2 N`.
- **[proved_lemma]** Positivity of a family of broad nonnegative target-smoothed sums cannot, by itself, force the exact center coefficient to be positive.
- **[proved_lemma]** The triangular family reaches the exact coefficient at `H=1`, but the published error there is larger than the main term; this pinpoints the localization failure quantitatively.
- **[proved_lemma]** Smoothing the summands while keeping `a+b=N` fixes the logical localization problem, but the naive binary minor-arc `L^2` control is `N log N` against main scale `N`.
- **[open]** No rigorous mechanism was found that turns presently available smoothed positivity into an unweighted two-prime representation for **every** even `N`.
- **candidate_breakthrough:** none claimed.

The best next technical target is the **parity-restricted Fejér short-window problem**: redo the major/minor-arc analysis for even offsets, track both `0` and `1/2` arcs, and determine exactly which step forces an `N log^2(N/H)`-type error. A genuine improvement of that term with uniformity toward bounded `H` would be meaningful; merely making the kernel smoother is unlikely to address the core binary arithmetic loss.

---

## 12. Unresolved blockers

1. No error estimate subordinate to the pointwise main term at `H=1`.
2. No stable positive-kernel-to-delta inversion theorem with errors strong enough for Goldbach coefficients.
3. Binary fixed-total minor arcs retain an `L^2` logarithmic excess and the parity obstruction.
4. The proposed even-offset Fejér kernel has not been given a complete published-error transfer in this task.
5. Prime-power contamination and odd/even leakage must be removed before interpreting `Lambda*Lambda` positivity as a genuine two-prime result.
6. Any sufficiently-large-`N` theorem would still require finite-exception closure.

---

## Session / provenance note

Research was performed in durable Local Shell session `s_79305520b34283a1bc912b1f`, active run `r_6495726c462b71832115a544`, under Goal plan `1660b454b4a342eca7dbd7411065e201`. The session was bound to LWS child `goldbach-g16-260828` before substantive work. No local Lean command was run. No large exhaustive computation was run. The chronological derivations, literature decisions, sanity experiment, failed bridges, and stress tests are recorded in `TRACE.md`.
