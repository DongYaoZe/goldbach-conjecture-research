# G16 TRACE

## 2026-08-28 19:25 +08 — initialization
- Durable logical session started: `s_79305520b34283a1bc912b1f`; active run: `r_6495726c462b71832115a544`.
- Goal mode plan created for smoothed binary Goldbach localization analysis.
- LWS binding command executed successfully from `D:\Documents\tools\localshell-web-supervisor`:
  `$env:PYTHONPATH='src'; python -m lws child-bind-session goldbach-g16-260828 --session-id s_79305520b34283a1bc912b1f`
- Write scope enforced: only `outputs\G16`.
- Lean/local formal compilation will not be run.

## 2026-08-28 19:27 +08 — protocol/task read and scope decision
- Read `00_RESEARCH_PROTOCOL.md` and `tasks/G16.md` in full. The task itself names no additional shared note as required, so I did not open unrelated child outputs or synthesis files.
- Protocol item 1 asks children to record activity also in `audit/ACTIVITY.jsonl`, but the user-specific G16 instruction explicitly forbids editing the shared audit log and restricts writes to `outputs/G16`; therefore the stricter child instruction controls and all chronology is kept only here.
- Split the mathematical problem into two non-equivalent smoothing axes:
  1. **target smoothing**: average the Goldbach representation function over nearby totals `m` near a target `N`; positivity says some nearby total is Goldbach, not necessarily `N`;
  2. **summand smoothing at fixed total**: keep `a+b=N` exact but insert a nonnegative weight in `a/N` (or `(a-N/2)/H`); positivity would directly imply a representation of exactly `N`, but does not smooth the difficult Fourier coefficient in the total variable.
  This distinction is the central localization issue to stress-test.

## 2026-08-28 19:31 +08 — first primary-literature pass
- Alessandro Languasco and Alessandro Zaccagnini, **“A Cesàro Average of Goldbach numbers”**, arXiv:1206.0251 (submitted 2012-06-01), Forum Mathematicum 27 (2015), 1945–1960, DOI `10.1515/forum-2012-0100`. For `k>1` they obtain an unconditional explicit formula for the positive Cesàro target-average `sum_{n<=N} r_G(n)(1-n/N)^k/Gamma(k+1)` with an `O_k(N^{1/2})` remainder plus explicit zeta-zero terms. This is extremely strong smoothing, but it averages totals from 1 to N and has no exact-N localization.
- Languasco and Zaccagnini, **“Cesàro average in short intervals for Goldbach numbers”**, arXiv:1606.00869 (submitted 2016-06-02), Proc. AMS 145 (2017), 4175–4186, DOI `10.1090/proc/13645`. This moves the same Cesàro philosophy to short target intervals; it is directly relevant to the localization scale and will be inspected further if its hypotheses/error scale are needed.
- Daniel A. Goldston and Ade Irma Suriajaya, **“On a Smoothed Average of the Number of Goldbach Representations”**, arXiv:2306.04807v1 (2023-06-07; manuscript dated 2023-06-09), book chapter in *Number Theory in Memory of Eduard Wirsing* (2023), pp.145–156, DOI `10.1007/978-3-031-31617-3_10`. Their positive exponential target weight is `F_q(N)=sum_{q|n} psi_2(n)e^{-n/N}`. Theorem 1 (under GRH for Dirichlet L-functions mod q) gives `F_q(N)=F(N)/phi(q)+O(N log N log q)` and, for q=1 under RH, `F(N)=N^2-2 sum_rho Gamma(rho)N^{rho+1}+O(N)`.
- Important distinction from that paper: Section 4 “Transition from F_q(N) to G_q(N)” removes the **global exponential weight from an average up to N**, using the exact coefficient kernel `I_N(1/z)` and Gallagher-type mean-square estimates. This does *not* extract the single coefficient `psi_2(N)`. Thus “smoothing can be removed” there is Tauberian/Fourier recovery of a cumulative average, not a route to pointwise Goldbach.
- Current primary preprint: Andrés Chirre and Markus Valås Hagen, **“On Goldbach numbers in short intervals”**, arXiv:2512.23534v1 (2025-12-29), arXiv DOI `10.48550/arXiv.2512.23534`. Assuming RH, for every `x>=2` there is at least one even Goldbach number in `(x, x+123 log^2 x]`. This is strong evidence for the scale gap: even under RH, current guaranteed target-localization is a growing interval, not a singleton.


## 2026-08-28 19:42 +08 — exact Cesàro theorem and convergence barrier checked
- Inspected the primary PDF of Languasco–Zaccagnini, *A Cesàro Average of Goldbach numbers* (arXiv:1206.0251), Theorem 1. For every positive integer `N` and `k>1`, with `r_G(n)=sum_{m1+m2=n} Lambda(m1)Lambda(m2)`, they prove unconditionally
  `sum_{n<=N} r_G(n)(1-n/N)^k/Gamma(k+1)`
  `= N^2/Gamma(k+3) - 2 sum_rho Gamma(rho) N^(rho+1)/Gamma(rho+k+2)`
  `  + sum_{rho1,rho2} Gamma(rho1)Gamma(rho2) N^(rho1+rho2)/Gamma(rho1+rho2+k+1) + O_k(N^(1/2))`.
- The paper explicitly remarks that the double zero series is absolutely convergent for `k>1/2`, while their proof needs `k>1`; more importantly, their line-integral argument cannot remove the Cesàro factor: at `k=0` absolute convergence of the relevant integral is not clear. They state that an `O(N)` result at `k=0` under RH would be beyond the present method. This is a direct convergence/localization barrier, not merely a cosmetic choice of weight.
- Observation: for the endpoint target `n=N`, the Cesàro coefficient `(1-n/N)^k` is exactly zero. Therefore positivity of this global average literally gives no direct positive mass to the coefficient one wants at the endpoint. Even a very small `O(N^(1/2))` remainder is analytically strong yet logically useless for exact endpoint localization without an independent unsmoothing argument.

## 2026-08-28 19:46 +08 — positive compact local weight: triangular/Fejér kernel
- Candidate local weight on the integer target variable: for integer `H>=1`, `t_H(j)=H-|j|` for `|j|<=H` and zero otherwise. It is nonnegative and compactly supported. Its exact Fourier identity is
  `sum_{j=-H}^H (H-|j|) e(j alpha) = |sum_{r=1}^H e(r alpha)|^2`,
  up to the zero endpoint terms, so the Fourier kernel is nonnegative and satisfies the standard decay bound `<= min(H^2, ||alpha||^{-2})`.
- This explains why the symmetric triangular weight in the short-interval Languasco–Zaccagnini paper is especially circle-method friendly: physical-space positivity and a squared Dirichlet/Fejér kernel are simultaneously available.
- For an even target `N`, an even-offset version avoids wasting positivity on odd totals: `w_H(2j)=(1-|j|/H)_+`, `w_H(2j+1)=0`. Its Fourier transform is the normalized Fejér kernel at frequency `2 alpha`: `(1/H)|sum_{r=0}^{H-1} e(2r alpha)|^2 >=0`, with bound `min(H, 1/(H||2alpha||^2))`. This identity is algebraic and will be sanity-checked numerically below. The shifted major arc at `alpha=1/2` must then be treated explicitly; I am *not* importing the short-interval theorem unchanged to this parity-restricted kernel without such a re-analysis.

## 2026-08-28 19:51 +08 — short-interval theorem and localization scale
- Primary source checked: Alessandro Languasco & Alessandro Zaccagnini, *Cesàro average in short intervals for Goldbach numbers*, arXiv:1606.00869, Proc. AMS 145 (2017), 4175–4186, DOI `10.1090/proc/13645`.
- Under RH, their Theorem 1 evaluates the symmetric triangular target-average
  `A_H(N)=sum_{n=N-H}^{N+H} R(n)(1-|n-N|/H)`
  as `HN` plus an explicit zeta-zero term and error
  `O( N log^2(2N/H) + H (log N)^2 log(2H) )`, uniformly for integers `1<=H<=N` (with the theorem's stated conventions). They bound the zero term under RH by `O(H N^(1/2)(log N)^2 + N)`.
- Dividing all quoted errors by the main scale `HN` gives, schematically,
  `log^2(2N/H)/H + (log N)^2 log(2H)/N + (log N)^2/sqrt(N) + 1/H`.
  Hence, as a direct consequence of the displayed theorem and zero bound, if `H/log^2(2N/H) -> infinity`, then `A_H(N)=HN(1+o(1))` under RH. This is a rigorous conditional asymptotic for the *smoothed target average*, not a pointwise Goldbach theorem.
- At `H=O(1)`, the first error/main ratio is `~log^2 N`, so this theorem becomes much weaker than the positive main term. This is a concrete localization wall: the error contains an `N log^2(2N/H)` term that does not shrink with `H`, whereas the main term is only `HN`.
- Theorem 2 and Lemma 5 of the same paper identify a second uniformity loss. For the full symmetric triangular window the Fourier kernel is exactly the Fejér square and has `||alpha||^{-2}` tail; for a truncated/partial window needed in partial summation, their bound degrades to `H min(H,1/||alpha||)` and they explicitly say this estimate is essentially optimal in the relevant range. Consequently their removal of an auxiliary exponential weight is efficient only in a restricted H-range. This supports the interpretation that localization/unsmoothing, not positivity itself, is the bottleneck.

## 2026-08-28 19:58 +08 — abstract positivity-only localization lemma
- **Proved lemma (logical, no number theory):** Let `a_m>=0` be a finitely supported (or locally finite) nonnegative sequence and fix `N`. Consider any finite/countable family of nonnegative finite-support weights `w_j`. If every `w_j` has some positive coefficient at an index `m != N`, then the statements `sum_m w_j(m)a_m>0` for all `j` do **not** logically imply `a_N>0`.
  Proof: set `a_N=0` and set `a_m=1` for every `m != N` that appears in the off-target support of any weight. Then every weighted sum is positive while `a_N=0`. (For the actual locally finite target windows, each sum is finite.)
- Corollary for approximate identities: even if `w_H` concentrates at `N` as a parameter tends to a delta, strict positivity of every smoothed sum still does not imply `a_N>0`; the positive mass may come from a neighboring coefficient while the smoothed value tends to zero. A quantitative lower bound separated from the total possible off-target contribution is required.
- Quantitative tail criterion: if `S=sum_m w(m)a_m >= L`, `w(N)>0`, and one has explicit upper bounds `a_m<=U_m` for all `m!=N`, then `a_N>0` follows whenever `L > sum_{m!=N} w(m)U_m`. This is tautologically rigorous, but it displays the tradeoff: broad smoothing makes circle-method error small while making the off-target tail large; delta localization kills the tail but restores the original hard pointwise coefficient.

## 2026-08-28 20:03 +08 — fixed-total summand smoothing and a different barrier
- To preserve the exact target, one can instead smooth the *summands*: for a nonnegative smooth compact weight `v`, define
  `R_v(N)=sum_{a+b=N} Lambda(a)Lambda(b) v(a/N)v(b/N)`.
  If `R_v(N)` can be shown positive by an amount exceeding prime-power contamination, then it concerns exactly the total `N`; there is no target-localization gap.
- Circle identity: with `S_v(alpha)=sum_n Lambda(n)v(n/N)e(n alpha)`, one has exactly
  `R_v(N)=int_0^1 S_v(alpha)^2 e(-N alpha) d alpha`.
  Smoothness of `v` helps endpoint transforms and major-arc analysis, but it does not add an independent averaging variable to the binary minor arcs.
- **Proved obstruction to the naive absolute/L2 minor-arc strategy:**
  `|int_minor S_v(alpha)^2 e(-N alpha)d alpha| <= int_minor |S_v(alpha)|^2 d alpha <= int_0^1 |S_v(alpha)|^2 d alpha = sum_n Lambda(n)^2 v(n/N)^2` by Parseval.
  If `v` is bounded below on an interval of positive relative length, the prime number theorem/partial summation gives this second moment of order `N log N`; a Hardy–Littlewood major-arc main term for an admissible even `N` is only of order `N`. Thus the raw L2 estimate misses by a logarithm. A smooth positive summand weight alone does not beat the binary minor-arc/parity obstruction. This does not rule out subtler cancellation methods; it refutes only the tempting “smooth v + Parseval is enough” bridge.

## 2026-08-28 20:08 +08 — prime powers and parity stress test
- Literature formulas using `Lambda*Lambda` count prime powers, not only primes. For an even `N`, mere positivity of `R(N)=sum_{a+b=N} Lambda(a)Lambda(b)` does **not** logically imply a two-prime representation: e.g. two odd nonprime prime powers can themselves sum to an even number.
- **Proved contamination bound:** let `Q(x)=sum_{p^k<=x,k>=2} log p`. Chebyshev's bound `theta(y)=O(y)` gives the square contribution `O(sqrt(x))`; the exponents `k>=3` contribute `O(x^(1/3) log x)`, hence `Q(x)=O(sqrt(x))`. For a fixed total `N`, all terms with at least one nonprime prime power are therefore bounded by `O(sqrt(N) log N)` (factor two for the two coordinates, with harmless double counting), since the other von Mangoldt factor is at most `log N`.
- Consequently a pointwise lower bound `R(N) >> N` with a sufficiently explicit margin would overwhelm prime-power contamination, but **strict positivity alone does not**. Any proposed positivity argument must make this subtraction explicit.
- Target averaging over all integers also mixes odd totals. A parity-restricted target weight (even offsets around an even N), or a direct primes-only theta formulation, is needed before interpreting positive averaged mass as a nearby even Goldbach representation. The recent Chirre–Hagen paper works primes-only and notes that passing from `psi` to `theta` in short intervals is delicate.

## 2026-08-28 20:13 +08 — current localization benchmark and finite exceptions
- Primary preprint checked: Andrés Chirre & Markus Valås Hagen, *On Goldbach numbers in short intervals*, arXiv:2512.23534v1 (submitted 2025-12-29), arXiv DOI `10.48550/arXiv.2512.23534`. Assuming RH, Theorem 1 proves that for every `x>=2` there is a Goldbach number (sum of two odd primes) in `(x, x+123 log^2 x]`.
- Their introduction emphasizes that, conditionally on RH, the `log^2 x` order of the interval has not been improved to a smaller order by the classical methods; exact Goldbach would correspond to localization on the even lattice at width 2.
- Their proof obtains the asymptotic contradiction only above a very large explicit threshold and then invokes known finite Goldbach verification up to `4*10^18` to cover the remaining range. This is a useful stress-test lesson: even a successful asymptotic localization theorem must separately close finite exceptions.

## 2026-08-28 20:16 +08 — ranking the positive weights (decision)
- There is no meaningful single “strongest weight” without specifying whether one optimizes the analytic remainder or spatial localization.
- **Strongest global explicit formula among the positive weights surveyed:** the Cesàro cutoff `(1-n/N)^k_+`, `k>1`, because Languasco–Zaccagnini obtain an unconditional explicit zero formula with `O_k(N^(1/2))`. Its localization is poor and its endpoint coefficient at `n=N` is zero.
- **Cleanest global transform:** exponential `e^{-n/N}`; Goldston–Suriajaya's Theorem 1 gives a strong RH/GRH smoothed formula and exact generating-function factorization. But the support is global. Their Section 4 transition removes the exponential only to recover a cumulative average, not the single coefficient `psi_2(N)`.
- **Best documented compromise for local positive detection:** symmetric triangular/Fejér target smoothing, because it is compactly supported, nonnegative, has a nonnegative squared Fourier kernel with quadratic tail, and has a published RH short-interval formula whose barrier is visible at `H~log^2 N`. This is the weight family I would prioritize for any further localization attempt.
- Higher-order compact B-splines / repeated convolutions of triangular weights have formally faster Fourier decay while remaining nonnegative, but they widen or soften physical-space localization. I found no theorem in the inspected primary sources showing that increasing the smoothness order removes the arithmetic `~N log^2(N/H)` barrier down to singleton scale. Treat this as a heuristic direction, not a breakthrough.

## 2026-08-28 20:21 +08 — modest numerical sanity check
- Ran a tiny Python check (no exhaustive Goldbach computation) for the exact triangular Fourier identity at `H=1,2,3,5,8` and five sample frequencies. Maximum floating errors were between `2.2e-16` and `7.1e-15`, consistent with the algebraic identity and guarding against a normalization/indexing mistake.
- Also instantiated the approximate-identity logical counterexample `a_N=0`, `a_{N+2}=1` with a positive off-target weight `1/H`: the smoothed values `1/2,1/4,1/8,1/16,1/32` stay strictly positive while tending to zero. This is only a sanity illustration of the proved abstract lemma, not computational evidence about Goldbach.

## 2026-08-28 20:23 +08 — freshness search
- Searched arXiv-focused web results for 2025–2026 papers specifically on smoothed binary Goldbach / Goldbach numbers in short intervals. The directly relevant current primary result surfaced was still Chirre–Hagen, arXiv:2512.23534 (2025-12-29); no later 2026 paper directly superseding its `123 log^2 x` RH interval result appeared in the search. I therefore use it as the current localization benchmark, while not claiming the search is a mathematically exhaustive bibliography.

## 2026-08-28 20:30 +08 — additional current smooth-weight literature and bibliographic correction
- A second focused search found a directly relevant recent preprint: Songlin Han, *The Error in a Smooth Weighted Prime Number Formula and Zero-free Regions for the Riemann Zeta Function*, arXiv:2505.23795v1, submitted 2025-05-26, arXiv DOI `10.48550/arXiv.2505.23795`, URL `https://arxiv.org/abs/2505.23795`. The paper studies exponential smooth weights and applies them to smooth weighted binary and k-Goldbach averages; its Theorem 1.2 relates the error size of the smooth weighted Goldbach average to zero-free regions of zeta. This reinforces that exponential smoothing can make the transform extremely tractable while still encoding global average information rather than a single exact Goldbach coefficient.
- Han cites the peer-reviewed Keith Billington, Maddie Cheng, Jordan Schettler & Ade Irma Suriajaya, *The Average Number of Goldbach Representations and Zero-Free Regions of the Riemann Zeta-Function*, International Journal of Number Theory 21(2) (2025), 289–316, DOI `10.1142/S1793042125500150`, arXiv:2306.09102. This work gives an unconditional Fujii-type average formula tied to zeta zero-free regions. It is background evidence that average-error strength is governed by prime-distribution information, not a mechanism for exact coefficient recovery.
- Bibliographic correction/clarification for Goldston–Suriajaya: arXiv metadata for `2306.04807` has only v1, submitted 2023-06-07, with journal reference *Number Theory in Memory of Eduard Wirsing* (2023), pp.145–156, DOI `10.1007/978-3-031-31617-3_10`. The experimental HTML currently displays an internal source date “March 22, 2026”; that is not an arXiv revision date. I therefore use the arXiv submission date and journal publication metadata in the final bibliography.

## 2026-08-28 20:34 +08 — exact H=1 and finite-difference localization observation
- The short-interval triangular family itself contains the unsmoothed coefficient: with `A_H(N)=sum_{|j|<=H}R(N+j)(1-|j|/H)`, one has exactly `A_1(N)=R(N)` because the endpoint weights at `j=+-1` vanish. Thus there is no logical mystery about how to “take H to 1”; the theorem is already formally valid there, but its error is `O(N log^2 N)`, much larger than the expected main size `N`. The obstruction is quantitative uniformity, not absence of a delta member in the family.
- For unnormalized triangular sums `B_H(N)=H A_H(N)=sum_{|j|<H}(H-|j|)R(N+j)`, the exact second finite difference in `H` is
  `B_{H+1}-2B_H+B_{H-1}=R(N+H)+R(N-H)` for `H>=1` (with the natural `B_0=0`). This extracts boundary shells, not the center; recovering the center is simply `B_1=R(N)`. Applying finite differences to asymptotic formulas does not improve matters unless their remainders have correspondingly strong *correlated* variation bounds. Independent `O(...)` error bounds can be amplified rather than canceled.
- The same issue is sharper for global Cesàro moments. Multiplying the normalized `k`-Cesàro average by `N^k` turns it into a discrete `k`-fold integral of the coefficient sequence; finite differencing can algebraically invert this, but an `O(N^(1/2))` remainder in the normalized average becomes an `O(N^(k+1/2))` uncertainty before differencing. Without derivative/difference control on that remainder, the apparently tiny global error cannot be used to recover one coefficient. This is another form of the smoothing/localization tradeoff.

## 2026-08-28 20:40 +08 — adversarial stress test of the proposed bridge
- **Hidden averaging:** refuted as a bridge. A positive target-smoothed sum certifies only that *some coefficient in its positive support* is nonzero. The abstract lemma supplies a countermodel with the center zero and every window positive. The only member of the triangular family whose support effectively collapses to the center is `H=1`, exactly where the analytic error loses dominance.
- **Parity:** broad windows over consecutive integers include odd totals. Since the binary Goldbach conjecture concerns even totals and `Lambda*Lambda` also sees prime powers, averaged positivity must not be interpreted as an even prime-prime representation without parity restriction and prime-power subtraction. The even-offset Fejér kernel is a clean candidate but would require redoing the major/minor-arc analysis at both `0` and `1/2`.
- **Uniformity:** the RH short-interval formula is formally uniform for `1<=H<=N`, but its *useful relative error* is not uniform as `H->1`: the key ratio is about `log^2(2N/H)/H`. Any attempt to pass from `H>>log^2 N` to `H=1` silently assumes exactly the missing uniform improvement.
- **Sign:** nonnegative physical weights do not make the circle-method integrand or the zeta-zero terms nonnegative. For fixed-total smoothing, `S_v(alpha)^2 e(-N alpha)` is oscillatory; for target Fejér smoothing, the Fourier kernel is nonnegative but multiplies an oscillatory coefficient integrand. Positivity may only be concluded after proving main term exceeds the absolute error; one may not discard oscillatory terms by sign.
- **Convergence:** the global `k`-Cesàro formula is proved by a method requiring `k>1`; the authors explicitly flag loss of absolute convergence in the attempted unsmoothed `k=0` passage. Therefore taking `k downarrow 0` or differentiating/inverting the smooth formula is not justified without new uniform convergence/error-variation estimates.
- **Finite exceptions:** any asymptotic positivity statement for sufficiently large `N` leaves a finite interval requiring independent rigorous verification. Chirre–Hagen explicitly combine their large-`x` RH argument with finite Goldbach verification. No finite computation performed here can replace this requirement.
- **Prime powers:** `Lambda*Lambda` positivity has an `O(sqrt(N) log N)` possible nonprime-power contamination at a fixed total. A proof must either work with a primes-only weight (`theta`-type convolution) or establish a lower bound exceeding this contamination.
- **Conclusion of stress test:** no surveyed positive smoothing family provides a rigorous implication “all sufficiently useful smoothed sums positive => `R_primes(N)>0` for this exact N” without an additional quantitative localization estimate that is essentially as hard as controlling the pointwise binary minor arcs.

## 2026-08-28 20:45 +08 — candidate escape routes and why none is presently closed
- Escape A: prove the triangular theorem with error `o(HN)` uniformly all the way to `H=1`. At `H=1` this would directly yield a pointwise asymptotic for `Lambda*Lambda`, hence (after `O(sqrt(N)log N)` contamination removal) Goldbach for all sufficiently large even N. This is precisely the missing breakthrough, not a consequence of smoothing.
- Escape B: retain broad `H` but supplement positivity with explicit off-center upper bounds strong enough that the center must carry mass. The quantitative tail criterion shows the required bound. Known broad averages have off-center expected mass of the same order as the whole smoothed main term, so crude upper bounds cannot isolate the center.
- Escape C: use positive summand smoothing at exact total. This removes target localization logically, but the binary minor-arc L2 bound is `~N log N` (or `~L log N` for a summand window of length `L`) against a main term of order `N` (or `L`). One needs a genuine arithmetic cancellation/log-saving, i.e. the classical binary parity/minor-arc difficulty in another guise.
- Escape D: deconvolve several broad positive kernels. Algebraic inversion necessarily uses signed combinations/high frequencies. Published error bounds are not controlled strongly enough under those finite differences/deconvolutions; the inversion amplifies the part smoothing was suppressing. No rigorous favorable error correlation was found in the surveyed sources.
- None of A–D is completed here. There is no candidate_breakthrough claim.

## 2026-08-28 20:55 +08 — final synthesis written
- Replaced the early `RESULT.md` placeholder with a 408-line self-contained conclusion. Final status is **open**; no Goldbach proof and no `candidate_breakthrough` claim.
- The result ranks the surveyed positive weights by analytic-vs-localization purpose, proves the positivity-only localization lemma, identifies `A_1(N)=R(N)` as the exact point where the triangular theorem's error ceases to dominate, records the fixed-total `L^2` logarithmic barrier, and includes prime-power/parity/convergence/finite-exception stress tests.
- Primary bibliography in `RESULT.md` includes exact arXiv/DOI data for Languasco–Zaccagnini (global and short Cesàro), Goldston–Suriajaya, Han, Billington–Cheng–Schettler–Suriajaya, and Chirre–Hagen.
- Unresolved blockers are explicitly listed: no singleton-scale subordinate error; no stable deconvolution; binary minor-arc log excess/parity obstruction; parity-restricted Fejér theorem not fully rederived; prime-power/odd-even cleanup; finite-exception closure.
- Next action: verify files, compute final SHA-256 of `RESULT.md`, then mark LWS child complete with that exact digest.

## 2026-08-28 21:00 +08 — completion verification
- Verified `outputs/G16` contains exactly the two required research files: `TRACE.md` and `RESULT.md`.
- First read-only attempt to inspect `python -m lws --help` failed with `No module named lws` because `PYTHONPATH=src` was omitted. Retried with `$env:PYTHONPATH='src'`; help succeeded. `child-complete --help` confirms syntax `lws child-complete <child_task_id> --completion-ref <ref>`.
- Independently computed final `RESULT.md` SHA-256 with PowerShell `Get-FileHash` after the file was saved:
  `5a555ebe706cbcc1d4d34732ef4a4d40ba3e3591319cf02e57c57feda30af8f6`.
- Final file sizes at hash time: `RESULT.md` 22729 bytes; `TRACE.md` 26112 bytes before this completion-verification append.
- Safe to mark the LWS child complete with completion ref `sha256:5a555ebe706cbcc1d4d34732ef4a4d40ba3e3591319cf02e57c57feda30af8f6`.

## 2026-08-28 21:03 +08 — LWS child completion
- Executed from the LWS repo:
  `$env:PYTHONPATH='src'; python -m lws child-complete goldbach-g16-260828 --completion-ref sha256:5a555ebe706cbcc1d4d34732ef4a4d40ba3e3591319cf02e57c57feda30af8f6 --json`
- LWS returned `durable_task_status: completed`, `legacy_task_state: COMPLETED`, generation 1, protocol revision 4, with the exact requested completion reference.
- `RESULT.md` was not modified after hashing. This TRACE-only append does not change the published RESULT digest.

## 2026-08-28 21:05 +08 — Goal closure
- Goal plan `1660b454b4a342eca7dbd7411065e201` finished successfully with all 7 steps completed; Goal mode is now false and plan status is `completed`.
- Durable session `s_79305520b34283a1bc912b1f` will now be finished. Final user-facing status will report both the completed Goal and terminal session state.
