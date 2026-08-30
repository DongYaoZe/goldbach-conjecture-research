# G22 Research Trace

## 2026-08-28 19:32 +08:00 — initialization
- Started NEW durable Local Shell logical session `s_dac5ea22124a5e6e736b0452`, active run `r_b3c5ba6bd7d638d14786bbf3`.
- Started Goal-mode plan for G22.
- First LWS bind attempt using PowerShell environment syntax was blocked by the tool safety layer and made no change.
- Retried with `cmd /d /c set PYTHONPATH=src&& python -m lws child-bind-session ...`; binding succeeded for child `goldbach-g22-260828`.
- Read `00_RESEARCH_PROTOCOL.md` and `tasks/G22.md`. Confirmed exclusive write scope `outputs/G22/`, no local Lean compilation, literature provenance requirements, and mandatory adversarial checks before any proof claim.
- Inspected shared `literature/`; it is empty, so no shared literature note was read. No other shared source note has yet been judged necessary.
- A first attempt to initialize this trace via `python -c` failed with a quoting/syntax error and made no trace file; switched to the Local Shell UTF-8 file writer.

## 2026-08-28 19:34 +08:00 — research framing
- Target formulation: with `P(z)=sum_{p prime} z^p`, the coefficient of `P(z)^2` at `z^N` is the ordered Goldbach representation count `r_2(N)=#{(p,q):p+q=N}`. Goldbach is exactly coefficient positivity `[z^N]P(z)^2>0` for every even `N>=4`.
- Primary danger identified: radial asymptotics or averaged boundary information for `P(z)` typically controls weighted sums of coefficients, not pointwise positivity; any Tauberian step that upgrades an average to every even coefficient must be checked for a hidden monotonicity/regularity assumption that `r_2(N)` does not have.


## 2026-08-28 19:36 +08:00 — ordinary generating function and Tauberian route
- Let `f(z)=sum_p z^p` for `|z|<1`. Then `f(z)^2=sum_N r_ord(N) z^N`, where `r_ord(N)` counts ordered prime pairs `(p,q)` with `p+q=N`.
- For unordered Goldbach partitions `Q_2(N)`, the exact identity is `2 sum_{k>2} Q_2(2k) z^(2k) = f(z)^2 + f(z^2)` (the `f(z^2)` term accounts for diagonal pairs `p=p`). This identity appears explicitly as Lemma 1 in Ljuben Mutafchiev, *Sampling Goldbach Numbers at Random*, arXiv:1508.04457 (2015), and in his earlier note on Goldbach partitions.
- By the prime number theorem and partial summation / Laplace-Abelian reasoning, as `t -> 0+`, `f(e^{-t}) ~ 1/(t log(1/t))`. Hence `f(e^{-t})^2 ~ 1/(t^2 log^2(1/t))`; the diagonal `f(e^{-2t})` is lower order by one factor `t^{-1}`.
- Hardy-Littlewood-Karamata therefore yields the correct *summatory* scale for Goldbach partitions from the nonnegative coefficients. This is an average theorem only; it has no mechanism to force each even coefficient to be positive.

### proved_lemma — radial Tauberian information plus nonnegativity cannot force all coefficients positive
Consider a nonnegative sequence supported on even indices, for example
`a_n = n/log^2 n` for even `n>=4`, `a_n=0` for odd `n`, and then modify it by setting `a_n=0` also for the infinite sparse even set `S={2^(2^j): j>=2}` (rounding to integers if desired).
The deleted total mass up to `x` is at most a geometric/superexponential tail dominated by `O(x/log^2 x)`, whereas the original partial sum is of order `x^2/log^2 x`. Thus deleting all terms on `S` changes the summatory asymptotic by `o(x^2/log^2 x)`. Abelian transfer then gives the same leading radial singularity of the generating function, despite infinitely many even zero coefficients.
Decision: any argument that uses only `f(r)^2` as `r->1-`, coefficient nonnegativity, and a standard one-sided Tauberian theorem cannot prove Goldbach. It would also prove the false statement for this countermodel.

## 2026-08-28 19:39 +08:00 — positive-kernel / Fourier inversion route
- Exact Cauchy/Fourier inversion is
  `r_ord(N) r^N = (1/2pi) integral_{-pi}^{pi} f(r e^{it})^2 e^{-iNt} dt`.
  Although the coefficient is nonnegative, the integrand is complex and undergoes cancellation. The phase factor needed to isolate the `N`-th coefficient destroys pointwise positivity.
- Trying `|f(r e^{it})|^2` produces a genuinely nonnegative integrand, but its Fourier coefficients count *differences* of primes: the coefficient at frequency `h` is `sum_{p-q=h} r^{p+q}`. This is a correlation for prime gaps, not Goldbach sums.
- Fejér/Poisson kernels smooth Fourier coefficients. For a Fejér kernel, the extracted quantity is a positive triangular average of nearby coefficients. A lower bound for that smoothed average does not imply the center coefficient is nonzero: neighboring positive coefficients can support the whole average while `r_ord(N)=0`.
- Exact isolation with the constant kernel still needs the oscillatory factor `e^{-iNt}`; hence there is no simultaneously positive integrand and exact coefficient extraction in this straightforward formulation.

### refuted candidate inequality
Candidate thought: use positivity of a kernel `K` to lower-bound `r_ord(N)` by a positive integral involving `K(t)|f(re^{it})|^2`. Refutation: `|f|^2` encodes differences, and replacing it by `f^2 e^{-iNt}` removes positivity. Any positive-kernel convolution that stays on the sum coefficients yields a weighted neighborhood, not the individual coefficient. No lower bound on a convolution alone controls the center without an additional local regularity/lower-density hypothesis, which is essentially new Goldbach information.

## 2026-08-28 19:42 +08:00 — von Mangoldt generating function and zeta linkage
- Define `Psi(z)=sum_{n>=1} Lambda(n) z^n`. Then `Psi(z)^2=sum_N psi_2(N) z^N`, where `psi_2(N)=sum_{m+m'=N} Lambda(m)Lambda(m')` counts weighted prime-power Goldbach representations.
- On the positive real axis, the PNT gives `Psi(e^{-t}) ~ 1/t`, hence `Psi(e^{-t})^2 ~ 1/t^2` and a Tauberian theorem gives `sum_{n<=x} psi_2(n) ~ x^2/2`. Again this is summatory.
- Mellin inversion connects this additive Laplace generating function to zeta:
  `Psi(e^{-t}) = (1/(2pi i)) int Gamma(s)(-zeta'(s)/zeta(s)) t^{-s} ds` for `t>0` (initially on a vertical line `Re s>1`). Moving contours produces main terms and zero contributions. Squaring controls a Laplace transform of the additive convolution, but pointwise inversion at coefficient `N` requires control for complex `t` / the full unit-circle frequency variable, not just `t>0`.
- This is where `log zeta` / `-zeta'/zeta` does not by itself solve the additive problem. `log zeta(s)=sum_{p,k} p^{-ks}/k` is multiplicative: the variable is `log p`, and products of Dirichlet series encode products of integers. Goldbach needs addition of the *prime values themselves*. To recover additive information one must pass through the ordinary/Laplace generating function and Fourier/circle-method analysis.

## 2026-08-28 19:46 +08:00 — literature checkpoint
Primary/near-primary sources located and checked:
1. Alessandro Languasco, Alessandro Zaccagnini, *A Cesàro Average of Goldbach numbers*, arXiv:1206.0251 (submitted 2012-06-01); Forum Mathematicum 27(4) (2015), 1945-1960, DOI 10.1515/forum-2012-0100. URL: https://arxiv.org/abs/1206.0251 . Main displayed theorem/abstract: for `k>1`, a Cesàro-weighted sum of `r_G(n)=sum_{m1+m2=n}Lambda(m1)Lambda(m2)` equals an explicit `N^2/Gamma(k+3)` term plus single- and double-zeta-zero sums and `O_k(N^{1/2})`. This is highly smoothed and therefore does not imply individual coefficient positivity.
2. Gautami Bhowmik, Jan-Christoph Schlage-Puchta, *Mean representation number of integers as the sum of primes*, arXiv:0806.3295 (2008; revised 2010), Nagoya Math. J. 200 (2010), 27-33, DOI 10.1215/00277630-2010-010. Theorem 1.1 (paper numbering) under RH: `sum_{n<=x}G(n)=x^2/2+H(x)+O(x log^5 x)` and an `Omega(x log log x)` lower oscillation scale. URL: https://arxiv.org/abs/0806.3295 . This shows even very sharp average formulas still have nontrivial oscillation and remain summatory.
3. Gautami Bhowmik, Jan-Christoph Schlage-Puchta, *Meromorphic continuation of the Goldbach generating function*, arXiv:1002.4806 (2010); Functiones et Approximatio Commentarii Mathematici 45(1) (2011), 43-53, DOI 10.7169/facm/1317045230. URL: https://arxiv.org/abs/1002.4806 . Their `Phi_r(s)=sum_n G_r(n)n^{-s}` is a Dirichlet series of Goldbach representation counts. Theorem 2 states, among other things, that under RH plus a zero-independence conjecture the line `Re s=1` is a natural boundary for `Phi_2`; under RH it has specified singularities and the paper derives summatory Omega results. This analytic continuation theory concerns averages/error oscillation, not coefficientwise positivity.
4. Gautami Bhowmik, Olivier Ramaré, Jan-Christoph Schlage-Puchta, *Tauberian Oscillation Theorems and the Distribution of Goldbach numbers*, Journal de Théorie des Nombres de Bordeaux 28(2) (2016), 291-299, DOI 10.5802/jtnb.940. URL: https://jtnb.centre-mersenne.org/articles/10.5802/jtnb.940/ . Theorem 1.2 is a localized Tauberian oscillation theorem; Proposition 1.4 and Corollary 1.5 apply it to Goldbach summatory errors, obtaining large positive and negative oscillations (e.g. `Delta_2(x)=Omega_+-(x)`). The PDF theorem pages were visually checked. This directly warns that boundary singularities yield oscillation/localized measure statements rather than pointwise positivity.
5. János Pintz, *A new explicit formula in the additive theory of primes with applications I. The explicit formula for the Goldbach problem and the Generalized Twin Prime Problem*, Acta Arithmetica 210 (2023), 53-94, DOI 10.4064/aa220728-31-3; preprint arXiv:1804.05561 (2018). URL: https://arxiv.org/abs/1804.05561 . The paper gives an approximative formula for the *major-arc contribution* with large major arcs and possible generalized exceptional zeros. The published abstract explicitly says the formula need not be an asymptotic. This confirms that controlling major arcs alone does not give every Goldbach coefficient.
6. János Pintz, *A new explicit formula in the additive theory of primes with applications II. The exceptional set in Goldbach's problem*, arXiv:1804.09084 (2018). URL: https://arxiv.org/abs/1804.09084 . Abstract: the exceptional-count bound `E(X)<X^0.72` for sufficiently large `X`, using Part I's major-arc formula. This is strong almost-all information but leaves a possible infinite sparse exceptional set—the exact failure mode that radial Tauberian data cannot exclude.
7. Keith Billington, Maddie Cheng, Jordan Schettler, Ade Irma Suriajaya, *The Average Number of Goldbach Representations and Zero-Free Regions of the Riemann Zeta Function*, arXiv:2306.09102 (2023), International Journal of Number Theory 21(2) (2025), 289-316, DOI 10.1142/S1793042125500150. URL: https://arxiv.org/abs/2306.09102 . Their results connect the error term in the *average* Goldbach formula to zero-free regions. A surfaced theorem statement uses the power-series generator `Psi(z)=sum Lambda(n)z^n`; Theorem 1 expresses `sum_{n<=N}psi_2(n)` through zeta zeros plus an integral error, while Theorem 3 gives a smoothed exponential average `sum_n psi_2(n)e^{-n/N}=N^2+error` under a zero-free region. Again, all conclusions are average/smoothed.

Decision after literature pass: the established generating-function/Tauberian literature is explicitly about averages, smoothed averages, meromorphic continuation, and oscillation. The strongest current major-arc work still leaves an exceptional set. No located theorem upgrades radial or smoothed positivity to `psi_2(N)>0` for every even `N`.


## 2026-08-28 19:51 +08:00 — natural-boundary check for the prime ordinary generating function
- Standard literature theorem used: Pólya-Carlson says a power series with integer coefficients and radius of convergence 1 is either rational or has the unit circle as a natural boundary. A modern statement is in Tianlong Yu, *A multivariate version of Polya-Carlson theorem*, arXiv:2312.00428 (2023), whose abstract states the classical theorem; historical originals are G. Pólya, *Über Potenzreihen mit ganzzahligen Koeffizienten*, Math. Ann. 77 (1916), 497-513, and F. Carlson, *Über Potenzreihen mit ganzzahligen Koeffizienten*, Math. Z. 9 (1921), 1-13.
- Application to `f(z)=sum_p z^p`: coefficients are in `{0,1}` and radius is 1. If `f` were rational, its bounded coefficient sequence would satisfy a fixed linear recurrence and, because the recurrence state is a finite tuple of `{0,1}` values, would be eventually periodic. The prime indicator is not eventually periodic: choose a prime `p` beyond the alleged preperiod. If its residue class modulo a period `m` is eventually marked prime, then `p(1+m)` is a larger composite in the same residue class, contradiction. Thus `f` is nonrational, so the unit circle is a natural boundary.
- Consequence: direct analytic-combinatorics transfer based on finitely many isolated dominant singularities is unavailable for `f`. The natural boundary is consistent with the circle method picture: arithmetic singular behavior occurs densely / at all scales near roots of unity and cannot be collapsed to the single radial singularity at `z=1`.
- This is a structural obstruction, not a proof that no conceivable complex-analytic argument can work. Exact knowledge of `f` of course determines all coefficients; the point is that the *known coarse analytic behavior* near the boundary is insufficient for pointwise coefficient positivity.

## 2026-08-28 19:54 +08:00 — parity stress test
- Potential hidden issue: radial averages over all coefficients might conceal parity. For the exact prime series parity can be separated algebraically:
  `E(z)=(f(z)^2+f(-z)^2)/2 = sum_{N even} r_ord(N) z^N`.
  Since all primes except 2 are odd, `f(-r)=2r^2-f(r)`, so as `r->1-`, `f(-r)^2` has the same leading order as `f(r)^2`; hence `E(r)` has the expected even-subsequence radial singularity.
- Therefore parity filtering is not the missing step: even after projecting exactly onto the even coefficients, Tauberian information remains only summatory over the even subsequence. The sparse-zero countermodel can also be supported only on even indices, so it survives parity projection.

## 2026-08-28 19:56 +08:00 — quantitative minor-arc obstruction to positivity-by-absolute-values
- Use the finite weighted exponential sum `S_N(alpha)=sum_{n<=N} Lambda(n)e(alpha n)`. Exact coefficient extraction gives a weighted Goldbach count as an integral of `S_N(alpha)^2 e(-N alpha)` (with harmless endpoint/truncation conventions).
- The expected major-arc main term for even `N` has size `asymp N` times the singular series. But Parseval gives
  `int_0^1 |S_N(alpha)|^2 d alpha = sum_{n<=N} Lambda(n)^2 ~ N log N`.
  Thus replacing the minor-arc integral by its absolute value / a positive `L^2` bound loses a factor about `log N`, larger than the desired main term. The unweighted prime sum has the same mismatch: `int |sum_{p<=N} e(alpha p)|^2 = pi(N) ~ N/log N`, while a Goldbach representation count has expected size `N/log^2 N`.
- Decision: a positivity argument that removes phase by absolute values is quantitatively too weak at the binary level. One needs cancellation on minor arcs at roughly the missing logarithmic scale (and in practice more delicate uniform control). Positive kernels help by smoothing in `N`, but that is precisely an averaging operation and does not isolate one coefficient.

## 2026-08-28 20:00 +08:00 — why zeta alone cannot supply uniform boundary control
- Near the radial point `z=1`, Mellin inversion of `Psi(e^{-t})` uses `-zeta'/zeta` and gives the PNT main term plus zeta-zero corrections.
- Pointwise Goldbach inversion, however, samples `z` around the full circle. Neighborhoods of rational phases `alpha=a/q` are major arcs whose leading terms depend on primes in residue classes modulo `q`; the natural analytic objects are Dirichlet `L(s,chi)`, not only `zeta(s)`. This is exactly why modern major-arc formulas (e.g. Pintz 2023) track possible generalized exceptional zeros of Dirichlet L-functions.
- Therefore any claim that the behavior of `log zeta` near `s=1` alone determines every Goldbach coefficient suppresses the needed `q`-uniform arithmetic information. Even perfect radial zeta information would not control the full additive Fourier inversion.

## 2026-08-28 20:03 +08:00 — convergence and boundary-value stress test
- `f(z)` and `Psi(z)` are absolutely convergent only for `|z|<1`; the formal boundary sums `sum_p e(alpha p)` and `sum_n Lambda(n)e(alpha n)` do not converge absolutely and generally need truncation or Abel damping `r<1`.
- Any manipulation that sets `r=1`, squares an infinite prime exponential series, and interchanges summation/integration without a truncation/Abel-limit justification is invalid. All exact coefficient identities in this note are understood either as formal power-series identities, as absolutely convergent identities for `r<1`, or via finite exponential sums.

## 2026-08-28 20:05 +08:00 — finite-exception stress test
- A route proving `r_ord(N)>0` for all sufficiently large even `N`, together with a finite verified range, would suffice for Goldbach. None of the average results located supplies such a pointwise eventual theorem.
- An exceptional-set estimate `E(X)=o(X)` or even `E(X)<X^0.72` allows infinitely many exceptions (for example a super-sparse sequence). Hence it cannot be combined with finite computation to finish the conjecture unless one separately proves the exceptional set is bounded.


## 2026-08-28 20:10 +08:00 — attempted moment/Herglotz positivity route; finite counterexample
- Candidate idea: perhaps the even Goldbach coefficient sequence, after shifting, is a Hamburger/Stieltjes moment sequence. Then a positive-measure representation could force strict positivity of all moments and might supply a genuinely positive-kernel formulation.
- First local test attempt used `sympy` and failed because that package is not installed; no mathematical conclusion was drawn from that failure.
- Retried with a tiny dependency-free computation. For `b_m = r_ord(2m+4)`, the first values are
  `[1,1,2,3,2,3,4,4,4,5,6,5,...]`.
  The leading `3x3` Hankel matrix is
  `[[1,1,2],[1,2,3],[2,3,2]]`, with determinant `-3`.
- A Hamburger moment sequence must have all Hankel quadratic forms positive semidefinite; this negative determinant refutes the simple moment-sequence hypothesis already at size 3. (A Stieltjes moment sequence is even more restrictive.)
- Status: `refuted` for the naive moment/Hankel-positive representation of the shifted even Goldbach counts. This does not rule out every nonlinear transformation, but it removes a direct route from positive-measure moment theory.


## 2026-08-28 20:13 +08:00 — current-literature update (July/August 2026)
- Located a directly material current preprint: Gautami Bhowmik and Lasse Grimmelt, *The exceptional set of the Goldbach problem*, arXiv:2607.27282, first posted 2026-07-29; current search metadata shows v2 dated 2026-07-31 / a correction notice dated 2026-08-13 and “to appear in Analysis Mathematica”. URL: https://arxiv.org/abs/2607.27282 .
- This source explicitly states that the binary Goldbach problem remains unanswered. It rewrites the weighted representation function as the exact Fourier coefficient
  `r_2(N)=int_0^1 S(alpha)^2 e(-alpha N) d alpha` (their equation (24)), then splits it into major and minor arcs (equation (26)).
- Their survey derivation records that for logarithmic-size major arcs the major-arc contribution already recovers, unconditionally and for every individual `N`,
  `r_M(N)=N * singular_series(N) + O(N exp(-c sqrt(log N)))`.
  Thus the positive Hardy-Littlewood main term itself is not the unresolved step.
- Theorem 4 in the paper (Chudakov/van der Corput/Estermann) obtains only an almost-all conclusion because the minor-arc term is controlled in *mean square* over `N`; Chebyshev then removes all but `O_A(X log^{-A}X)` exceptions. Theorem 5 records the Montgomery-Vaughan power-saving exceptional-set result. Theorem 9 records Pintz's explicit major-arc formula with generalized exceptional zeros. The authors' new contribution is a fully explicit smooth major-arc formula and a result relating sparse Hardy-Littlewood information to non-existence of exceptional zeros.
- This current paper sharply validates the G22 diagnosis: coefficient positivity is blocked by pointwise control of the signed minor-arc defect, not by lack of a positive major-arc term. Averaging in `N` makes Parseval/Bessel/mean-square tools effective; removing that averaging is exactly the unsolved binary step.


## 2026-08-28 20:18 +08:00 — rational-boundary asymptotics and the singular series
- For fixed coprime integers `a,q`, split the prime series by residue classes modulo `q`. The prime number theorem in arithmetic progressions for fixed `q` gives
  `sum_{p == b mod q} r^p ~ f(r)/phi(q)` for each reduced residue `b` as `r->1-`.
  Therefore
  `f(r e(a/q)) ~ (c_q(a)/phi(q)) f(r)`, where `c_q(a)=sum_{(b,q)=1} e(ab/q)` is the Ramanujan sum; for `(a,q)=1`, `c_q(a)=mu(q)`.
- Squaring these fixed-rational local models and summing the rational-arc contributions produces the classical Hardy-Littlewood singular-series weights `mu(q)^2 c_q(N)/phi(q)^2`. For even `N` their full sum is positive.
- This shows that complex singular behavior at roots of unity *does* encode the right positive main term. The failure is the passage from fixed `q` local asymptotics to a coefficient at scale `N`: one needs uniform estimates on neighborhoods of rational points with denominators growing with `N` plus a pointwise bound for the remaining minor arcs. Fixed-`q` asymptotics, or even logarithmic-range major arcs, do not control the signed minor-arc coefficient.

### proved_lemma — no nontrivial positive arc window can both localize and preserve one coefficient exactly
Fix `N`. Let `W(t)` be a real integrable window and suppose that for every analytic trigonometric polynomial `A(t)=sum_{n>=0} a_n e^{int}` with `a_n>=0`,
`(1/2pi) int W(t) A(t)e^{-iNt}dt = a_N`.
Testing this identity on the single monomials `A(t)=e^{int}` (allowed because their coefficient sequence is nonnegative) gives Fourier conditions
`W_hat(N-n)=delta_{nN}` for all `n>=0`.
As `n` ranges over all nonnegative integers, these conditions give `W_hat(0)=1` and `W_hat(k)=0` for every negative integer `k` and for positive `k<=N`. Since `W` is real, `W_hat(-k)=conj(W_hat(k))`, so all positive Fourier coefficients vanish as well. Hence `W=1` almost everywhere.
- Consequence: any real nonnegative window that genuinely localizes to major arcs necessarily changes the extracted object into a convolution/smoothing of coefficients. Exact coefficient preservation forces the trivial constant window, which offers no localization and leaves the oscillatory phase problem untouched.
- This supplies a rigorous “uncertainty/positivity” obstruction to the most direct positive-kernel strategy. To unsmooth a localized positive-kernel estimate one must deconvolve with signed weights or add local regularity information; either step reintroduces the unresolved pointwise problem.


## 2026-08-28 20:23 +08:00 — prime-power contamination stress test for `Psi(z)^2`
- `Psi(z)^2` uses the von Mangoldt function and therefore counts prime powers as well as primes. Mere positivity of `psi_2(N)` is not logically equivalent to Goldbach.
- If an even `N` had no prime+prime representation, every nonzero term in `psi_2(N)` would have at least one summand equal to a proper prime power `p^k`, `k>=2`.
- Let `Q(x)=sum_{p^k<=x, k>=2} Lambda(p^k)`. Using a Chebyshev/PNT-size bound `theta(y)=O(y)`,
  `Q(x) <= sum_{k>=2} theta(x^(1/k)) = O(sqrt(x))`.
  Since the other Mangoldt factor is at most `log N`, a no-Goldbach integer satisfies the crude bound
  `psi_2(N) = O(sqrt(N) log N)`.
- Therefore a *pointwise* lower bound `psi_2(N) >> N` (or merely `> C sqrt(N) log N` with an effective sufficiently large constant) would force a genuine prime+prime representation for large `N`. Existing zeta/generating-function results provide such size only on average/smoothed or outside exceptional sets, not for every `N`.
- For the pure prime series `f(z)^2` there is no prime-power contamination, so this issue is specific to the convenient `-zeta'/zeta` linkage.


## 2026-08-28 20:30 +08:00 — final synthesis checkpoint
- Wrote `outputs/G22/RESULT.md` with claim-status labels, literature provenance, stress tests, and unresolved blockers.
- Independently computed SHA-256 with `Get-FileHash`: `2932b49877ef00099643c183e61f99cc02b592b9538a1a7730b1adef28d5f49f`. This matches the hash returned by the UTF-8 file writer.
- Inspected LWS CLI help. `child-complete` requires `child_task_id` and `--completion-ref`; the intended completion reference is `sha256:2932b49877ef00099643c183e61f99cc02b592b9538a1a7730b1adef28d5f49f`.
- No Goldbach proof is claimed. Final status is diagnostic/open: positive major-arc and Tauberian information do not currently control individual signed minor arcs / unsmoothed coefficients.


## 2026-08-28 20:32 +08:00 — LWS completion
- Executed `lws child-complete goldbach-g22-260828 --completion-ref sha256:2932b49877ef00099643c183e61f99cc02b592b9538a1a7730b1adef28d5f49f --json`.
- LWS returned `durable_task_status: completed`, `legacy_task_state: COMPLETED`, generation 1, protocol revision 4.
- This completion was issued only after both required files existed and the RESULT.md hash had been independently verified.
