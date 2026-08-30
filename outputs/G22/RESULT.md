# G22 Result — generating functions, complex analysis, Tauberian methods, and positive kernels

## Bottom line

**[open]** No generating-function / complex-analytic / Tauberian / positive-kernel proof of binary Goldbach was found. The investigation instead isolates a fairly sharp obstruction: the known analytic behavior of the prime generating functions produces correct radial averages and the correct positive Hardy–Littlewood major-arc main term, but it does not control the **signed minor-arc contribution for each individual even integer**. Any step that silently replaces such pointwise control by a smoothed, averaged, or absolute-value estimate is exactly where Goldbach is being smuggled in.

The strongest current source located, Bhowmik–Grimmelt (arXiv:2607.27282, July 2026), explicitly recovers the Hardy–Littlewood main term on the major arcs for every individual `N`, while almost-all Goldbach follows only after a mean-square estimate for the minor arcs. This matches the no-go analysis here.

## 1. Exact coefficient formulations

**[proved_lemma]** Let

`P(z) = sum_{p prime} z^p`, `|z|<1`.

Then

`P(z)^2 = sum_{N>=0} r_P(N) z^N`,

where `r_P(N)=#{(p,q): p+q=N}` counts ordered prime pairs. Thus binary Goldbach is exactly

`[z^N] P(z)^2 > 0` for every even `N>=4`.

For unordered Goldbach partitions `Q_2(2m)`, one has the exact identity

`2 sum_{m>2} Q_2(2m) z^(2m) = P(z)^2 + P(z^2)`.

This identity is also recorded as Lemma 1 in Ljuben Mutafchiev, *Sampling Goldbach Numbers at Random*, arXiv:1508.04457 (2015).

**[proved_lemma]** With the von Mangoldt ordinary generating function

`Psi(z)=sum_{n>=1} Lambda(n) z^n`,

one has

`Psi(z)^2 = sum_N psi_2(N) z^N`,

`psi_2(N)=sum_{a+b=N} Lambda(a)Lambda(b)`.

This is analytically convenient because `Psi(e^{-t})` is connected to `-zeta'/zeta` by Mellin inversion, but it includes prime powers as well as primes.

## 2. What radial behavior proves — and what it cannot prove

**[literature]** The prime number theorem gives, as `t->0+`,

`P(e^{-t}) ~ 1/(t log(1/t))`,

hence

`P(e^{-t})^2 ~ 1/(t^2 log^2(1/t))`.

Hardy–Littlewood–Karamata then gives the correct summatory order for Goldbach partitions. Likewise `Psi(e^{-t})~1/t`, so `Psi(e^{-t})^2~1/t^2` and one recovers `sum_{n<=x} psi_2(n) ~ x^2/2`.

**[proved_lemma] Sparse-zero Tauberian countermodel.** Radial asymptotics plus nonnegative coefficients cannot force every even coefficient to be positive. Take a nonnegative sequence supported on even integers with baseline size `a_n ~ n/log^2 n`, and set additionally

`a_n=0` on the infinite sparse even set `S={2^(2^j): j>=2}`.

The total deleted mass up to `x` is `O(x/log^2 x)`, whereas the original summatory mass is of order `x^2/log^2 x`. Therefore the deletion changes the partial-sum asymptotic only by `o(x^2/log^2 x)`, and the leading radial singularity is unchanged, despite infinitely many even zero coefficients.

**Conclusion.** Any proposed theorem using only the known radial asymptotic, nonnegativity, and a standard Tauberian theorem is structurally incapable of proving Goldbach.

## 3. Parity is not the missing ingredient

**[proved_lemma]** Exact parity projection is easy:

`E(z)=(P(z)^2+P(-z)^2)/2 = sum_{N even} r_P(N) z^N`.

Since all primes except 2 are odd,

`P(-r)=2r^2-P(r)`,

so the even-projected series has the same leading radial scale. The sparse-zero countermodel can also be supported entirely on even indices. Thus the obstruction survives after parity is handled exactly.

## 4. Boundary singularities and the Hardy–Littlewood main term

**[literature] Pólya–Carlson theorem.** A power series with integer coefficients and radius 1 is either rational or has the unit circle as a natural boundary. Historical sources:

- G. Pólya, *Über Potenzreihen mit ganzzahligen Koeffizienten*, Math. Ann. 77 (1916), 497–513.
- F. Carlson, *Über Potenzreihen mit ganzzahligen Koeffizienten*, Math. Z. 9 (1921), 1–13.
- Modern statement: Tianlong Yu, *A multivariate version of Polya-Carlson theorem*, arXiv:2312.00428 (2023), https://arxiv.org/abs/2312.00428 .

**[proved_lemma, using the literature theorem]** `P(z)` is not rational. If it were rational, its bounded `{0,1}` coefficient sequence would be eventually periodic. But if the prime indicator were eventually periodic with period `m`, choose a prime `p` beyond the preperiod; then `p(1+m)` is a larger composite in the same residue class mod `m`, contradiction. Therefore the unit circle is a natural boundary for `P`.

This prevents a standard analytic-combinatorics strategy based on finitely many isolated dominant singularities.

**[proved_lemma, using PNT in arithmetic progressions]** For fixed coprime `a,q`, as `r->1-`,

`P(r e(a/q)) ~ (c_q(a)/phi(q)) P(r)`,

where `c_q(a)` is the Ramanujan sum; for `(a,q)=1`, `c_q(a)=mu(q)`. Squaring and summing rational-arc contributions yields the classical weights

`mu(q)^2 c_q(N)/phi(q)^2`

and hence the Hardy–Littlewood singular series.

So the complex singularities at roots of unity really do encode the correct positive main term. The missing step is not construction of that main term; it is uniform control of the remainder at the coefficient scale.

## 5. The exact pointwise obstruction is the signed minor arc

**[proved_lemma]** For a finite weighted prime exponential sum

`S_N(alpha)=sum_{n<=N} Lambda(n)e(alpha n)`, 

Fourier inversion gives the weighted Goldbach coefficient

`r_2(N)=int_0^1 S_N(alpha)^2 e(-N alpha) d alpha`.

The desired major-arc main term is of size `asymp N` for even `N`.

But Parseval gives

`int_0^1 |S_N(alpha)|^2 d alpha = sum_{n<=N} Lambda(n)^2 ~ N log N`.

Thus a positivity/absolute-value treatment of the minor arcs naturally loses a factor about `log N`, larger than the main term. The unweighted version shows the same mismatch:

`int |sum_{p<=N}e(alpha p)|^2 = pi(N) ~ N/log N`,

whereas the expected individual Goldbach count is only `~ N/log^2 N`.

**[open]** A pointwise estimate making the signed minor-arc integral smaller than the positive singular-series main term for every sufficiently large even `N` would essentially settle the large-`N` part of binary Goldbach. No such estimate is currently known.

## 6. Positive kernels: exact no-go for localization without smoothing

The tempting idea is to multiply by a nonnegative Fejér/Poisson-type kernel to suppress bad boundary regions.

**[proved_lemma] No nontrivial real positive window can both localize and preserve an individual coefficient exactly.** Fix `N`. Suppose a real integrable `W(t)` satisfies, for every analytic trigonometric polynomial

`A(t)=sum_{n>=0} a_n e^{int}`, `a_n>=0`,

`(1/2pi) int W(t)A(t)e^{-iNt}dt = a_N`.

Testing on the monomial `A(t)=e^{int}` gives

`W_hat(N-n)=delta_{nN}` for every `n>=0`.

Hence `W_hat(0)=1` and all negative Fourier coefficients vanish. Since `W` is real, all positive Fourier coefficients vanish too. Therefore `W=1` almost everywhere.

So every nontrivial nonnegative arc-localizing window necessarily replaces the individual coefficient by a convolution/smoothing in `N`. To recover the center coefficient one must deconvolve with signed weights or assume additional local regularity; either maneuver reintroduces the unresolved pointwise problem.

**[refuted]** `|P(re^{it})|^2` does give a nonnegative integrand, but its Fourier coefficients count prime **differences** `p-q`, not sums `p+q`. Replacing it by `P(re^{it})^2 e^{-iNt}` restores sums but loses positivity.

**[refuted]** A naive moment/Herglotz route also fails. For the shifted even ordered Goldbach counts

`b_m=r_P(2m+4)=[1,1,2,3,2,3,4,4,...]`,

the leading `3x3` Hankel matrix

`[[1,1,2],[1,2,3],[2,3,2]]`

has determinant `-3`. Therefore this sequence is not even a Hamburger moment sequence, so a direct positive-measure moment representation is impossible.

## 7. Why `log zeta` does not bypass the additive problem

**[proved_lemma]** `log zeta(s)=sum_{p,k>=1} p^{-ks}/k` and `-zeta'/zeta(s)=sum Lambda(n)n^{-s}` are multiplicative Dirichlet-series objects. Multiplying them naturally encodes products of integers, not additive sums of prime values.

The useful additive connection is instead

`Psi(e^{-t}) = (1/(2pi i)) int Gamma(s)(-zeta'(s)/zeta(s)) t^{-s} ds`,

initially for `t>0`. Moving the contour yields the PNT main term and zeta-zero contributions, so it gives excellent radial or smoothed information.

However an individual additive coefficient requires the full Fourier/circle variable. Near rational phases `a/q`, primes in residue classes modulo `q` enter, so Dirichlet `L(s,chi)` and uniformity in `q` are unavoidable. `zeta(s)` alone only sees the principal radial direction and cannot encode all rational-arc arithmetic uniformly.

**[open]** Even perfect knowledge of the Riemann zeta function on the critical strip would not by itself supply the missing pointwise binary minor-arc cancellation; one needs the full additive Fourier problem, including arithmetic progressions and minor arcs.

## 8. Prime-power contamination in the von Mangoldt formulation

**[proved_lemma]** Positivity of `psi_2(N)` alone is weaker than Goldbach because the summands may be proper prime powers.

If an even `N` has no prime+prime representation, every nonzero term has at least one proper prime power. Let

`Q(x)=sum_{p^k<=x, k>=2} Lambda(p^k)`.

Using `theta(y)=O(y)`,

`Q(x)<=sum_{k>=2}theta(x^(1/k))=O(sqrt x)`.

Therefore in the absence of a prime+prime representation,

`psi_2(N)=O(sqrt N log N)`.

So a pointwise lower bound `psi_2(N)>C sqrt(N)log N` with effective sufficiently large `C` would force an actual prime+prime representation. Existing zeta/generating-function results give `~N` only on average/smoothed or outside exceptional sets, not for every `N`.

## 9. Literature most directly relevant to the obstruction

**[literature]** Alessandro Languasco and Alessandro Zaccagnini, *A Cesàro Average of Goldbach numbers*, arXiv:1206.0251, submitted 2012-06-01; Forum Mathematicum 27(4) (2015), 1945–1960; DOI `10.1515/forum-2012-0100`; https://arxiv.org/abs/1206.0251 . For `k>1` they obtain an explicit Cesàro-weighted formula with main term, single- and double-zeta-zero sums, and `O_k(N^{1/2})`. It is intrinsically smoothed.

**[literature]** Gautami Bhowmik and Jan-Christoph Schlage-Puchta, *Mean representation number of integers as the sum of primes*, arXiv:0806.3295; Nagoya Math. J. 200 (2010), 27–33; DOI `10.1215/00277630-2010-010`; https://arxiv.org/abs/0806.3295 . Theorem 1.1 under RH gives the summatory formula `x^2/2+H(x)+O(x log^5 x)` and an `Omega(x log log x)` oscillation lower bound.

**[literature]** Gautami Bhowmik and Jan-Christoph Schlage-Puchta, *Meromorphic continuation of the Goldbach generating function*, arXiv:1002.4806; Funct. Approx. Comment. Math. 45(1) (2011), 43–53; DOI `10.7169/facm/1317045230`; https://arxiv.org/abs/1002.4806 . Their Theorem 2 gives conditional natural-boundary information for the Dirichlet series `Phi_2(s)=sum G_2(n)n^{-s}` and derives summatory Omega behavior; this is analytic information about averages/error oscillations, not individual positivity.

**[literature]** Gautami Bhowmik, Olivier Ramaré, Jan-Christoph Schlage-Puchta, *Tauberian Oscillation Theorems and the Distribution of Goldbach numbers*, J. Théor. Nombres Bordeaux 28(2) (2016), 291–299; DOI `10.5802/jtnb.940`; https://jtnb.centre-mersenne.org/articles/10.5802/jtnb.940/ . Theorem 1.2 is a localized Tauberian oscillation theorem; Proposition 1.4 and Corollary 1.5 give large positive and negative oscillations for Goldbach summatory errors. This illustrates that boundary singularities naturally yield average/oscillation information rather than coefficientwise positivity.

**[literature]** János Pintz, *A new explicit formula in the additive theory of primes with applications I. The explicit formula for the Goldbach problem and the Generalized Twin Prime Problem*, Acta Arith. 210 (2023), 53–94; DOI `10.4064/aa220728-31-3`; preprint arXiv:1804.05561; https://arxiv.org/abs/1804.05561 . The paper makes major arcs much larger and tracks generalized exceptional zeros; its published abstract explicitly notes that the formula need not itself be an asymptotic.

**[literature]** János Pintz, *A new explicit formula in the additive theory of primes with applications II. The exceptional set in Goldbach's problem*, arXiv:1804.09084 (2018); https://arxiv.org/abs/1804.09084 . It proves `E(X)<X^0.72` for sufficiently large `X`. Such a bound is compatible with infinitely many sparse exceptions.

**[literature]** Keith Billington, Maddie Cheng, Jordan Schettler, Ade Irma Suriajaya, *The Average Number of Goldbach Representations and Zero-Free Regions of the Riemann Zeta Function*, arXiv:2306.09102; Int. J. Number Theory 21(2) (2025), 289–316; DOI `10.1142/S1793042125500150`; https://arxiv.org/abs/2306.09102 . Their average and exponentially smoothed formulas connect Goldbach average errors to zero-free regions of zeta.

**[literature — current, directly decisive for G22]** Gautami Bhowmik and Lasse Grimmelt, *The exceptional set of the Goldbach problem*, arXiv:2607.27282, first posted 2026-07-29 (v2/current metadata in August 2026; to appear in Analysis Mathematica); https://arxiv.org/abs/2607.27282 . Their equation (24) is the exact binary Fourier coefficient; equation (26) splits major/minor arcs. Their discussion shows that logarithmic major arcs already give

`r_M(N)=N * singular_series(N)+O(N exp(-c sqrt(log N)))`

for each individual `N`. Theorem 4 gets an almost-all result from a mean-square minor-arc estimate; Theorem 5 records the Montgomery–Vaughan power-saving exceptional set; Theorem 9 records Pintz's explicit major-arc formula. Their new work gives a fully explicit major-arc formula. This is current evidence that the unresolved step is the individual signed minor-arc defect, not the positive major-arc main term.

## 10. Stress-test checklist

- **Averaging:** **[refuted as proof route]** radial/Cesàro/exponential averages permit infinitely many sparse zero coefficients.
- **Parity:** **[proved_lemma]** exact even projection is available; obstruction remains.
- **Uniformity:** **[open]** fixed-rational singularities are understood; pointwise coefficient extraction requires uniform control over growing denominators and minor arcs.
- **Sign:** **[open]** the coefficient integral is signed/complex; taking absolute values is quantitatively too expensive in the binary problem.
- **Convergence:** **[proved_lemma]** infinite boundary sums must be handled by `r<1`, truncation, or justified Abel limits; formal `r=1` squaring/interchange is invalid.
- **Finite exceptions:** **[open]** exceptional-set density bounds do not imply the exceptional set is finite or bounded.
- **Prime powers:** **[proved_lemma]** `Psi^2` needs a lower bound exceeding the proper-prime-power contamination scale; positivity alone is insufficient.

## 11. Unresolved blockers / what a real breakthrough would have to supply

**[open] Blocker A — pointwise minor arcs.** Prove, for every sufficiently large even `N`, that the signed minor-arc contribution is strictly smaller in magnitude than the positive Hardy–Littlewood major-arc main term. This would be a genuine major breakthrough and is essentially the missing binary-circle-method step.

**[open] Blocker B — unsmoothing without hidden regularity.** Find a new theorem that converts positive smoothed/convolved Goldbach counts into positivity of every center coefficient **without** assuming monotonicity, local density, bounded gaps between positive coefficients, or another condition equivalent in strength to the desired conclusion. The positive-window no-go lemma shows that ordinary kernel localization cannot do this exactly.

**[open] Blocker C — new structure beyond zeta radial data.** Any `log zeta` route must somehow provide the rational-arc / Dirichlet-`L` uniformity and minor-arc cancellation that the ordinary circle method needs. Merely sharpening the radial `t->0+` expansion cannot eliminate sparse coefficient zeros.

## Final assessment

**[open]** No candidate breakthrough is claimed. The most useful result of G22 is a negative/diagnostic one: it identifies several precise places where an apparently positive analytic argument ceases to be pointwise. The current literature supports the same diagnosis. The coefficient-positivity formulation is exact, but the known analytic control is either radial, smoothed, averaged, or restricted to major arcs; none currently excludes an infinite sparse set of even zero coefficients.

Durable Local Shell session used for this task: `s_dac5ea22124a5e6e736b0452` (Goal mode enabled during the research run).
