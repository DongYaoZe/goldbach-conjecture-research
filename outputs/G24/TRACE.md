# G24 TRACE — random-model-uniformity

## 2026-08-28 checkpoint 0 — session/bootstrap
- Durable LSM session started: `s_909024d6e93eb5aac2a8e27f`; active run `r_bf217f7b0d5f7d717713a195`.
- Goal mode plan started and LWS child `goldbach-g24-260828` bound to that session.
- Read `00_RESEARCH_PROTOCOL.md` and `tasks/G24.md`.
- Write scope fixed to `outputs/G24/`; no shared file will be edited. Local Lean compilation is forbidden and will not be run.
- Research target: rigorous high-probability no-zero statements for Goldbach representation counts in Cramér/Hardy–Littlewood-type random models, followed by a quantitative inventory of correlation/uniformity statements missing for real primes.
- Initial methodological decision: separate at least three models because their dependence structure matters: (A) independent Bernoulli Cramér variables, (B) residue-sieved/HL-inspired random models with local congruence constraints, and (C) abstract random subsets satisfying specified one-/two-point marginals. A proof in (A) cannot be transferred merely from the PNT because Goldbach counts are two-point additive correlations.

## 2026-08-28 checkpoint 1 — immediate proof target
- For a fixed even `N`, define a model representation count `R_N = sum_{n=2}^{N-2} X_n X_{N-n}` (with symmetry handled explicitly). In independent models, pair the summands by unordered pairs `{n,N-n}` so distinct pair-indicators are independent except the midpoint. This should give an exact product formula for `P(R_N=0)` and exponential upper bounds in terms of the expected count.
- Next step: make the bound uniform for all even `N` in a large interval `[N0,X]` by a union bound. The quantitative threshold should emerge from comparing `E R_N` (typically of order `N/log^2 N`, possibly times the singular series) with `log X`.

## 2026-08-28 checkpoint 2 — targeted shared-note read
- Read only two shared synthesis notes because they directly address the transfer obstruction: `synthesis/PARENT_ROUTE_003_fixed_reflection_correlation.md` and `synthesis/PARENT_ROUTE_001_parity_fourier.md`.
- Imported proved reduction from parent route (not re-claimed as new): for a deterministic comparison weight `r`,
  `(Lambda*Lambda)(N)-(r*r)(N)=<Lambda-r, R_N(Lambda+r)>`.
  If `(r*r)(N) >= c0 N`, second moments are `O(N log N)`, and the normalized fixed-reflection correlation is uniformly `O(1/log N)` with a sufficiently small constant (or `o(1/log N)`), then the weighted Goldbach convolution is positive of linear size. This pinpoints the deterministic transference target.
- Decision: G24 will quantify how much stronger the stochastic Cramér-model behavior is than this sufficient deterministic correlation threshold, and why known Fourier/model approximation results only yield exceptional-set control rather than all targets.

## 2026-08-28 checkpoint 3 — literature lookup (primary/current)
1. William Banks, Kevin Ford, Terence Tao, **“Large prime gaps and probabilistic models”**, *Inventiones mathematicae* 233 (2023), 1471–1518, published 14 Jun 2023, DOI `10.1007/s00222-023-01199-0`.
   URL: https://link.springer.com/article/10.1007/s00222-023-01199-0
   Relevant locations: Sec. 1.1 defines the independent Cramér model; Sec. 1.2 describes Granville's residue-sieved refinement; Sec. 1.3 defines a random-sieve model; Theorem 1.3 proves an almost-sure uniform Hardy–Littlewood analogue for their random model over tuples of size up to `log^c x` in a stated range; Theorems 1.5–1.6 explicitly show that strong/averaged *uniform* Hardy–Littlewood hypotheses have deterministic consequences. The paper stresses that Cramér misses local congruence biases and that more faithful models introduce couplings.
2. Lasse Grimmelt, Joni Teräväinen, **“The exceptional set in Goldbach’s problem with two Chen primes”**, arXiv:2508.16400v2, revised 29 Jul 2026, DOI `10.48550/arXiv.2508.16400`.
   URL: https://arxiv.org/html/2508.16400v2
   Relevant theorem numbers: Theorem 1.1 gives a power-saving exceptional set for sums of two Chen primes; Theorem 1.2 is a simplified Fourier approximation of primes by the rough-number Cramér model; Theorem 7.9 is the full Fourier-approximation statement. Definition 2.4 defines their approximation relation only outside an exceptional set; Lemma 4.2 converts power-saving Fourier closeness into that almost-all-target approximation. Theorem 1.2 has `sup_alpha |sum (Lambda-r_P-E)e(alpha n)| << N R^{-1/3}` under its hypotheses, while the approximation mechanism deliberately allows a power-saving set of exceptional target sums.
3. Gautami Bhowmik, Lasse Grimmelt, **“The exceptional set of the Goldbach problem”**, arXiv:2607.27282 (2026; current survey/preprint), URL: https://arxiv.org/abs/2607.27282 . Sec. 2 gives the Cramér-to-local-singular-series heuristic; Conjecture 2.1 is the binary Hardy–Littlewood asymptotic. The paper reviews unconditional exceptional-set technology and states Pintz's exponent improvement as `delta=0.28` in its historical account.
4. János Pintz, **“A new explicit formula in the additive theory of primes with applications II. The exceptional set in Goldbach's problem”**, arXiv:1804.09084v2 (2018), DOI `10.48550/arXiv.1804.09084`, URL: https://arxiv.org/abs/1804.09084 . Abstract claim: `E(X) < X^0.72` for sufficiently large `X`.
5. Genheng Zhao, **“The exceptional set of Goldbach problem and Linnik's constant”**, arXiv:2511.05631v2 (Nov 2025 / revised Jan 2026), DOI `10.48550/arXiv.2511.05631`. Theorem 1.1 of the preprint claims `E(X)=O(X^{7/10})` (ineffective constant). This conflicts with Bhowmik–Grimmelt's Jul-2026 survey description of Pintz's `delta=0.28` as the record, so I will not assert a settled “current record”; I will report Zhao's `0.7` as a preprint claim and the literature-status discrepancy explicitly.

## 2026-08-28 checkpoint 4 — exact Cramér-model zero bound
### Model
For `n>=3`, let `X_n` be jointly independent Bernoulli variables with
`P(X_n=1)=p_n=1/log n`; take the status of `2` arbitrarily/fixed since it will not be needed.
For an even integer `N`, restrict to *distinct unordered* complementary pairs
`{a,N-a}` with `3 <= a < N/2`. Define
`Y_{a,N}=X_a X_{N-a}` and `Z_N=sum_{3<=a<N/2} Y_{a,N}`.
If the full model Goldbach count is zero, then `Z_N=0`, so it suffices to bound `P(Z_N=0)`.

### Independence check
For two different indices `a,b<N/2`, the sets `{a,N-a}` and `{b,N-b}` are disjoint: equality across the two sets would force either `a=b` or `a=N-b>N/2`, impossible. Thus the `Y_{a,N}` depend on disjoint underlying Bernoulli variables and are mutually independent. This avoids the common double-counting/dependence mistake that occurs if one sums ordered pairs over all `a`.

### Exact product and exponential tail
Each `Y_{a,N}` is Bernoulli with
`q_{a,N}=p_a p_{N-a}=1/(log a log(N-a))`.
Hence exactly
`P(Z_N=0)=prod_{3<=a<N/2} (1-q_{a,N})`.
Using `1-u <= exp(-u)` and `log a,log(N-a) <= log N`,
`q_{a,N} >= 1/log^2 N`.
There are `N/2-3` such `a` when `N` is even, so
`P(N has no model representation) <= exp(-(N/2-3)/log^2 N)`.
Claim status: `proved_lemma`.

### Uniform finite-range theorem
For `8<=L<=X`, union bound over even `N in [L,X]` gives
`P(exists even N in [L,X] with no representation)
 <= (X/2) exp(-(L/2-3)/log^2 X)`.
Therefore, for every fixed `eps>0`, if
`L=(2+eps) log^3 X`, then the failure probability is
`<= X^{-eps/2+o(1)}`.
Thus with probability `1-X^{-eps/2+o(1)}`, *every* even target from `(2+eps)log^3 X` through `X` has a model Goldbach representation.
Claim status: `proved_lemma`.

### Almost-sure eventual Goldbach in the Cramér model
Since `sum_N exp(-c N/log^2 N)<infinity`, Borel–Cantelli implies that almost surely only finitely many even `N` have zero representations. No independence across different target values `N` is required for this Borel–Cantelli direction.
Claim status: `proved_lemma`.

### Stress tests
- Hidden averaging: none for the fixed-`N` bound; target averaging appears only in the explicit union bound/Borel–Cantelli step.
- Parity: the raw Cramér model incorrectly permits even pseudo-primes, so this theorem is a theorem *of that model*, not a faithful arithmetic prediction. A parity-corrected model is analyzed next.
- Midpoint `N/2+N/2`: omitted, which can only make the upper bound on zero-probability weaker, never invalid.
- Pair involving `2`: omitted for the same monotonic reason.
- Sign: all variables/counts are nonnegative.
- Convergence: the Borel–Cantelli series is dominated by a convergent exponential-tail series; no unproved interchange is used.
- Finite exceptions: the almost-sure result explicitly allows finitely many and does not identify them.

## 2026-08-28 checkpoint 5 — parity-corrected Cramér model
### Model
To repair the most obvious local defect, set `X_n=0` for even `n>2`; for odd `n>=9`, take independent Bernoulli variables with `P(X_n=1)=2/log n` (the finitely many small values can be assigned arbitrarily).
For even `N`, restrict to odd `a` with `9<=a<N/2` and `N-a>=9`. Different unordered pairs are again disjoint, hence their pair-success indicators are independent.
There are `N/4+O(1)` admissible odd values of `a`, and each pair succeeds with probability
`4/(log a log(N-a)) >= 4/log^2 N`.
Therefore
`P(N has no representation) <= exp(-(N+O(1))/log^2 N)`.
Consequently, uniformly for even `N in [L,X]`,
`P(any zero in [L,X]) <= X exp(-(L+O(1))/log^2 X)`.
For any fixed `eps>0`, taking `L=(1+eps)log^3 X` makes this `<=X^{-eps+o(1)}`.
Claim status: `proved_lemma`.
Decision: parity correction changes the leading tail exponent from about `N/(2 log^2 N)` to `N/log^2 N`; local arithmetic affects constants substantially, but the exponential no-zero mechanism survives intact.

## 2026-08-28 checkpoint 6 — finite-W / Hardy–Littlewood-corrected Bernoulli model
### Definition
Let `W` be an even squarefree integer and `kappa_W=W/phi(W)`. For integers above a fixed `n0(W)` with `log n >= kappa_W`, define independent variables by
- `X_n=0` if `(n,W)>1`,
- `P(X_n=1)=kappa_W/log n` if `(n,W)=1`.
This preserves average density about `1/log n` while forcing the correct reduced residue classes modulo every prime dividing `W`. It is the finite-modulus version of the Granville refinement described in Banks–Ford–Tao Sec. 1.2.

### Local admissible-pair count
For even `N`, the number of residues `a mod W` for which both `(a,W)=1` and `(N-a,W)=1` equals
`A_W(N)=prod_{p|W,p|N}(p-1) * prod_{p|W,p∤N}(p-2)`.
Reason: modulo each `p|W`, if `p|N` only residue `a=0` is forbidden; if `p∤N`, the two distinct residues `0,N` are forbidden. Chinese remainder theorem multiplies the local counts.
Among `a<N/2`, the number of such admissible unordered pairs is
`C_W(N)=N A_W(N)/(2W) + O(A_W(N)+n0(W))`.
For each such pair the success probability is at least `kappa_W^2/log^2 N`, hence
`P(no representation at N) <= exp(-kappa_W^2 C_W(N)/log^2 N)`.
Claim status: `proved_lemma`.

### Emergence of the Goldbach singular factor
The main exponent coefficient simplifies exactly:
`kappa_W^2 * A_W(N)/(2W)
 = (1/2) prod_{p|W,p|N} p/(p-1) prod_{p|W,p∤N} p(p-2)/(p-1)^2`.
Since `2|W` and `N` is even, the factor at `p=2` cancels the leading `1/2`. Thus, writing `W=prod_{p<=z}p`,
`S_z^u(N)=prod_{3<=p<=z}(1-1/(p-1)^2)
            * prod_{3<=p<=z,p|N}(p-1)/(p-2)`.
This is precisely the *unordered* truncated binary Goldbach singular factor. Its baseline partial product decreases to the twin-prime constant
`C2=prod_{p>2}(1-1/(p-1)^2)≈0.6601618`, and the divisor correction factors are all `>=1`.
Hence, whenever the period/error terms are negligible (for example `W=X^{o(1)}` and targets `N in [X,2X]`), uniformly in even `N` one has
`P(no representation at N) <= exp(-(C2-o(1))N/log^2 N)`.
A union bound on a dyadic target range gives
`P(any zero for even N in [X,2X]) <= X exp(-(C2-o(1))X/log^2 X)`,
which decays faster than every power of `X`.
Claim status: `proved_lemma` for the stated finite-W family and growth condition.

### Important range caveat / failed over-extension
I initially considered pushing `W` so large that it contains all primes below a power of the target while simultaneously retaining the earlier lower endpoint `L~log^3 X`. This fails at the elementary residue-counting level: the periodic counting error is `O(A_W)`, and if `W` exceeds the target scale there need not even be one full period. Thus the clean `log^3 X` lower-end theorem belongs to the independent/parity Cramér models; the strong local-congruence Granville model is naturally analyzed on dyadic target scales where its primorial modulus is `X^{o(1)}<<X`. This is a genuine range/uniformity distinction, not a proof obstacle for the dyadic no-zero result.
Claim status: `refuted` for the naive claim that the same finite-period proof works uniformly down to `polylog(X)` with a Granville cutoff of size `log^{1-o(1)}X`.

## 2026-08-28 checkpoint 7 — modest numerical sanity check
Ran a tiny local Python calculation only (no exhaustive Goldbach computation). It multiplied the local factors for primes up to `100000` and evaluated the finite-range union bounds.
- `prod_{3<=p<=100000}(1-1/(p-1)^2)=0.6601623454667302`, consistent with `C2≈0.6601618`.
- For raw Cramér with `eps=0.5` and `L=2.5 log^3 X`, the rigorous union-bound upper estimates were about `1.61e-2` at `X=10^6`, `2.83e-3` at `10^9`, and `5.02e-4` at `10^12`.
- A rough parity-model bound with `L=1.5 log^3 X` gave approximately `5.55e-4`, `1.66e-5`, `5.13e-7` at the same scales.
These numbers are sanity checks of the algebraic tail formulas only; they are not evidence about actual primes.

## 2026-08-28 checkpoint 8 — model fixed-reflection correlation scale
Use the raw Cramér model and logarithmic weight `A_n=(log n)X_n`, so `E A_n=1`. Put the comparison weight `r(n)=1` on the working interval. For fixed `N`, the convolution error
`D_N=(A*A)(N)-(r*r)(N)`
can be grouped over unordered complementary pairs. Apart from the midpoint (an `O(log N)` bias/error), these grouped summands are independent, centered, bounded by `O(log^2 N)`, with total variance `O(N log^2 N)`.
Bernstein's inequality therefore gives, for dyadic `N~X`,
`|D_N| = O(sqrt(X) log X sqrt(log X))`
simultaneously for all `N in [X,2X]` with probability `1-X^{-A}` after choosing the implied constant depending on `A` and applying a union bound.
Separately, Bernstein concentration for `sum (A_n±1)^2` gives
`||A-1||_2 ||A+1||_2 = Theta(X log X)`
with overwhelming probability. Hence the normalized fixed-reflection coefficient from parent route 003 obeys in this model
`rho_N = O(sqrt(log X / X))`
uniformly for `N~X` with arbitrarily high polynomial probability.
Claim status: `proved_lemma` (standard Bernstein calculation; midpoint is lower order).
Comparison: the deterministic sufficient threshold imported from parent route is only `rho_N <= c/log N` with a sufficiently small constant. The random model is smaller by a factor on the order of `sqrt(X)/log^{3/2}X`. Thus there is enormous stochastic margin; the hard issue is not the expected main term but proving any comparable fixed-target cancellation for actual primes.

## 2026-08-28 checkpoint 9 — literature refresh and corrections
Web verification against current primary/publisher pages produced the following exact updates.

### Banks–Ford–Tao
- William Banks, Kevin Ford, Terence Tao, **“Large prime gaps and probabilistic models”**, *Inventiones mathematicae* 233 (2023), 1471–1518. Published 14 Jun 2023. DOI `10.1007/s00222-023-01199-0`.
- Springer URL: https://link.springer.com/article/10.1007/s00222-023-01199-0
- Sec. 1.1 explicitly defines Cramér's jointly independent `1/log n` model. Sec. 1.2 gives Granville's local-sieve correction with `Q=prod_{p<=A}p`, `A=log^{1-o(1)}x`. Theorem 1.3 proves an almost-sure *uniform* Hardy–Littlewood analogue for their random-sieve model over admissible tuples with cardinality up to `log^c x`, `1/2<=c<1`, in the stated tuple-diameter range. Theorems 1.5 and 1.6 show that deterministic uniform/averaged Hardy–Littlewood hypotheses have strong consequences, underscoring that the uniformity range is substantive rather than cosmetic.
- Important failed inference: Theorem 1.3 is a theorem about fixed-shift tuples `n+H` as the base point `n` varies. A Goldbach target fixes the *sum* and pairs `a,N-a`; its separation `N-2a` varies with `a`. Therefore one cannot simply plug a two-element tuple into Theorem 1.3 and obtain pointwise Goldbach. Claim status: `refuted` for that naive inference.

### Grimmelt–Teräväinen
- Lasse Grimmelt, Joni Teräväinen, **“The exceptional set in Goldbach’s problem with two Chen primes”**, arXiv:2508.16400v2 [math.NT], dated 29 Jul 2026. DOI `10.48550/arXiv.2508.16400`.
- HTML URL: https://arxiv.org/html/2508.16400v2
- Theorem 1.2: under `exp((log N)^{1/2}) <= R^40 <= P <= N^{1/5}` and an unexceptional-zero hypothesis, there is `E` with
  `sup_alpha |sum_{N/2<n<=N}(Lambda-r_P-E)e(alpha n)| << N R^{-1/3}` plus a physical-space bound on `E`.
- Theorem 7.9 is the full exceptional/unexceptional Fourier approximation; equation (7.21) has the same `N R^{-1/3}` Fourier term in the unexceptional case.
- Definition 2.4 explicitly defines approximation only for all target sums `m in [5N/4,7N/4]` *except at most* `N^{1-(delta_1/10)^4}` values. Lemma 4.2 turns Fourier closeness into this power-saving exceptional-target approximation; its proof bounds an exceptional set rather than each target individually.
- Quantitative comparison: the parameter range forces `R<=N^{1/200}`, so even maximizing `R` leaves the displayed Fourier term at scale no better than `N^{599/600}`. The crude direct pointwise convolution criterion from the parent route asks for Fourier discrepancy `o(sqrt(N/log N))`. Thus Theorem 1.2's displayed uniform Fourier norm is intentionally nowhere near that crude pointwise threshold; the paper gains power by allowing target exceptions and exploiting more structure. This comparison is illustrative, not a claim that their theorem is optimally weak.

### Bhowmik–Grimmelt and Zhao: current exceptional-set status discrepancy
- Gautami Bhowmik, Lasse Grimmelt, **“The exceptional set of the Goldbach problem”**, arXiv:2607.27282v2 [math.NT], submitted 29 Jul 2026, revised 13 Aug 2026, to appear in *Analysis Mathematica*. DOI `10.48550/arXiv.2607.27282`. URL: https://arxiv.org/abs/2607.27282 .
- Correction to checkpoint 3: exact author order is Bhowmik then Grimmelt, and current version is v2 dated 13 Aug 2026.
- Their Sec. 1/6 historical survey presents Pintz's explicit `delta=0.28`, i.e. an exceptional-set exponent `0.72`, as the established numerical benchmark in that exposition.
- Genheng Zhao, **“The exceptional set of Goldbach problem and Linnik's constant”**, arXiv:2511.05631v2 [math.NT], submitted 7 Nov 2025, revised 23 Jan 2026. DOI `10.48550/arXiv.2511.05631`. URL: https://arxiv.org/abs/2511.05631 . The current v2 abstract and Theorem 1.1 claim `E(X)=O(X^{7/10})` with ineffective constant.
- Decision: because the later Aug-2026 survey still presents Pintz's `0.72` benchmark despite Zhao's Jan-2026 preprint claim `0.7`, G24 will not label either as an uncontested current record. For the transfer argument, the distinction is immaterial: both leave a positive power of `X` possible exceptions, astronomically larger than the random-model prediction.

### Alsetri–Shao density obstruction
- Ali Alsetri, Xuancheng Shao, **“Density versions of the binary Goldbach problem”**, arXiv:2405.18576 (28 May 2024); *Acta Arithmetica* 218 (2025), 285–295, published online 13 Jan 2025. DOI `10.4064/aa240615-19-9`.
- Publisher URL: https://www.impan.pl/en/publishing-house/journals-and-series/acta-arithmetica/online/115837/density-versions-of-the-binary-goldbach-problem
- Main result stated in the abstract: if a subset `A` of primes has relative density `delta>1/2` in every reduced residue class, then *almost all* even integers are in `A+A`; `1/2` is optimal. Moreover, for every fixed `eps>0` there exists a subset of primes of relative density at least `1-eps` such that `A+A` misses a positive proportion of even integers.
- Interpretation for G24: even very high density among primes, including the stated residue-class density hypothesis, is not by itself a pointwise transference principle for binary Goldbach. Fixed-sum additive correlation is genuinely additional information.
Claim status for all bibliographic/theorem statements in this checkpoint: `literature`.

## 2026-08-28 checkpoint 10 — exact moment/uniformity threshold
Let `T_X` be a set of `O(X)` even targets `N~X`. Suppose a comparison model gives a deterministic main term `M_N>=cX` in logarithmic weights and write the real-prime error as `E_N`, so the desired count is `M_N+E_N`. Any bad target must satisfy `|E_N|>=cX`.
Assume for some integer `k>=1` an averaged moment estimate
`sum_{N in T_X}|E_N|^{2k} <= C X (sigma_X X)^{2k}`.
Then Markov's inequality gives the exact exceptional-set estimate
`#bad <= C X (sigma_X/c)^{2k}`.
Claim status: `proved_lemma`.
Consequences:
1. If `sigma_X/c=theta<1` is only a fixed relative saving, forcing `#bad<1` by this route requires
   `k > (log(CX))/(2 log(1/theta))`, hence moment order `k=Omega(log X)`.
2. If `sigma_X` itself has a power saving `X^{-beta}`, then a fixed sufficiently large moment `k>1/(2beta)` can in principle force `#bad<1` (up to constants). Thus it would be wrong to claim that logarithmically growing moments are *always* necessary; what is necessary is the inequality `X(sigma_X/c)^{2k}=o(1)`.
3. A second-moment/finite-moment theorem that only yields `#bad=O(X^theta)` for some positive `theta` cannot be iterated into pointwise Goldbach without new input.
This quantifies the missing “uniformity”: either prove a direct pointwise reflection estimate, or prove target-distribution tails/moments strong enough that the integer exceptional count is eventually `<1`.

## 2026-08-28 checkpoint 11 — deletion/hitting-set obstruction to coarse transference
Fix an even `N` and any finite set `A`. Form a graph on the elements of `A` with an edge `{a,N-a}` whenever both endpoints lie in `A` and `a<N-a`; if `N/2 in A`, include the midpoint representation separately. The non-midpoint representation edges are pairwise vertex-disjoint because reflection `a -> N-a` is an involution.
Therefore the minimum number of elements that must be deleted from `A` to destroy *all* representations of this one target `N` is exactly the number `R_N^u(A)` of unordered representations (counting the midpoint as one): one must hit each disjoint edge, and deleting one endpoint from each edge suffices.
Claim status: `proved_lemma`.
For a prime-like set with `|A cap [1,N]| ~ N/log N` and Hardy–Littlewood-scale unordered count `R_N^u(A) ~ S_N^u N/log^2 N`, a single target can therefore be killed by changing only an `~S_N^u/log N` fraction of the prime-scale set. This is a deterministic sensitivity calculation, not a construction preserving every residue/Fourier statistic.
Interpretation: any transference topology that only controls the set to a generic `o(1)` *relative-density* error, without resolving the `1/log N` scale and the particular reflection pairing, can in principle be too coarse for pointwise Goldbach. Alsetri–Shao supplies a rigorous complementary warning: even density `1-eps` for arbitrarily small fixed `eps` can coexist with a positive proportion of missing sums.

## 2026-08-28 checkpoint 12 — quantitative hierarchy of what real primes are missing
The random-model proof separates into layers.

**Layer A: one-point density.** `P(X_n=1)~1/log n`. Real analogue: PNT. This predicts the size `N/log^2 N` but cannot prevent zeros. `[literature/heuristic]`

**Layer B: local congruence factors.** Finite-W/Granville correction produces the truncated singular series and a uniform positive baseline for even targets. Real analogue: major arcs/local densities. This repairs parity/local bias but still does not control the residual. `[proved_lemma + literature]`

**Layer C: fixed-reflection decorrelation.** With a logarithmically weighted model `r`, it is sufficient to prove for every large even `N`
`|<Lambda-r, R_N(Lambda+r)>| < (r*r)(N)`;
under the parent route's second-moment normalization, a uniform `rho_N <= c/log N` with sufficiently small `c` suffices. The Cramér model itself has `rho_N=O(sqrt(log N/N))` with high probability on dyadic ranges, much smaller. This fixed-target bilinear estimate is the central missing deterministic correlation statement. `[proved_lemma reduction / open arithmetic estimate]`

**Layer D: target-uniform tail.** If one cannot prove Layer C pointwise, the exceptional-set count must be driven below one. The generic moment lemma in checkpoint 10 gives the precise requirement `X(sigma_X/c)^{2k}=o(1)`. Current additive approximation methods instead naturally allow power-saving but still polynomially many exceptional targets. `[proved_lemma criterion / literature gap]`

**Layer E: finite exceptions/effectivity.** Even an eventual pointwise theorem requires handling all smaller even integers. An ineffective threshold cannot simply be merged with a finite computation whose verified range is fixed unless the two ranges are known to overlap. `[proved_lemma logical requirement]`

Research decision: the random-model argument does **not** suggest that improving PNT/Bombieri–Vinogradov constants alone should prove Goldbach. It asks for qualitatively stronger control of a phase-sensitive, target-specific two-point additive correlation after local congruence structure has been removed, or an equivalent exponential/high-moment target-uniform concentration theorem.

## 2026-08-28 checkpoint 13 — sharpening the uniform range: tail sum beats `X * worst-case`
The finite-range theorem in checkpoint 4 is correct but quantitatively crude because it multiplies the worst fixed-target failure probability at the lower endpoint by the *entire* number of targets up to `X`. The fixed-target failure decays rapidly as `N` grows, so one can sum the tail directly.

For the raw Cramér model, for all sufficiently large even `N`, checkpoint 4 gives
`P(N is zero) <= exp(-N/(3 log^2 N))`
(after absorbing the `-3` into the constant). Therefore
`P(exists even zero N>=L) <= sum_{N>=L} exp(-N/(3 log^2 N))`.
Split `[L,infinity)` into dyadic blocks `[2^j L,2^{j+1}L)`. For sufficiently large `L`, every term in block `j` is at most
`exp(-c 2^j L / log^2(2^j L))`
for an absolute `c>0`, while the block has at most `2^j L` elements. The quantities `2^j L/log^2(2^jL)` grow by a factor bounded away from `1` from one block to the next once `L` is large. Hence the dyadic series is dominated by its first few terms, yielding absolute constants `c1,C1>0` such that
`P(exists even zero N>=L) <= C1 L exp(-c1 L/log^2 L)`
for all sufficiently large `L`.
Claim status: `proved_lemma`.

Consequently, for every fixed `A>0`, there is `C_A` such that if
`L >= C_A log X (log log X)^2`
for sufficiently large `X`, then
`P(every even N>=L has a Cramér representation) >= 1-X^{-A}`.
This is strictly stronger than controlling `[L,X]`; it controls the entire infinite tail. Equivalently, confidence `1-delta` is obtained once `L/log^2 L` is a sufficiently large multiple of `log(1/delta)`.
Claim status: `proved_lemma`.

The parity-corrected model has the same statement with a better constant in the exponential because its fixed-target exponent is approximately doubled. The finite-W/Granville model is naturally defined/analyzed dyadically, so its clean statement remains the super-polynomial dyadic bound from checkpoint 6 rather than this single-global-realization infinite-tail statement.

Stress-test/correction note: the earlier `L=(2+eps)log^3 X` and parity `L=(1+eps)log^3 X` statements remain valid sufficient thresholds; they are now explicitly superseded as *non-sharp union bounds*, not retracted as false.

## 2026-08-28 checkpoint 14 — stronger Hardy–Littlewood random-sieve model: dependence matters
Banks–Ford–Tao's Sec. 1.3 model is stronger/different from the independently thinned Granville model: for each prime modulus it chooses a random residue class and removes that class, so membership events of different integers are coupled by the same residue-class choices. They explicitly note this increased coupling as a source of additional difficulty.

For fixed even `N=2t`, write a candidate pair as `t-h,t+h`. For a prime `p`, after translating the randomly removed residue `a_p` by `t`, pair survival requires the translated random class `b_p=a_p-t` to avoid the two residues `+h` and `-h`. Thus the Goldbach-pair count is a *dimension-two symmetric random sieve* over the variable `h`, with shared random residue choices across all `h`. The disjoint-pair independence used in checkpoints 4–6 is gone.

Theorem 1.3 of Banks–Ford–Tao does not directly repair this: it uniformly counts fixed translation patterns `n+H` while the base variable `n` varies. Here the center `t=N/2` is fixed and the separation `2h` varies. Treating this as a direct instance of their theorem would interchange the role of target and averaging variable and would reintroduce exactly the hidden target-averaging issue G24 is meant to avoid.

Claim status: `open` — G24 has **not** proved an all-target no-zero theorem for the shared-residue Banks–Ford–Tao random-sieve model itself. A plausible route would require high moments or a concentration theorem for the survivor count of this symmetric dimension-two random sieve, strong enough to union over centers `t`; a mere first/second moment or an average-over-centers statement would not suffice automatically.

Decision: the proved model theorems in G24 are for (i) the fully independent Cramér model, (ii) its parity-corrected version, and (iii) the independently thinned finite-W/Granville model that reproduces truncated Hardy–Littlewood local factors. The more coupled random-sieve model is recorded separately rather than silently inheriting independence.

## 2026-08-28 checkpoint 15 — finalization audit before hash/completion
- Replaced the early `RESULT.md` checkpoint with the final self-contained synthesis. Required files now exist: `TRACE.md` and `RESULT.md`; no optional scripts/data were needed beyond the modest one-off Python sanity calculation already recorded.
- Read-only validation found only these two files in `outputs/G24/`. All mutating shell commands in this task targeted that directory, except the explicitly required LWS registry bind/completion operations in the LWS repo; no shared research protocol/task/audit/synthesis/other-child output was edited.
- Claim-status audit: `RESULT.md` explicitly uses `proved_lemma`, `literature`, `refuted`, `open`, and `candidate_breakthrough` (the latter explicitly `none`). No result required a `heuristic` or `conditional` status beyond explanatory prose, so those labels are not artificially attached.
- Unresolved blockers carried into `RESULT.md`: (1) real-prime target-uniform fixed-reflection correlation below the model main term; (2) alternatively moments/tails satisfying `X(sigma_X/c)^(2k)=o(1)`; (3) coupled BFT shared-residue random-sieve all-target concentration; (4) exceptional-zero structure with pointwise uniformity; (5) effectivity/finite-range bridge.
- Durable execution status immediately before hashing: LSM session `s_909024d6e93eb5aac2a8e27f`, run `r_bf217f7b0d5f7d717713a195`, Goal mode active; steps bind/read/checkpoint/models/literature/transfer are completed, finalization is being closed, and only hash/LWS-completion remains.
- No local Lean compilation was run at any point.

## 2026-08-28 checkpoint 16 — final RESULT hash
- Final RESULT.md SHA-256 computed after the file was saved and validated: $h.
- Completion reference prepared: sha256:2f14241ed6d52c26710f1e1498d3bb9a98d119d92aca39577fe274e423f1ed2d.
- Next and only remaining mutation is the required LWS child-complete publication; RESULT.md will not be changed after this hash.

## 2026-08-28 checkpoint 17 — durable completion publication
- LWS `child-complete` succeeded for `goldbach-g24-260828` with durable task status `completed`, legacy state `COMPLETED`, and completion ref `sha256:2f14241ed6d52c26710f1e1498d3bb9a98d119d92aca39577fe274e423f1ed2d`.
- The LSM Goal plan `028f11ffa7cd4b9da8c5f17f10e7d3a1` was then finished successfully: all eight steps are `completed`, plan status is `completed`, and Goal mode is now off.
- `RESULT.md` remained unchanged after its recorded SHA-256. The logical session will now be closed after a final semantic report.
