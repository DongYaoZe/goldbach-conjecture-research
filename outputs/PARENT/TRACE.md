# Parent research trace

This is the chronological trace for the main Goldbach research conversation. Claim labels follow `00_RESEARCH_PROTOCOL.md`.

## 2026-08-28 — setup and orchestration

- [decision] User designated this workspace for strong/binary Goldbach research, required a durable trace of every exploration step, prohibited local Lean compilation because of memory limits, and authorized many parallel ChatGPT children with roughly 25-minute turns plus continuation.
- [infrastructure] Started Local Shell durable session `s_7ddbd60166e305ca7fff84b9`, run `r_c41740190680856402eff975`, and a Goal plan.
- [inspection] Workspace initially contained only `session001-chat01-Goldbach conjecture.md`, the user's preserved copy of the first exploratory answer. The directory was not a Git repository.
- [failed infrastructure step] A first Git probe used `&&`/`||`, which this Windows PowerShell execution path rejected. No mutation occurred. The retry used PowerShell-native conditional syntax and confirmed `NOT_GIT_REPO`.
- [infrastructure] Created the audit/tasks/prompts/outputs/claims/experiments/literature/formalization/synthesis layout and wrote `00_RESEARCH_PROTOCOL.md`.
- [infrastructure] Initialized a local-only Git repository. Baseline commit `66bc8f1` preserves the imported first note and protocol; commit `d3c2f0b` records the 32-task W1 decomposition. No remote or push operation was configured.
- [inspection] LWS 0.11.0 preflight reported about 1.92 GiB system memory available and about 2.09 GiB Chrome working set. Therefore the design is to persist dozens of children but keep a bounded browser-window pool rather than resident dozens of full Chrome windows.
- [failed infrastructure step] First read-only Chrome UIA probe used PowerShell function name `GV`, colliding with the `Get-Variable` alias. No mutation occurred. Retry with `Get-UiaValue` succeeded.
- [inspection] Located the Goldbach ChatGPT project URL by a narrowly scoped read-only query over local Chrome History rows whose ChatGPT title/URL contained `Goldbach`. No cookies, tokens, request bodies, conversation bodies, or unrelated browsing rows were read.
- [orchestration] Registered LWS parent `goldbach-main-260828`; generated and durably persisted 32 independent children G01–G32 before any browser mutation.
- [orchestration] Started detached LWS watchdog with only `--auto-continue-overruns --overrun-after 1520`, implementing the authorized 25m20s continuation rule. Did not enable unrelated automatic timeout-recovery behavior.
- [orchestration] First bounded batch launched G01–G06 in six windows. A later reuse attempt for G07 stopped fail-closed because `prompt-textarea` was absent. Reconciliation proved the G07 attempt was still only `WINDOW_BOUND` and had not created a conversation; a subsequent first legal send succeeded. No blind duplicate send was made.

## 2026-08-28 — parent mathematical route A: Cramér/rough model Fourier comparison

### A1. Exact convolution identity

[proved_lemma] Let `r` be any comparison model on a finite interval and `f = Lambda - r`. Then

\[
\Lambda*\Lambda-r*r=f*\Lambda+r*f.
\]

Indeed, \(\Lambda=r+f\), so
\[
\Lambda*\Lambda-r*r=r*f+f*r+f*f=f*(r+f)+r*f=f*\Lambda+r*f.
\]

There is no omitted quadratic term; it is absorbed into `f*Lambda`.

### A2. A direct pointwise sufficient Fourier threshold

[proved_lemma] With the discrete Fourier transform on a cyclic interval large enough to contain the relevant convolution without wraparound, for a fixed coefficient \(N\),

\[
|(f*\Lambda)(N)|
\le \|\widehat f\|_\infty\,\|\widehat\Lambda\|_1
\le \|\widehat f\|_\infty\,\|\Lambda\|_2,
\]

where the second inequality is Cauchy–Schwarz/Parseval under normalized Haar measure. Likewise
\[
|(r*f)(N)|\le \|\widehat f\|_\infty\,\|r\|_2.
\]
For von Mangoldt on an interval of length \(\asymp N\),
\[
\|\Lambda\|_2\asymp \sqrt{N\log N}
\]
(up to normalization conventions), and a normalized rough/Cramér model has comparable second moment order. Hence a sufficient condition for an `o(N)` pointwise comparison is roughly
\[
\|\widehat{\Lambda-r}\|_\infty=o\!\left(\sqrt{N/\log N}\right).
\]
This is only a sufficient condition, not claimed necessary.

### A3. Comparison with 2026 Cramér-model technology

[literature] Grimmelt–Teräväinen, *The exceptional set in Goldbach's problem with two Chen primes*, arXiv:2508.16400v2 (29 Jul 2026), prove a power-saving Fourier approximation of primes by a nonnegative Cramér/rough-number model plus a possible exceptional-zero term. In the simplified parameter range `R^40 <= P <= N^(1/5)` they obtain an error of order `N R^(-1/3)` in uniform Fourier norm (see their Theorem 1.2 and surrounding definitions). URL: https://arxiv.org/html/2508.16400v2

[derived comparison] Even at the extremal algebraic relation \(R^{40}\le N^{1/5}\), one only has \(R\le N^{1/200}\), so the displayed error can be as large as about \(N^{599/600}\), enormously above the direct square-root-scale sufficient threshold above. This does not criticize the theorem: its purpose is a power-saving exceptional-set result, not pointwise binary Goldbach.

[literature] Their transference/approximation machinery explicitly permits a power-saving exceptional set; its Fourier-to-physical-space step uses Cauchy/Parseval over the exceptional set rather than furnishing positivity at every single coefficient. Thus it cannot simply be reinterpreted as a pointwise Goldbach proof.

### A4. Failed attempt: hope that a low-complexity model has tiny Fourier L1

[refuted route] One might hope that if `r` has a very small Fourier `L1` norm, then comparing `Lambda*Lambda` to `r*r` becomes easy. Expanding \(\Lambda=r+f\) yields
\[
\Lambda*\Lambda=r*r+2r*f+f*f.
\]
The `r*f` terms can indeed benefit from a small Fourier `L1` norm of `r`, but the residual `f*f` remains. Rewriting it through the exact identity above merely turns it into `f*Lambda`; it does not disappear. Pointwise control still needs genuinely strong information on the error sequence, not only spectral simplicity of the model.

[open] Search for a norm/interpolation/localization argument that controls this quadratic residual at one fixed coefficient substantially below the naive `L-infinity Fourier x L1 Fourier` cost. This is delegated especially to G02/G08/G25.

## 2026-08-28 — parent mathematical route B: exact parity selector and Chen-to-Goldbach target

### B1. Rough-number Liouville selector

[proved_lemma] Let \(N\) be large, let \(q<N\), and suppose
\[
(q,\prod_{\ell\le N^{1/3}}\ell)=1.
\]
Every prime factor of \(q\) is then strictly greater than \(N^{1/3}\). If \(\Omega(q)\ge3\), the product of three prime factors would be \(>N\), contradiction. Hence \(\Omega(q)\le2\).

For \(q>1\), on this rough set:
- \(\Omega(q)=1\) iff \(q\) is prime, and then \(\lambda(q)=-1\);
- \(\Omega(q)=2\) iff \(q\) is a product of two primes counted with multiplicity, and then \(\lambda(q)=+1\).

Therefore, exactly on this set,
\[
\mathbf 1_{q\ \mathrm{prime}}
=\mathbf 1_{q\ \mathrm{rough\ to}\ N^{1/3}}\,\frac{1-\lambda(q)}2.
\]
This makes the parity obstruction literal: a sieve can count rough survivors, while primality additionally asks for a Liouville sign.

### B2. Why the exact selector does not itself beat the sieve barrier

[proved_lemma / standard sieve input] With only a Bombieri–Vinogradov scale \(D\approx N^{1/2}\), sieving to \(z=N^{1/3}\) gives the one-dimensional linear-sieve parameter
\[
s=\frac{\log D}{\log z}\approx\frac{1/2}{1/3}=\frac32.
\]
The standard lower-bound linear sieve has zero lower-bound function for \(s\le2\). Hence the clean `N^(1/3)` roughness selector is still beyond what the ordinary lower-bound sieve can prove nonempty in the required prime-shifted sequence.

### B3. Exact abstract Chen-parity upgrade identity

[proved_lemma] Fix an even \(N\). Suppose `w_N(p) >= 0` is any finite collection of nonnegative weights supported only on primes \(p\) for which \(q=N-p>1\) satisfies \(\Omega(q)\le2\). Define
\[
T_w(N)=\sum_p w_N(p),\qquad
L_w(N)=\sum_p w_N(p)\lambda(N-p),
\]
and let
\[
P_w(N)=\sum_{\substack{p\ \mathrm{prime}\\N-p\ \mathrm{prime}}} w_N(p).
\]
On the support, Liouville equals `-1` for prime complements and `+1` for semiprime complements. Writing `T=P+S_2` and `L=-P+S_2` gives the exact identity
\[
\boxed{P_w(N)=\frac{T_w(N)-L_w(N)}2.}
\]
Consequently, if one has a Chen-type positive lower bound for `T_w(N)` for all sufficiently large even \(N\), then **any uniform strict parity gap**
\[
L_w(N)\le(1-\delta)T_w(N)\qquad(\delta>0)
\]
forces `P_w(N)>0` and therefore proves Goldbach for those \(N\). The much stronger estimate `L_w=o(T_w)` would certainly suffice.

This proposition is algebraic and does not assume that the weights used in a particular published proof of Chen's theorem satisfy these exact support/nonnegativity properties; that literature-dependent bridge must be checked separately.

### B4. Quantitative Chen support found in a standard sieve reference

[literature, provisional citation] A current AMS sieve-methods text states a widely applicable Chen theorem in quantitative form: for sufficiently large scale `x`, an interval of primes contains `>> x/(log x)^2` primes for which the corresponding complement is a prime or a product of two primes (with the two prime factors bounded below by a small power of `x`). This supports using a genuinely large almost-prime family, rather than merely one existential representation, in the parity identity B3. Source surfaced at https://www.ams.org/bookstore/pspdf/gsm-134-prev.pdf , Theorem 12.11 in the displayed chapter preview.

[open/citation caution] This is presently a secondary theorem statement. Before promoting it to the shared final synthesis, verify the exact Goldbach version, variable ranges, normalization, and whether the convenient nonnegative/unweighted support can be taken literally from Chen's original theorem or a modern precise reformulation. G05 is assigned this audit.

### B5. Why modern parity-breaking does not immediately fill the gap

[literature] Helfgott–Radziwiłł, *Expansion, divisibility and parity*, arXiv:2103.06853, obtain strong Liouville parity-breaking/correlation results and results for integers with \(\Omega(n)=k\) in the central or 'popular' range \(k=\log\log N+O(\sqrt{\log\log N})\). URL: https://arxiv.org/abs/2103.06853

[derived obstacle] The Chen-to-Goldbach identity needs parity information precisely on the extremely atypical fixed levels \(\Omega(q)=1,2\), with an additional additive restriction `q=N-p` and `p` prime, uniformly for every fixed even \(N\). Results concentrated near the typical \(\Omega\)-range do not directly control this thin set. Thus the fact that some modern methods 'break parity' does not by itself bridge Chen's theorem to Goldbach.

[open] Find a realistic theorem controlling the Liouville bias `L_w/T_w` on a Chen-type weighted almost-prime representation set, or prove that a known modern theorem can be transferred there. This is delegated especially to G05/G06/G27/G28.

## 2026-08-28 — current literature boundary used by parent

[literature] Bhowmik–Grimmelt, *The exceptional set of the Goldbach problem*, arXiv:2607.27282 (29 Jul 2026), explicitly states that binary Goldbach remains unresolved, records computational verification through \(4\times10^{18}\), discusses the singular series being bounded away from zero for even \(N\), gives a fully explicit major-arc formula, and places the power-saving exceptional-set state of the art in the Pintz line. URL: https://arxiv.org/abs/2607.27282

[important negative check] The same current literature treats GRH as improving exceptional-set bounds, not as eliminating all exceptions. Therefore the parent will not use the common but incorrect shortcut 'GRH alone proves binary Goldbach'.

## Next parent targets

1. Make B3 compatible with an exact published quantitative Chen formulation/weight, or reformulate it in an unweighted counting version for which a positive lower bound is explicitly documented.
2. Test whether dispersion/bilinear identities can access `L_w` on the Chen support without averaging over `N`.
3. Stress-test the Fourier sufficient condition and search for a pointwise bilinear estimate that is materially weaker than uniform square-root Fourier approximation.
4. Cross-check every imported theorem with G01/G03/G05/G06/G30 before promoting it into shared synthesis.


## 2026-08-28 — orchestration correction: hard total window cap

- [user constraint] User corrected the browser policy to “最多3个”. The parent now interprets this strictly as **three total visible Goldbach ChatGPT Chrome windows including the parent conversation**, hence at most two child windows while the parent remains open.
- [failed-safe close] Several attempted closes were deliberately rejected because exact HWND/URL identity had changed after LWS page reuse or notification navigation. No mismatched page was closed. This confirms exact-window fencing is necessary under the recycler.
- [infrastructure] After read-only reconciliation showed five Goldbach windows (parent, G08, G09, a terminal G06 notification page, and newly spawned G11), the parent closed the exact terminal G06 notification page and paused exact G08. G08 had a bound durable LSM session, TRACE/RESULT checkpoints, and zero in-flight local calls. Final verified count: exactly three windows — parent + G09 + G11.
- [protocol] `00_RESEARCH_PROTOCOL.md` was updated so the total cap explicitly includes the parent conversation.

## 2026-08-28 — correction imported from G04

- [refuted] The initial session's explanation that `z=N^(1/4-epsilon)` roughness naturally leaves at most `P2` was false. G04 proved the plain BV + lower-linear-sieve feasibility rule: with distribution exponent `theta`, positivity requires `alpha<theta/2`, while roughness forces `P_r` only when `alpha>=1/(r+1)`. At `theta=1/2`, plain lower sieve reaches `P4`; standard Richert weights reach `P3`; Chen's `P2` requires extra switching/distribution structure.
- [finite witness] G04 exhibited `761*769*773*787=356012480359<10^12`, while all four factors exceed `(10^12)^0.24≈758.58`, directly refuting the `N^(1/4-epsilon)`-rough `=>P2` shortcut.
- [proved_lemma] Even an ideal natural distribution level `theta=1` leaves prime detection `z=sqrt(N)` at the linear-sieve endpoint `s=2`, where the lower function is zero. Thus ordinary local sieve data remain parity-limited even under full level one.
- [shared correction] This has been recorded as C002 in `claims/CORRECTIONS_SESSION001.md`.

## 2026-08-28 — parent mathematical route C: exceptional-zero residual positivity

- [literature] Re-read Bhowmik–Grimmelt arXiv:2607.27282v2, Proposition 8.1. In the dangerous case `r~|N` and odd exceptional real character, the two leading terms are `S(N)N[1-B(beta,beta)N^{-2delta}]`, where `beta=1-delta`.
- [proved_lemma] For `0<delta<=1/4`, differentiation of `log B(1-delta,1-delta)` and the digamma integral identity give `d/d(delta) log B <= 8/3`. Hence `B(1-delta,1-delta)N^{-2delta} <= exp(-2delta(log N-4/3))<1` for `N>exp(4/3)`. Thus the leading cancellation is never exact; the residual is strictly positive and is `>> S(N)N min(1,delta log N)` for large `N`.
- [open] Proposition 8.1 only gives an error `O(S(N)N(delta log N)^{c'})` with an unspecified theorem constant `c'>0`, plus conductor and power-saving errors, and it remains an almost-all statement. The paper does not assert `c'>1`. Therefore in the tiny `delta log N` regime, the currently available error can swamp the genuine positive residual.
- [research target] A sign-sensitive error `o(S(N)N min(1,delta log N))` pointwise at the relevant multiples of the exceptional conductor would resolve this particular near-cancellation issue, though pointwise minor arcs and other cases would still remain.
- [reproducibility] `synthesis/PARENT_ROUTE_002_exceptional_zero_margin.md` contains the proof. A finite sanity check was attempted first with `mpmath` and failed because the isolated Python environment lacked that optional package; no package was installed. The retry used standard-library `math.lgamma` and confirmed the analytic bound on a small parameter grid. Files: `outputs/PARENT/exceptional_zero_factor_check.py` and `.txt`. The computation is explicitly not used as proof.

- [refinement to route C] Imported the standard ineffective Siegel zero bound `delta >>_epsilon r^(-epsilon)`. In the dangerous case `r|N`, this shows the positive relative margin `delta log N` asymptotically dominates both the relative power-saving term `N^(-epsilon_0)` (choose epsilon<epsilon_0) and the mixed conductor factor `r/phi(r)^2 << (log log r)^2/r` (choose epsilon<1). Thus among Proposition 8.1's displayed errors, the structurally sharp one is the Deuring–Heilbronn truncation term `(delta log N)^{c'}`; the separate minor-arc target exceptional set also remains. This refinement is now in `PARENT_ROUTE_002_exceptional_zero_margin.md`.
- [interpretation] Since the maximal allowed zero cutoff is `H1=c0 log(1/(delta log X))` and the density remainder is `e^{-cH}`, the proof architecture naturally produces a power `(delta log X)^{c c0}`. To resolve the positive margin by absolute-error domination one would need an available exponent strictly greater than one; Proposition 8.1 only guarantees a positive exponent. This suggests signed cancellation / sharper zero packet analysis rather than merely retuning the cutoff.


## 2026-08-28 — parent mathematical route D: fixed-reflection correlation criterion

- [proved_lemma] For any model `r` on `1<=n<N`, writing `f=Lambda-r`, `g=Lambda+r`, the exact fixed-target error is
  `Lambda*Lambda(N)-r*r(N)=sum_{n<N} f(n)g(N-n)=<f,R_N g>`.
- [proved_lemma] If `sum r(n)^2=O(N log N)` and `r*r(N)>=c0 N`, then `||f||2||g||2=O(N log N)`. Hence a target-uniform normalized reflection correlation `rho_N=|<f,R_Ng>|/(||f||2||g||2)=o(1/log N)` is sufficient for a linear positive lower bound on `Lambda*Lambda(N)`.
- [proved_lemma] Prime-power pairs contribute only `O(sqrt(N) log^2 N)` by the crude count of higher prime powers, so a linear-size von-Mangoldt lower bound yields an actual two-prime representation for sufficiently large N.
- [interpretation] This is materially weaker-looking than requiring square-root-scale uniform Fourier approximation: it asks only for about a logarithmic saving relative to Cauchy on one arithmetic reflection pairing. It may still encode the core difficulty, but it gives G10/G11 a precise fixed-N bilinear target.
- [independent cross-check] G09 independently derived the same structural need from transference: sub-2 individual restriction is impossible for sparse prime weights, while a phase-sensitive pair estimate `BR2` would restore pointwise two-sum transfer. Fourier inversion identifies BR2 with the same type of oscillatory reflected correlation.
- [artifact] Full proof and stress tests saved to `synthesis/PARENT_ROUTE_003_fixed_reflection_correlation.md`, SHA-256 `0c4c94d4cea77ace008a6b734273addf169a785adea0c28a3fd333915b67c07f`.

## 2026-08-28 — failed parent route E: use Li's `1.9728` constant as a direct contradiction

- [literature] Inspected Runbo Li, *On Chen's theorem, Goldbach's conjecture and almost prime twins II*, Mathematical Reports 28(78) (2026), DOI `10.59277/mrar.2026.28.78.1.2.39`, including the rendered PDF pages containing Lemma 3.1 and the final inequalities. Lemma 3.1 has `4D_{1,2}(N)` on the left; equations (9)–(34) yield `4D_{1,2}(N)>=7.8912 C(N)N/(log N)^2`, hence `D_{1,2}(N)>=1.9728 C(N)N/(log N)^2`.
- [attempt] Assume `N` is a Goldbach counterexample and try to use the numerical closeness `1.9728<2` to the Hardy–Littlewood prime-prime constant to force a contradiction.
- [refuted route] The argument does not work. Under `D_{1,1}(N)=0`, Li's `D_{1,2}` may simply consist entirely of semiprime complements. The theorem is a lower bound for the larger `P2` count and supplies no upper bound near `2 C(N)N/(log N)^2`; unrestricted semiprime-complement mass is expected on a larger `M_N log log N` scale. Therefore the numerical proximity `1.9728` to `2` has no squeezing implication.
- [decision] Retain only the localized parity-certificate route from G05/G06: extract a Chen witness supported on `Omega<=2` and seek a one-sided Liouville/Mobius-sensitive correlation on that witness. Any argument that compares the unweighted total `D_{1,2}` directly with the conjectural `D_{1,1}` constant is rejected.

## 2026-08-28 — parent route F: Huang–Li equation (18) audit and candidate repair

- [literature verification] Re-read the current arXiv HTML of Huang–Li `arXiv:2005.03811v2` (last revised 2022-08-28). Their lines corresponding to equation (18) still pass from the exact condition `k<(N-n)/alpha` to the rectangular conditions `k<(N-1)/alpha`, `n<N`, `n≡N (mod k)` without retaining `n<N-alpha k`.
- [finite_verified / algebra] Independent finite script `outputs/PARENT/huang_li_eq18_identity_check.py` verifies the exact triangular complementary-divisor form equals the original high-divisor sum, while the displayed rectangle differs by the wedge `W_alpha`; examples show the wedge can be order `N` at finite scale.
- [proved_lemma algebra] Exact wedge identity:
  `Rect_2(alpha)-S_2(alpha)=W_alpha(N)`, with
  `W_alpha=sum_{d<=alpha} mu(d)log(1/d) sum_{k<(N-1)/alpha} mu^2(dk)Lambda(N-dk)`.
  Expanding `mu^2(dk)=sum_{b^2|dk}mu(b)` turns it into prime counts in the interval `N-dK<n<N`, residue `n≡N mod [b^2,d]`, where `K=(N-1)/alpha`.
- [candidate repair] Huang–Li's **full** ordinary EH has `max_{y<=N}`. Thus after truncating `b<=B=(log N)^(A+4)`, the interval error is the difference of two EH-controlled endpoint errors. Grouping by `[b^2,d]` costs at most `tau_3` multiplicity and the same Cauchy–Schwarz logarithms as their `E_1(alpha)` estimate.
- [parent self-audit] The dangerous extension `b<=B -> b<infinity` remains small despite the extra factor `dK`. With
  `T=sum_{d<=alpha} d/phi(d) sum_{b>B}(b,d)/(b phi(b))`, gcd expansion gives
  `T << alpha log B loglog(3B)/B`. Hence the full extension error is
  `<< N log N log B loglog(3B)/B`, which is `O_A(N/log^A N)` already for Huang–Li's original `B=(log N)^(A+4)`.
- [parent self-audit] Huang–Li Lemma 2 can be Abel-summed uniformly on `R^(1/2)<=t<=R`, `R=N^theta`, for fixed theta. Retaining the previously suppressed boundary term gives
  `A(N) sum_{d<=R} d a_N(d) << R exp(-c sqrt(log R)) + R^(1/2)(log R)^3 loglog(3N)`.
  Multiplication by `K<=N/R` is `O_{A,theta}(N/log^A N)` for every fixed A. This materially strengthens the candidate repair but is not yet promoted until independent audit.
- [current-source check] Cantarini `arXiv:2607.09110v1` Theorem 7 assumes only endpoint classical diagonal discrepancy (2.1). Its proof explicitly imports the same rectangular `S_2=S_3-S_4+...` split. The wedge repair needs a varying lower endpoint `N-dK`, which (2.1) does not directly control. No v2/erratum was found in a targeted search. Current verdict: Huang–Li original theorem appears repairable under its full ordinary-EH input; Cantarini's displayed endpoint-only proof still lacks a demonstrated wedge-control step.
- [orchestration] G33/G34 adversarial audit packets are registered. Attempts to submit them encountered stale/reconcile window identities; no duplicate prompt was blindly replayed. They remain the required independent checks before any repair is upgraded to `proved_lemma`.
- [artifact] The strengthened derivation is in `synthesis/PARENT_ROUTE_005_huang_li_eq18_repair.md`; status remains `[candidate_repair]`.

## 2026-08-28 — parent route G: BV-hyperbola signed scalar criterion

- [key observation] Route 004 can be repaired without assuming full ordinary EH if its original cutoff is moved exactly to the Bombieri–Vinogradov hyperbola with logarithmic slack:
  `alpha=sqrt(N)/(log N)^L`, `K=(N-1)/alpha ~ sqrt(N)(log N)^L`.
- [proved_lemma / standard literature input] Choose a polylogarithmic square-divisor truncation `B=(log N)^C` and then choose fixed `L` sufficiently large that `alpha B^2 <= sqrt(N)/(log N)^D`. The maximal Bombieri–Vinogradov theorem then handles every modulus `[b^2,d]` arising both in the low-divisor term and in the missing wedge, including the wedge's two varying interval endpoints.
- [proved_lemma] At this cutoff, the low-divisor term satisfies `S1(alpha)=S(N)N+o(N/log^2 N)` uniformly in even N, using the Huang–Li squarefree expansion/coefficient lemmas but only standard BV for prime progression errors.
- [proved_lemma] The missing wedge `W_alpha` is also `o(N/log^2 N)` unconditionally. The b-tail and noncoprime terms are negligible; the infinite-b extension has error `<< N log N log B loglog(3B)/B`; and Abel summation of the wedge main coefficient gives exponential/log-power decay after multiplication by `K=N/alpha`.
- [definition] For `g=mu` or `mu log`, define endpoint diagonal discrepancies `Delta_g(k;N)` at the reflected residue `N mod k`. Define the single signed scalar
  `E_sc(N;K)=sum_{k<K,(k,N)=1} mu(k)[log k Delta_mu(k;N)-Delta_{mu log}(k;N)]`.
- [proved_lemma: conditional reduction] Exact decomposition at the BV hyperbola gives
  `R(N)=S(N)(N-C_mu(N))+E_sc(N;K)+o(N/log^2N)`.
  The squarefree reflected mass gives `|C_mu(N)| <= A(N)N+o(N/log^2N)`, while `1-A(N)>>1/log^2N` and `S(N)>=2C2`. Hence it is sufficient that only the negative part obey
  `max(0,-E_sc(N;K))=o(N/log^2N)`
  uniformly for every sufficiently large even N. This implies eventual Goldbach after subtracting proper-prime-power contamination `O(sqrt(N)log^2N)`.
- [interpretation] This target is formally much weaker than diagonal twisted EH: one signed scalar rather than L1 control of all moduli; cancellation across k and between mu/mu-log channels is retained; the positive part is unrestricted; and the modulus range is only `sqrt(N)` times a fixed log power.
- [open] No theorem currently proves this one-sided scalar estimate for every N. The immediate research target is now to expand it dyadically and seek Möbius/Type-II cancellation without averaging the Goldbach target.
- [artifact] Full derivation: `synthesis/PARENT_ROUTE_006_BV_signed_scalar_criterion.md`, SHA-256 `a4373fb07f8b7b0ac1c55a90735acbff86681e69f16bdc300034b910f8831650`.

### Route 006 follow-up: exact physical expansion and falsification of naive positivity

- [proved_lemma algebra] In the uncentered physical part of `E_sc`, put `m=N-n=kd`. Whenever the Möbius factors are nonzero, `m` is squarefree, `(k,d)=1`, and `mu(k)mu(m)=mu(k)^2 mu(d)`, while `log(k/m)=-log d`. Hence the physical part is exactly
  `- sum_{k<K,(k,N)=1} mu(k)^2 sum_{d<N/k,(d,k)=1} mu(d) log d Lambda(N-kd)`
  up to the already-separated `(k,N)>1` prime-power terms. The outer Möbius sign has disappeared into the nonnegative selector `mu(k)^2`; all parity sign is carried by the complementary factor `d`.
- [proved_lemma algebra] Since `mu(n) log n = -(Lambda*mu)(n)`, the same expression has a trilinear expansion with one inner Möbius variable and two von-Mangoldt factors. This suggests a Type-II/III treatment averaged over squarefree slopes `k`, rather than proving fixed-`k` Möbius-prime orthogonality separately.
- [finite_verified / falsification] `outputs/PARENT/esc_sign_scan.py` scanned 3237 finite even targets (dense small range plus deterministic larger samples). At `K=floor(sqrt N)`, the tempting pointwise conjecture `E_sc>=0` is false: `N=24532` gives `E_sc≈-334.96356583` (`E_sc/N≈-0.01365415`), and `N=36752` gives `E_sc≈-9.61478177`. Therefore Route 006 cannot be closed by a naive positivity lemma.
- [finite diagnostic] Dyadic decomposition of those negative examples shows the largest negative block is very small `k`: for `N=24532`, `[2,3]` contributes about `-0.10071 N` and `[4,7]` about `-0.04384 N`, while blocks near `sqrt N` contribute positively and eventually overwhelm them. For `N=36752`, `[2,3]` contributes about `-0.11152 N`. This is finite evidence only, but it says the worst obstruction may be concentrated in low internal slopes, while large-`k` averaging is often favorable.
- [finite_verified / refuted] A second attempted shortcut — pointwise positivity of the truncated complementary-divisor coefficient — is also false. Many squarefree semiprimes have negative coefficient; e.g. when one prime factor is below the cutoff and the other above it, the coefficient can equal `-log p`. This is exactly the local parity cancellation the hyperbola split is designed to preserve.
- [artifacts] `outputs/PARENT/esc_dyadic_probe.py/.txt` and `outputs/PARENT/esc_sign_scan.py/.txt` preserve the finite diagnostics. No finite experiment is used as proof.

- [2026-08-28T20:55:36.692163+08:00] [finite_verified/refuted] Tested the tempting exact-Route-006 one-sided conjecture `E_triangle(N;alpha)>=0` on a modest deterministic sample using `outputs/PARENT/route006_one_sided_scan.py`. The first overly dense scan timed out with no usable output; the reduced scan completed. Negative examples occur for all tested `alpha=c*sqrt(N)`: at `c=1`, N=13232 gives E_triangle=-2489.504..., E_triangle/N=-0.1881427; at c=0.75, N=12752 gives -0.179994 N; at c=1.25, N=12752 gives -0.138285 N. Therefore there is no naive algebraic/nonnegative sign principle for the exact triangular discrepancy. These finite examples use alpha comparable to sqrt(N), not the asymptotic alpha=sqrt(N)/log^L N, so they do not refute the actual asymptotic sufficient criterion. New target: only a one-sided lower bound relative to the unconditional positive margin S(N)(1-A(N))N is logically needed.


## 2026-08-28 — Route 006/007 adversarial correction and G38/G39 fork

- [G37 adversarial audit / repairable flaw] The exact triangular algebra, strict boundary `k<(N-n)/alpha`, `x_m=ceil(m/alpha)-1`, swapped mean term, and direct high-divisor identity all survived an independent hostile derivation and 24 finite boundary tests. However, the parent positivity step had weakened Huang–Li's squarefree baseline too far: `U(N)=A(N)N+o(N/log^2 N)` cannot safely be multiplied by `S(N)<<log N`, because the resulting error may dominate the guaranteed `N/log^2 N` margin. The correct input is Huang–Li's arbitrary-log-saving estimate `U(N)=A(N)N+O_B(N/log^B N)` with `B>3` (or more slack). Route 006 has been patched accordingly.
- [G37 presentation repair] The noncoprime `(k,N)>1` piece is safely `<<K(log N)^2 loglog N` (or `K log^3 N`), still power-negligible at `K~sqrt(N)log^L N`. The earlier bare `K(log N)^2` display was too casual and has been replaced by a safe bound.
- [Route 007] A sufficiently large Goldbach counterexample forces `E_triangle(N)<=-cN/log^2N`; hence some dyadic complementary-modulus block is at most `-c'N/log^3N`. This localizes any counterexample to a quantitatively bad parity block. Generic character expansion + Cauchy + large sieve only gives about `N(log N)^(3/2)` in the square-root range, far too weak; it does not exploit the reflected Möbius-prime structure.
- [G38 partial proved algebra] For a dyadic high-divisor block, expand `mu^2(dk)=sum_{b^2|dk}mu(b)`. Writing `b=gc`, `g=(b,d)`, one has `g|d`, `(c,d)=1`, and `b^2|dk` forces `k=g c^2 l`; the prime progression modulus is exactly `q=d g c^2=[d,b^2]`. Large `c` and large `g` tails are polylog-truncatable (`~N polylog/C` and `~N polylog/G`), leaving an unconditional BV-controlled wedge whenever `d g c^2` stays below `sqrt(N)/log^M N`. The unsolved range is therefore more sharply isolated than the raw `d>alpha` statement.
- [G38 finite diagnostic only] Raw high-divisor `S2` has positive and negative Möbius-parity parts each many times larger than `N`, with the final value arising from strong cancellation. Example: `N=100000,L=1`, `S2/N~0.634` while absolute signed pieces total about `20.8N`. Therefore absolute-value treatment of the high-divisor pieces is structurally hopeless; this is diagnostic, not proof.
- [G39 correction / parent retraction] A parent-side preliminary reading of Li 2026 Lemma 3.1 claimed that prime complements and `q1*q2` with both factors `>N^(1/3)` had the same pointwise certificate weight 4. G39's inspection of Wu 2008 Lemma 2.2 refuted the *method used to infer that table*: in nested `S(A_d;P,z)` terms, already extracted factors are not re-sieved; the sieve condition acts on the residual cofactor/switching variable. Reading the final `S_i` terms as gcd conditions on the original complement produces contradictions (e.g. would make Li's explicit four-factor terms identically zero). The claimed pointwise weight table is therefore withdrawn pending reconstruction from the ordered Buchstab factor history.
- [new direction] The Li/Wu route must be reconstructed from the two original Chen weighted inequalities plus exact Buchstab identities. The target is an exact configuration-level decomposition `certificate = prime contribution + semiprime contribution + signed Omega>=3 remainder`, followed by the weakest one-sided estimate that rules out the semiprime/higher-factor branches. No claim of a parity gap is made until this reconstruction is complete.


## 2026-08-28 — Route008 promotion, Route010 extremizer candidate, and corrected Li/Wu configuration route

- [proved_lemma / independently audited] G41 hostilely audited `synthesis/PARENT_ROUTE_008_joint_margin.md` and found no mathematical defect in
  `S(N)(1-A(N)) >> 1/log N`. The proof uses the least missing prime plus a universal missing-prime tail above `C log N`; G41 made the constants explicit (e.g. one fixed `C>=8` after threshold) and checked `S(N)<=N/phi(N)<<loglog N` for squarefree-error bookkeeping. Route008 is promoted to `proved_lemma`.
- [proved_lemma / sharpness] G41 independently confirmed the primorial family gives
  `S(N_y)(1-A(N_y)) ~ e^gamma/log N_y`, so the `1/log N` order is optimal for the squarefree baseline.
- [proved_lemma conditional reduction] Route006 is updated: the sufficient two-sided signed-error target can be relaxed from `o(N/log^2 N)` to `o(N/log N)`, since all other errors have arbitrary log savings while the independently audited positive baseline is `>>N/log N`.
- [proved_lemma conditional on Route006 identity] Route007 is updated: any sufficiently large Goldbach counterexample forces
  `E_triangle(N)<=-c N/log N`; hence at least one dyadic complementary-modulus block is `<=-c' N/log^2 N`. G41 independently checked this strengthened localization.
- [candidate_proved_lemma / G42] G42 solved the finite support optimization problem for `F(N)=S(N)(1-A(N))`: an exact downward-exchange theorem replaces any included larger prime above the least missing prime by the smaller missing prime while lowering both `F` and the support-product budget. This implies the exact optimizer over even `N<=X` has the longest feasible initial odd-prime support. Consequently G42 derives
  `min_{N<=X,2|N} F(N) ~ e^gamma/log X` and `liminf F(N) log N=e^gamma`.
- [candidate sharpened witness / G42] Combining the exact extremizer with Route007 gives, for a counterexample,
  `E_triangle(N)<=-(e^gamma-o(1))N/log N`; because the dyadic block count is `(log N)/(2 log 2)+O(loglog N)`, some block would satisfy
  `E_{triangle,H}(N)<=-(2 e^gamma log 2-o(1))N/log^2 N` (constant about 2.469). This awaits independent G43 audit before promotion.
- [proved_semiprime_weight_lemma] Correct reconstruction from Wu 2008 Lemma 2.2 restores the large-large Chen certificate fact by the proper residual-cofactor/Buchstab semantics: for a genuine semiprime `m=rs`, the Wu/Li point weight lies in `{0,1,2,3,4}`, and if `r,s>=N^(1/3)` then the weight is exactly 4, the same saturation level as a main-scale prime complement. The previous erroneous re-sieving interpretation remains retracted; the corrected derivation is in Route009.
- [heuristic no-go] Under standard Hardy-Littlewood calibration, the weighted semiprime certificate mass from the Route009 profile is about `11.69415 M`, exceeding Li's proved lower certificate `7.8912 M`; this is heuristic only, but it strongly argues that merely upper-bounding all semiprime certificate mass below Li's lower bound is the wrong parity strategy.
- [orchestration] G43 was registered and its hostile Route010 audit prompt submitted by reusing the old G38 front-end window. G38's durable backend continues independently. Submission must be reconciled by durable bind/file evidence before any retry; no blind replay is allowed.


### Route010 promotion after G43
- [proved_lemma / independently audited] G43 hostilely re-derived the one-prime threshold, the exact `B_p>T_p` tail inequality including p=3,5, the two-prime downward exchange, the exact initial-prime-support optimizer under `N<=X`, the consecutive-primorial asymptotic, and the dyadic block count. No counterexample/sign error found.
- [proved_lemma] `min_{N<=X,2|N} S(N)(1-A(N)) ~ e^gamma/log X` and `liminf_{2|N} S(N)(1-A(N)) log N=e^gamma`.
- [proved_lemma conditional on Route006 decomposition] Every sufficiently large Goldbach counterexample forces a dyadic block with `E_{triangle,H}<=-(2 e^gamma log 2-o(1))N/log^2N`, with constant `2.46909064980598...`. No missing factor 1/2.
- [minor wording repair] The minimizing family is characterized by its odd-prime support; arbitrary extra powers of those primes and of 2 leave F unchanged while `N<=X`.


### Route011 high-k BV wedge — independent audit status and modern theorem mismatch
- [G44 hostile audit / interim pass] G44 independently re-derived the dyadic mean cancellation, strict endpoints, exact `q=dgc^2=[d,b^2]` factorization, AP interval `(max(0,N-2dH),N-dH]`, main-term collapse, zero-free-region sum, per-H truncation tails, noncoprime prime-power bound, and weighted maximal-BV Cauchy bookkeeping. No false inequality found.
- [repair] The first Route011 draft had the proof order reversed: it collapsed the infinite c-Euler product before restricting to BV-sized moduli. Correct order is `truncate g,c -> apply BV -> extend truncated main-term tails -> collapse Euler product`. The repaired per-block tails are safely `N log^3N/G + N log^3N/C`; taking `u=v=A+8` and `R(A)>=beta(2A+20)+u+2v` closes the per-dyadic high-k bound.
- [finite diagnostic only] G44's corrected audit script printed `all finite audit checks passed`; the parent tool harness timed out after that output, so this is retained only as a finite sanity check and not used as proof.
- [G38 completed integration] G38 RESULT confirms the exact expansion and unconditional BV wedge, and proves the precise failure of current beyond-square-root theorems: Lichtman has adequate growing-residue uniformity but requires triply-well-factorable weights; Maynard III has uniform residues but convenient factor-size hypotheses; Pascadi has weight/fixed-residue restrictions; Runbo Li 2026 has structured high levels but fixed-residue hypotheses and its balanced Q1~Q2~N^(1/4) case violates the displayed bilinear size condition.
- [one-sided caution] Prime d has favorable sign `-mu(d)log d>0`, but discarding all favorable parity layers and crudely bounding only dangerous even-Omega d is hopeless: G38 finite endpoint-slice diagnostics show negative even-parity mass alone can be several times N while the final signed slice is only a few percent of N. Cross-parity cancellation is essential.
- [precise parity core] Expanding `-mu(d)log d=(Lambda*mu)(d)` shows the critical square-root block has geometry `k~N^(1/2), a~b~N^(1/4)` in a reflected prime trilinear form. Maynard III explicitly identifies balanced x^(1/4)-type convolutions as an obstruction to fully uniform large-modulus distribution. Friedlander–Iwaniec's asymptotic sieve likewise identifies a Mobius-signed bilinear hypothesis (B), not the classical remainder level alone, as the parity-breaking input.
- [new direction] Do not assume the only remaining obstruction is the square-root central box: Route007's bad block may also occur at small fixed k, where it becomes a fixed-target Mobius-prime correlation. A new margin–support coupling route should exploit the fact that small k coprime to N are available only when N misses corresponding small primes, which simultaneously enlarges the Route008/010 positive baseline.


## 2026-08-28 — Route012 margin–support coupling

- [candidate proved lemma] Defined q(N) as the least odd prime not dividing N. Since every odd p<q divides N,
  S(N) >= 2 C2 prod_{3<=p<q}(p-1)/(p-2), while q∤N gives 1-A(N)>=1/(q(q-1)). Thus
  F(N)>=L(q):=[2 C2/(q(q-1))] prod_{3<=p<q}(p-1)/(p-2), with L(q)~e^gamma log(q)/q^2.
- [exact support coupling] Because N is even and all odd primes below q divide N, every k>1 with (k,N)=1 is odd and q-rough, hence k>=q.
- [combined counterexample localization] Combining Route010's negative total witness with Route011's high-k BV wedge leaves the negative mass in support-dependent middle blocks. A dyadic block is empty when 2H<=q, not merely H<q. The corrected number of potentially relevant low/mid blocks is J_q <= log(2H0/q)/log 2 + O(1), H0=sqrt(N)log^R N.
- [self-audit correction] The first draft incorrectly used log(H0/q) and claimed q>=H0 eliminated all low blocks. This was corrected before external audit: the exact condition is 2H>q, and only q>=2H0 (up to dyadic endpoint convention) eliminates all low blocks.
- [new witness] A hypothetical counterexample therefore forces some block E_{triangle,H} <= -(1-o(1)) F(N)N/J_q; using max(Route010 baseline,L(q)) gives an N/log N block when q is fixed, versus the sharp N/log^2 N universal primorial regime.


## 2026-08-28 — G44 final audit and Route011 promotion

- G44 final RESULT refuted Route011's first AP-main-term formula as written: after separating `(q,N)>1`, the actual BV main term retains `(d,N)=1` and `(c,N)=1`; the unrestricted c-Euler product was not the physical coprime main term.
- G44 repaired the lemma. The corrected coefficient is `A(N)h(d)` on `(d,N)=1`. The weighted partial sum `V_N(R)=A(N) sum mu(d)h(d)log(d)/d` tends to `-S(N)` by Huang-Li Lemma 2, rather than to 0. The same `-S(N)` constant cancels between the two physical d-endpoints, while the unweighted partial sum has classical zero-free-region decay.
- Parent Route011 was rewritten with this coprimality-aware main term and endpoint cancellation, preserving the required order `truncate g,c -> coprime maximal BV -> extend tails -> Euler product`.
- Status promoted: repaired high-k per-dyadic lemma is now `proved_lemma` after independent hostile audit. It gives arbitrary log saving for each H >= sqrt(N) log^{R(A)} N, with explicit safe bookkeeping R(A)=beta(2A+20)+3A+34 (up to harmless slack).
- G44 RESULT SHA256 is recorded separately; no local Lean/lake compile and no push.


## 2026-08-28 — Route013 one-hole extremizer

- [candidate proved lemma] For a fixed least missing odd prime q, any finite support containing all p<q and omitting q can be reduced, without increasing F, to a one-hole prefix D_{q,y}={p<q} union {q<p<=y}. For an inversion p missing < r included: either deleting r lowers F, or adding r was beneficial, which implies A>T_r>T_p and Route010's exchange lowers F by r->p.
- Along the one-hole prefix, the exact marginal condition for adding p is b_q B_p > T_p. Uniform comparison shows every p<=(1-eps)q^2 is beneficial and every p>=(1+eps)q^2 is harmful for large q. Thus any minimizing cutoff y_q=(1+o(1))q^2.
- Evaluating the one-hole prefix at y_q gives the constrained minimum M(q)~2 e^gamma log(q)/q^2, strengthening Route012's elementary L(q)~e^gamma log(q)/q^2 by asymptotic factor 2 when q grows.
- Finite diagnostic route013_one_hole_probe.py (Euler products truncated at 2e6) found minimizing y/q^2 rising from 0.63 at q=7 to 0.914 at q=251, and M(q)/(2e^gamma log q/q^2) falling toward 1 (about 1.081 at q=251). This is diagnostic only.
- [heuristic second-order observation, not promoted] The marginal equation suggests y/q^2=1-1/(2log q)+o(1/log q) and M(q)~e^gamma(2log q+1)/q^2; this is not yet claimed as a proved lemma.


## 2026-08-28 — G45 audit and Route012 promotion

- G45 verdict: Route012 survives hostile audit with an exact dyadic-phase wording correction and a small exact q-only strengthening.
- Exact new strengthening: `F(N)>L(q)/B_{>q}`, `B_{>q}=prod_{p>q}(1-1/(p(p-1)))`; asymptotically this is still `e^gamma log q/q^2`.
- Exact power-of-two low/mid block count: `J_q=max(0,ceil(log2 H0)-floor(log2(q/2))-1)`. The condition `q<2H0` is only an upper-envelope condition and does not force an actual dyadic block because of phase. If `J_q=0`, Route010 total negativity plus Route011 high-block smallness already contradict a sufficiently large counterexample. If `J_q>=1`, the support-coupled pigeonhole witness is valid.
- Parent Route012 was rewritten accordingly and promoted to `proved_lemma` after G45 hostile audit.


## 2026-08-28 — Route014 budgeted one-hole extremizer

- [candidate proved lemma] Added the actual support-product budget to the fixed least-missing-prime extremizer. The deletion/exchange descent does not increase either F or sum log p, so the budgeted extremal search reduces to one-hole prefixes.
- For actual N, the maximal feasible prefix cutoff Y satisfies theta(Y)-log q <= log N, hence Y~log N. Combining this with Route013's intrinsic p~q^2 marginal threshold gives y_*(N,q)~min(q^2,log N).
- Candidate two-parameter margin: F(N)>=(e^gamma-o(1))[log y/q^2 + 1/y], y=min(q^2,log N). In q^2>=log N this becomes e^gamma[1/log N + loglog N/q^2] to leading order and refines taking separate maxima of Routes010/013.
- First finite support-budget probe timed out because it rescanned all supports for every budget; no mathematical output was obtained. It was replaced by an equivalent cost-sorted single pass.
- Optimized finite hostile probe exhaustively checked all supports from the first 13 odd primes for q=3,5,7,11,13,17 at every support-cost budget; no non-prefix support beat the best feasible one-hole prefix. Diagnostic only.


## 2026-08-28 — G46 audit and Route013 promotion

- G46 hostile audit found no counterexample to the one-hole reduction, exact marginal criterion, p~q^2 threshold, leading 2e^gamma constant, or support-coupled 4e^gamma log2 constant.
- Parent Route013 was repaired to make the lower-side cutoff proof explicit: if a minimizer lies below (1-eps)q^2, PNT supplies a prime in a fixed-proportion interval and successive additions through that prime are all beneficial.
- Route013 now uses G45's exact actual positive dyadic count J_q; if J_q=0 a counterexample is already impossible after Route011 high-block removal.
- G46 also audited the sharper second-order asymptotic M(q)=(2e^gamma log q + e^gamma + o(1))/q^2 using a standard strong Mertens-product error. Only the leading term is needed for later witness bounds.
- Status promoted: Route013 proved_lemma after independent hostile audit.


## 2026-08-28 — G47 promotion, Route015 withdrawal, Route016 support mismatch

- G47 hostile audit completed. Route014 survives as a leading-order budgeted one-hole extremal lemma after three repairs: explicit arbitrary-(q,X) feasibility, a PNT beneficial-addition bridge in the Y~q^2 transition, and additive error bookkeeping for lower-order strict-improvement claims.
- Route014 was promoted to proved_lemma_after_G47_hostile_audit. Its sharper audited form is M(q,log(N/2)) = e^gamma log y/q^2 + e^gamma/y + o(1/y), y=min(q^2,log N).
- Hidden form-feed corruption from earlier Python string serialization was found in Route014 (4 instances) and Route015 (2 instances), all of the form formfeed+"rac" where LaTeX "\\frac" was intended. All six were repaired; Routes014-016 were rescanned and contain no non-whitespace control characters.
- Parent rechecked Lichtman 2023 Proposition 6.1 and found a substantive omitted hypothesis in Route015: d must lie in D^well(D), i.e. p1...p_{m-1} p_m^2 < D for every m. For semiprime d=p1 p2~D, the m=2 condition d p2<D excludes any polynomial-size balanced second factor. Therefore Route015's formal 57/112 modulus / 55/112 H number was an out-of-hypothesis substitution and is withdrawn.
- Correct large-residue triply-well-factorable level for Goldbach alpha=1 and Kim-Sarnak theta=7/32 is min(66/107,153/256)=153/256, not 66/107. The raw Route006 balanced-semiprime weight is not TWF.
- Route016 directly tests Lichtman's underlying Main Proposition with a balanced p*r modulus. Exhausting all assignments of the two prime factors among Q1,Q2,Q3 shows the standard convolution length nu=1/5 is uncovered for every modulus level vartheta>1/2. The first two MainProp inequalities already give the gap 1/2-3 vartheta/4 <= nu <= vartheta/2. A saved finite exponent-slot probe found no feasible assignment at vartheta=.5001,.51,.55,.59.
- This is a current theorem-hypothesis mismatch certificate, not an impossibility theorem for a new spectral estimate.


## 2026-08-28 — G48 moderate-H frontier integrated

- G48 completed with no unconditional whole-block fixed-power extension below H=N^(1/2). The repaired Route011 logarithmic high-H wedge remains the only whole-block theorem among the checked AP inputs.
- Genuine structured excision: Maynard III Theorem 1.2 gives arbitrary-log-saving discrepancy for exact three-box modulus subfamilies in the strip 0.499<eta<0.5, with fixed exponent slack and after a terminal moving-endpoint truncation. This is not a whole-block estimate because rough top-scale semiprimes survive.
- Maynard III Theorem 1.1 has the right full residue uniformity but an error far above the Route007 witness scale after conversion to Lambda weights.
- G48 independently confirms the rough squarefree semiprime family d=pr, p,r~N^((1-eta)/2), mu(d)=+1, survives in every fixed eta<1/2; -mu log=(Lambda*mu) merely moves parity to the complementary factor.
- Lichtman large-residue formal level for Goldbach is 153/256, but TWF support fails on the raw semiprime coefficient. Pascadi/Runbo Li advances have fixed-residue and/or product-geometry mismatches.
- Next parent direction: reindex the dyadic block by m=dk and test whether the complete divisor identity sum_{d|m} mu(d)log d=-Lambda(m) creates cancellation inside one fixed m. A unique-divisor shell would refute a purely combinatorial escape.


## 2026-08-28 — Route017–019 audit mirror checkpoint

- Mirrored Route017 moderate-H frontier, Route018 full-range unique-shell obstruction, dependency-free finite probes, the failed sympy-only probe, Route019 FI-neutralization identity, and G49 orchestration into audit/ACTIVITY.jsonl.
- Route018 has been strengthened to every fixed 0<eta<1/2; G49 originally began from the earlier >1/3 version and still needs explicit audit of the strengthened eta<=1/3 cases before promotion.
- No Lean/lake was run.


## 2026-08-28 — G49 final / Route020 / Uniform Titchmarsh audit mirror

- G49 finalized and passed Route018, strengthening the unique-shell negative-summand obstruction to every fixed 0<eta<=1/2 and correcting the full-divisor-lattice wording across the alpha split.
- Route020 proved a universal direct-semiprime mismatch for Lichtman's MainProp at convolution length nu=1/5: every two-prime modulus box with total exponent >1/2 fails all three possible empty-slot placements. Exact rational probe passed.
- A brute-force search for a universal bad nu timed out and produced no conclusion; the exact nu=1/5 proof supersedes it.
- Recovered Assing--Blomer--Li Uniform Titchmarsh primary TeX. Its large-shift uniformity matches the reflected Goldbach geometry, but applicability to the Route018 truncated Möbius-log divisor shell remains open and is the next parent route.
- Source extraction encountered two tool-format failures (gzip misnamed .tar; unsupported Format-Hex -Count), both harmless and superseded by successful Python gzip extraction.
- No Lean/lake; no push.


## 2026-08-28 — Route021 pre-DFI checkpoint

- Mirrored G50 exact-once submission, ABL Type-II proof-structure mismatch, the harmless PowerShell regex failure, character-convolution limitation, DRZ withdrawal/source-fetch history, recent fixed-modulus Kloosterman literature, and the Ramanujan-sum interpretation mu(q)=c_q(1).
- The current concrete test is whether the still-valid older DFI arbitrary-coefficient bilinear Kloosterman-fraction bounds can replace ABL's smooth-modulus thm-dr step on q1,q2 after Cauchy. This requires an exact calculation of the effective numerator relative to q1 q2 lengths in the Goldbach large-shift regime.
- No Lean/lake; no push.


## 2026-08-29 — Route021 and semiprime-support follow-up

- Persisted Route021: ABL large-shift geometry matches reflected Goldbach, but Möbius weight lands on q1,q2 Kloosterman modulus variables; published Type-II has no arithmetic modulus coefficient slot.
- For fixed n1,n2,h, ABL phase rewrites exactly as DFI Kloosterman fraction after m=Cq1,n=Bq2; large shift numerator is only x^o(1) relative to product length.
- Exact exponent audit: DFI Theorem 2 saves only for nu<1/94; at nu=1/5 it is worse than trivial q1q2 counting by x^(89/480+o(1)).
- Keeping h and using Bettin-Chandee still saves only for nu<1/32 or nu<1/14; at nu=1/5 gaps are 27/200 and 9/80.
- G50 exact checker found Route020 universal semiprime mismatch depends on residue exponent rho: valid for Goldbach rho=1, false at rho=0; Q1-Q2 threshold rho=16/35 and explicit rho=0 T=.505 strict feasible box.
- Observed dangerous d=pr layer has mu(d)=+1 constant; narrowed target to direct large-residue distribution for semiprime moduli sum_{p~P,r~R} E(N;pr), potentially avoiding a general Mobius-modulus theorem.
- Primary source lemma:Factorable retains q,r1,r2,s1,s2,n1,n2,h jointly and supports large residue a<x^(1+eps); need check whether two-prime modulus support can enter this lemma outside MainProp slot geometry.


## 2026-08-29 — G50 integration and Route022

- G50 completed hostile audit, SHA 8910ca52...; repaired Route020: Goldbach rho=1 mismatch survives, residue-universal wording false, exact rho threshold 16/35.
- Rewrote Route020 with rho retained and exhaustive one-/two-slot semiprime audit including bundled whole-pr cases.
- Verified in primary TeX that MainProp Cauchy variables r1,r2 are copies of r=q2_prime*q3_prime; lemma:Factorable does not create extra intrinsic factors for a semiprime modulus.
- Verified DoubleDivisor is absolute average over all q and hence controls semiprime subsets when applicable, but only for counted integers with two explicit rough variables and Q<=(x/M)^(2/3-o(1)).
- Derived exact Goldbach direct-semiprime envelope Tmax(nu)=max(153/256-7nu/8,1/2,57/160+3nu/5); bad window [25/224,23/96].
- Standard separate-subsum Heath-Brown estimates cannot remove bad window merely by raising k: k=3 has nu=1/6 block, k=4 nu=1/8, every k>=5 contains nonzero j=5 block with m_i=1,n_i~x^(1/5).
- Persisted Route022 and exact-rational probe; all bad-window crossings, HB witnesses, and DoubleDivisor exponent ceilings passed.


## Browser dispatch fail-closed events
- Manual UIA G51 launch failed before send: initial SetValue draft vanished, subsequent composer absent. Durable dispatch remains unsent; no Enter on prompt.
- Manual UIA G52 launch failed before send: clipboard paste readback length 11 mismatched full prompt. Durable dispatch remains unsent; no Enter on prompt.


## 2026-08-29 complement-pairing audit
For squarefree `m`, the full divisor identity gives

`-sum_{d|m,d>alpha} mu(d) log d = sum_{d|m,d<=alpha} mu(d) log d`.

After `e=m/d`, the RHS is `mu(m) sum_{e|m,e>=m/alpha} mu(e)(log m-log e)`. This is not the Route011 high-`k` physical coefficient. Re-reading Route006 shows these complementary low-`d` terms are exactly the already-controlled wedge `W_alpha`; removing that wedge leaves the same signed scalar `E_sc`. Thus the apparent cross-shell complement pairing is not a new BV shortcut.


## Route023 exact cross-j Heath--Brown cancellation
Derived `A_j(n)=tau_j(n) log n/j`. For squarefree `Omega(n)=r`, the all-`m=1` coefficient is `log n sum_j (-1)^(j-1) C(k,j) j^(r-1)`, equal to `log n` for `r=1` and zero for `2<=r<=k`. Therefore for `k>=6`, the Route022 five-factor `x^(1/5)` composite witness cancels exactly across `j`; Route022 is a separate-subsum obstruction only. Full cancellation reconstructs the prime indicator, so a useful *partial* regrouping remains open. See `synthesis/PARENT_ROUTE_023_cross_j_HB_cancellation.md`.


## Route024 — Pascadi / Blomer--Pascadi 2026 interface
New complete-Kloosterman bilinear results are technically relevant but do not black-box repair the balanced semiprime MainProp failure: at `nu=1/5`, balanced `T>1/2` already violates `Q1<N` or the pre-DI Cauchy diagonal `N^2 Q2 Q3^2<x`. Naive pre-square Fourier completion creates a full dual variable of length `c`; BP Theorem 5.5 then gives no power saving and is worse than the direct `HS` bound by `x^(1/8+o(1))` at `T=1/2`. See `synthesis/PARENT_ROUTE_024_pascadi_blomer_kloosterman_interface.md`.


### Correction: Burgess alone does not kill the pure j=5 block
Character orthogonality leaves an average over about `phi(q)` characters; its normalization cancels their count, not an extra factor `q`. One Burgess saving therefore gives a discrepancy of order `x q^{-delta}`, not `x/q`. Even four `L^4` character norms plus one Burgess supremum gives `N^3 q^{-delta}` for five equal `N=q^(2/5)` factors, while the AP main scale is `N^5/q=q`; this would require `delta>=1/5`, much stronger than Burgess. The prior transient claim was retracted immediately and is not used.


## 2026-08-29 — G51/G52 final integration and Route025
- Route021 survives hostile audit; ABL moving-modulus coefficient mismatch verified; DFI/BC/Wright thresholds 1/94,1/32,1/14,1/36; DRZ withdrawn excluded.
- Route022 direct semiprime nu-envelope verified, but HB unavoidability refuted as stated by subproduct regrouping; full envelope extended to nu<1/2; Factorable map corrected R=Q3 prime rough, S=Q2 prime rough.
- Exact 9-assignment audit: at nu=2/5,T=1/2 feasible smaller prime exponent iff 1/10<=a<=1/5; balanced a=b=1/4 fails at nu=1/5 and 2/5, restoring a joint within-layer obstruction.
- Iwaniec 2022 prime-modulus true-order large sieve, Friedlander-Iwaniec 2026 restricted-support large sieve, Baier sparse large sieve and BMS additive-energy sparse large sieve inspected. Baier t=1 requires short-interval balanced semiprime product density; BMS is additive rather than multiplicative-character large sieve.
- BMS arXiv payload was raw gzip TeX; Windows tar emitted malformed-archive errors. Existing payload was subsequently decompressed with Python; no mathematical mutation from failed tar.


## 2026-08-29 — Routes026-029, G53/G54, Nguyen tau_k frontier
- Ideal Q^2/log^2Q balanced-semiprime character LS yields unweighted x/log^2x, but Route006 log d weight returns x/log x; one log still missing in primorial-like worst regime.
- Single-point test proves generic quadratic character LS constant cannot beat balanced-semiprime primitive-family size Q^2/log^2Q; missing third log must use coefficient-specific/pre-Cauchy/cross-parity structure.
- Fully balanced Omega=j modulus layer ideal scaling after log d is x/log^(j-1)x; Omega=2 uniquely critical among even balanced layers, Omega>=4 already below x/log^2x scaling target.
- Pure j=5 sector is localized tau5/log convolution; general tau5 pointwise exponent remains 9/20 and general k>=5 reaching 1/2 is open.
- G53 prompt submitted exactly once after fail-closed UI retries; conversation 6a923dc1-6220-83e8-87f3-dc3564dc7846; hostile audit of Route025 active.
- G54 task/dispatch created. Manual reuse of completed G52 window failed closed; G52 exact-closed; new LWS attempt spawn_6768ff2f71ac4d28 opened HWND 18746576 but editor did not appear within 20s, so prompt not sent as of last check.
- Recovered primary TeX. Theorem permits d<X^(293/584) for k>=4 only on squarefree moduli with large X^(1/1168)-smooth part >X^(71/584); balanced p,r~X^(1/4) have smooth gcd 1 and are excluded. Implied constant depends on fixed residue a, another Goldbach growing-residue mismatch.
- Nguyen arXiv source Windows tar parse failed and a regex grep used an invalid backslash escape; Python/gzip recovery and literal grep succeeded, no mathematical mutation.


## 2026-08-29 Route031 — small-prime extraction / fivefold rough tail
- **route031.normalization_correction**: Restoring ABL outer variables tightens G51 DFI final-block threshold from 1/94 to 1/190; retaining h with Bettin-Chandee gives final threshold 1/72.
- **route031.rough_tail**: For pure j=5 balanced-semiprime box, all five x^eps-rough original variables give O_eps(x/log^5 x) tuples; each nonzero target difference has O(1) balanced semiprime divisors. After two log weights: O(x/log^3 x), plus negligible exact-diagonal x^(1/2+o(1)).
- **route031.created**: Created PARENT_ROUTE_031_small_prime_extraction_and_fivefold_rough_tail.md and exact threshold probe. Small-prime BC block remains pending theorem-hypothesis audit; no Goldbach claim.

- **route031.wright_final_normalization**: Restored ABL outer variables for Wright raw theorem: five final thresholds are 1/32,1/30,1/76,1/66,1/24; overall nu<1/76. Wright packaged AP theorem has |a|<=X/12 (dispersion <=X/3), so it cannot directly handle Goldbach large residue; only raw theorem embedded in ABL remains relevant.


## 2026-08-29 Route032 — medium-prime gap partition
- **route032.medium_gap_partition**: Introduced y=exp((log x)^1/10), z=x^1/100. If all five j=5 variables avoid prime divisors in [y,z], Selberg/Brun gap sieve gives tuple density log^(-9/2); after HB+high-divisor logs and O(1) balanced-semiprime divisor multiplicity: O(x/log^(5/2)x)+x^(1/2+o(1)).
- **route032.fine_extraction**: Fine multiplicative intervals with Delta=log^-20 isolate a unique medium prime short factor on good cells; repeated-prime-in-one-cell exceptions are o(x/log x). Each remaining cell is separable with short prime length exp(log^.1 x)<=S<=x^.01 and only polylog many cells.
- **route032.open_interface**: Only MP-AM remains: source-level BC/Wright-in-ABL audit for arithmetic modulus weights at nu<=1/100. Exponent thresholds are favorable (BC 1/72, Wright raw 1/76), but theorem hypotheses not yet promoted.


## 2026-08-29 Route032 weighted dispersion / low conductor audit
- **route032.weighted_zero_frequency_stability**: Drappeau source audit: bounded arithmetic modulus weights lambda_q survive centered dispersion. X2=X3 is pairwise; X1-X3 reciprocal-modulus/large-sieve bound is stable under |lambda|<=1; short-copy n1=n2 diagonal is absent after gcd extraction for support >1.
- **route032.low_conductor_interface**: ABL u_R covers only conductor>R. Medium-prime fine-cell coefficient is uniformly Siegel-Walfisz for polylog conductors since S>=exp((log x)^.1) and width S/log^20 x dominates SW endpoint error. Exact induced-character multiplicity bookkeeping remains pending.
- **route032.rejected_subset_shortcut**: Rejected false shortcut: semiprime modulus subset is not dominated by ABL full-modulus result because ABL gives a signed q-sum/high-conductor u_R estimate, not L1 absolute discrepancy.


## 2026-08-29 Route032 rough-conductor/gcd simplifications
- **route032.rough_modulus_no_low_conductor**: For balanced squarefree semiprime q=pr with p,r>=x^(1/4-rho), choosing R=x^rho0<prime-factor size gives u_R=u_1 exactly: every nonprincipal conductor is p,r,or pr.
- **route032.support_adapted_gcd_cutoff**: Use K=S^(1/2) for medium-prime cell. Prime short-variable diagonal and any shared balanced-modulus prime lie in large-gcd tail; small-gcd main region has q0=n0=1. Large-gcd tail gains at least exp(-c(log x)^.1) after Cauchy.
- **route032.lambda_coprime_candidate**: Candidate simplification: keep (q,a1a2)=1 inside bounded modulus coefficient lambda_q instead of ABL Möbius delta1,delta2 expansion. If source audit passes, small-gcd phase is directly Bettin-Chandee with m=s2q1,n=s1q2; worst BC exponent at nu=.01 is .993. Mellin separates smooth alpha(xi q1q2) coupling.


## 2026-08-29 Route033 — weighted large-residue short-prime Type-II
- **route033.created**: Built weighted large-residue short-prime Type-II proof reduction for rough balanced semiprime moduli. Uses u_R=u_1, K=S^1/2 gcd split, lambda-supported coprimality instead of delta expansion, ABL large-a phase, and published Bettin-Chandee.
- **route033.bc_final_bound**: For S=x^nu, fixed short pair BC exponents are 39/40+9nu/5 and 15/16+15nu/8. After S^2 and M/Q^2=S^-1, variance saving at nu=1/100 is 7/1000; Cauchy gives D_lambda << x^(1-7/2000+o(1)).
- **route033.scope**: If hostile audit passes, Route032 removes the specific fixed j=5 balanced-semiprime hostile cell at o(x/log x); does not prove full Route006 or Goldbach.


## Route034 full coverage of Route025
# Parent Route 034 — Route025 full coverage by the medium-gap partition

Date: 2026-08-29

Status: **proved coverage reduction conditional only on the weighted analytic lemma Route033.**

Route025/G53 obstruction is one underlying pure j=5 five-tuple geometry; medium-gap partition is tuplewise before regrouping, so Route033 would delete all 30 G53 regrouping witnesses at once. Gap-sifted sector is unconditionally o(x/log x).


## Route035 canonical Omega=4 upper-sieve deletion
Derived that canonical ordered four-prime root-adjacent sector is absolutely o(N/log^2 N): root-adjacent p1p2>alpha forces all four primes into a polylog quarter shell; fixing first three primes and applying a dimension-two upper sieve to t and N-A t recovers the reflected-Lambda logarithm. Proper prime powers are power-negligible by CRT root counting. This does not solve Omega=3 transport or unbalanced higher-Omega cells.


## Route036 exact balanced-semiprime nu window
Fixing actual modulus proportions u_p=u_r=1/4 and exhausting all MainProp slot maps gives usable strict windows nu in (0,1/32) or (1/4,9/32). This reveals new perfectly balanced j=3 and j=4 direct-MainProp witnesses: grouped exponents 1/6,1/3 and 1/8,1/4,3/8 respectively miss the open window (j=4 hits only endpoint). Route033 only removed j=5 obstruction, not all balanced semiprime HB blocks.


## Route037 medium-gap extension to j=3/j=4
Generalized Route032: any full-scale fixed HB cell with r>=5 independent positive-length original variables is handled by the same dichotomy. All-gap-sifted sector is O(x log^(2-0.9r)); medium sector extracts a prime s in [exp(log^.1 x),x^.01] and reduces to the G55-audited Route033 short-prime BC interface. Möbius variables are harmless on squarefree support. Thus the new perfectly balanced j=3 (r=6) and j=4 (r=8) witnesses are removed. Remaining global issue is low-effective-factor cells.

2026-08-29T11:18:21.339347 PARENT created G59 hostile audit: 2025-26 bilinear Kloosterman versus four-effective-factor j=2; spectral-only shortcut rejected because finite-place a^theta is distinct.

2026-08-29T11:29:22.001696 PARENT Route038: proved partial cross-j cancellation for t>=1 fixed nonunit Mobius slots; C_{K,t}(R)=0 when t+Omega(R)<=K. For K=5,t=2, G58 j2 residual Omega<=3 cancels exactly; first survivor Omega=4. G58 scope corrections appended to Route037.

2026-08-29T11:40:46.402765 PARENT Route039: high-order HB. J2 covered for K>=9 by binary divisor theorem; J3 candidate covered for K>24 by Maynard Triple; stable survivor is four x^(1/4) long factors, exactly matching Maynard uniform-residue obstruction. Route035 already deletes canonical four-prime sub-sector.


## 2026-08-29 Route040 effective-factor compression
- Corrected Route023: proper prime powers survive the t=0 pure-sector finite difference with exactly Lambda(p^e)=log p; the missing j=0 value is nonzero.
- Proved exact compressed coefficient A_{K,s}=(-1)^(s-1), independent of K. Therefore the four-effective-factor term has coefficient -1 for every K>=4; high HB order relocates but does not weaken the parity endpoint.

## 2026-08-29 Route041: stable F4 high-divisor complement
Derived exact identity T4=sum_n F4(n)mu^2(m) C_alpha(m), C_alpha=sum_{d|m,d>alpha}mu(d)log d = -Lambda(m)-sum_{d<=alpha}mu(d)log d. Thus stable F4 splits into -sum_p log p F4(N-p) plus a low-divisor F4 AP term. Current literature check: Drappeau explicitly notes sum_p tau_k(p-1) for k>=3 is far from current methods; ABL uniform Titchmarsh does not supply tau4 shifted-prime. Root-adjacent sign probe corrected endpoint convention; balanced complement C_alpha positive but genuine negative Omega>=4 regions exist. Next: audit whether low-divisor F4 term is already covered by divisor-function AP estimates.

### Route041 exact F4 divisor-function formula
Added exact identity F4(n)=log n*(tau4(n)/4 - tau3(n) + 3 tau2(n)/2 - 1), n>1. Therefore Route041 low-divisor half reduces to tau2/tau3/tau4 AP distributions; only tau4 is a genuinely new divisor-function input.

## 2026-08-29 Route042 — F4 one-sided bridge obstruction
Derived exact Fs/tau_s formula and pure-tail identity: sum_{s>=4}(-1)^{s-1}F_s = Lambda + log n(3/2 tau2 - 1/3 tau3 -3). Therefore Route010/014 global negative-margin constants cannot be assigned directly to F4 alone without controlling s>=5 in the same localization. G62 Needed-F4 remains safe sufficient input, but a one-sided F4 constant bridge is unproved.

## 2026-08-29 Route043 — Iwaniec prime-LS F4 endpoint
Checked Iwaniec 2022 primary source. Theorem 2 needs N<=Q^2 log^-8 and gain Q^2/log D with D=Q/sqrt N; at F4 pair length P^2, D=1/constant and no growing gain. Theorem 4 reaches N=Q^2 with Q^2/log Q only after multiplying coefficients by crop 1-log n/log N. On a localized endpoint pair u~P^2 this crop is O(1/log P); removing it loses log^2 and gives effective >=P^2 log P. Enlarging Q to Pt yields effective P^2 t^2 log P/(log t)^2, no improvement. Sequential CRT tensorization therefore does not close F4.

## 2026-08-29 Route044 — low-divisor F4 BV endpoint
Primary check of Nguyen generalized divisor AP: for k>=4 generic averaged theorem is only every fixed theta<1/2; theta>=1/2 is listed open. Therefore d<=sqrt(x)/log^L is not a cited routine tau4 BV black box. Route041 complement creates both a higher-Titchmarsh shifted-prime F4 term and a separate low-divisor F4 root-minus-log endpoint unless additional signed structure is used.

## 2026-08-29 Route045 — stable pure tail is -Lambda*H^3
Exact convolution identity: sum_{s>=4}(-1)^{s-1}F_s = -Lambda*H^3, H=1_{n>1}; finite partial sums satisfy Bonferroni S_K=Lambda+(-1)^{K+1}Lambda*H^K. Maynard Triple directly deletes balanced root-modulus dyadic cells where the Lambda factor M < x^{1/8}/log^C, using alpha_m=Lambda(m)/log x and three smooth H slots. Remaining stable-tail cells have Lambda-factor >=x^{1/8-o(1)}.

## 2026-08-29 Route046 — long-Lambda stable-tail survivor
Classified conservative sourced coverage for -Lambda*H^3 at balanced root moduli: Maynard Triple a<1/8; direct Lichtman MainProp with alpha=Lambda/log in 1/4<a<9/32; DoubleDivisor if a+min(b_i)<1/4; Type-I if max H exponent>1/2. Explicit relative-open survivor remains around (a,b,c,d)=(.18,.18,.32,.32). Checked Nguyen: generic tau3 L1 modulus-average exponent is only 1/2+1/34, not 2/3; the latter belongs to different variance/hyperbola contexts and cannot cover the survivor.

## 2026-08-29 Route047 — Motohashi correction + stable-tail sign
WITHDRAW Route044 theorem claim: Motohashi 1976 property (C) is root-minus-log BV, convolution-stable, and explicitly yields all tau_k. Recomputed S2 sign: for stable G=-Q, Q=Lambda*H^3>=0, S2_stable=+sum Q mu^2 C_alpha = -sum_p log p Q(N-p) - low-d; the prime-triple-divisor complement is negative, so the earlier automatic-favorable thought was a sign error. Low-d reflected mu^2 term expands into Q progressions modulo [d,b^2], Motohashi-controlled after polylog b truncation; b-tail is standard divisor-bounded square-divisor tail.

## 2026-08-29 Route048 — Motohashi main-term correction
Caught a second error in Route047: property C only controls AP discrepancy, not the low-d AP main. Sanity: for f=Lambda, low-d complement = -S(N)N+small because S1~S(N)N and S1+S2=Goldbach. Thus stable S2 = -prime-triple-divisor correlation - explicit low-d Motohashi main + small, not raw correlation + small. Correct remaining object is a centered higher-Titchmarsh discrepancy.

## 2026-08-29 parent continuation — stable-tail / Motohashi main focus

- G60/G61/G62 all completed. G61 verifies high-order HB j=1/2/3 coverage but refutes quarter-only survivor; stable low-effective-factor layer is broad pure F4. G62 finds no published black-box closure of that layer.
- G63 completed and supersedes F4-only focus structurally: exact stable pure tail is -Lambda*H^3; localization must occur after cross-s recombination. Short-Lambda bare AP cells fit Maynard Triple, but actual Route006 reflected mu(N-n) coupling blocks direct transfer; a long-Lambda open survivor remains.
- Route044 negative tau4-BV claim remains withdrawn. Route047/048 correction retained: Motohashi property (C) gives arbitrary-log low-d discrepancy, **not** small low-d total; explicit Motohashi main is main-order.
- Added Route042 localized F4 root-minus-log proof via Maynard DoubleDivisor + multiplicative LS, and Route043 gcd/nonreduced reduction. Route043 large-b tail was adversarially repaired from invalid direct Shiu on a shifted product to Cauchy + separate progression second moments.
- Next target: derive explicit Motohashi low-d main for Q=Lambda*H^3 and compare it with the reflected prime-Q correlation; alternatively build the G54 ordered residual-P1 zero into a pre-Cauchy Route006 transport identity.

## 2026-08-29 continuation — Route049/050 and strategy split

- Route049 exact: Q=Lambda*H^3=(log/3)tau3-(3log/2)tau2+3log-Lambda; the reflected prime-Q term contains -tilde r(N) up to proper prime powers. Full stable-tail compression lowers visible tau4 complexity to tau3 but is not an obviously non-circular substitute for Goldbach.
- Route050 exact K=5/t=2 endpoint: E_{2,4}=60 sum_A c_U(A) sum_R beta_4(R) log R K_{N,alpha}(N-AR), with c_U truncated mu*mu; physical kernel leaves complementary high-divisor Möbius, mean leaves fixed-reflection Möbius.
- Critical correction: G54's d=pr lives on complement N-n; G60's 1,a2 live inside HB expansion of prime-side 
. They are not the same primes. Directly importing G54 residual-P1 zero into G60 is invalid.
- Banks--Shparlinski 2026 does not fit Route050: theorem handles (n1)+g(n2)+wp(n3)=M with three separable single-variable terms, whereas Route050 has AR+kh=N; collapse gives the binary case the paper explicitly leaves Chowla-like.
- High-order K=26 correction: G60 K=5 Omega4 survivor is not the globally stable endpoint. G61 verifies the first stable low-effective-factor survivor is pure four-unweighted F4; Route050 is retained as a parity diagnostic / alternative architecture.
- G64 remains WINDOW_BOUND and unsubmitted; safe retry failed before send because project composer was absent.

## 2026-08-29T15:33:58.8479847+08:00 — Route051: F4 pair multiplicative-energy barrier

- Took over the balanced root F4 2+2 coefficient exactly: A(u)=sum_{ab=u} log(a) W1W2, B(v)=sum_{cd=v} W3W4 with P=x^(1/4), u,v~P^2.
- Proved the coarse-cell multiplicative energy order sum r_I(n)^2 ~ P^2 log P by the coprime parameterization =gr,c=gs,b=st,d=rt and dyadic counting of (r,s).
- Therefore the positive sharp/smooth model has ||A||_2^2 ~ P^2 log^3 P and ||B||_2^2 ~ P^2 log P.
- This closes one optimistic loophole: even an ideal true-family-size balanced-semiprime quadratic large sieve, followed by coarse 2+2 Cauchy, gives order x for the F4 discrepancy after restoring the distinguished log. The special tau2 pair structure does not itself give the missing logarithm.
- Numerical sanity probes: outputs/PARENT/f4_pair_energy_probe.txt and 4_short_interval_energy_probe.txt.
- New remaining loophole: polylog-short multiplicative cells have nearly diagonal pair energy near/below H~P/log P; only a square-function/almost-orthogonal recombination could turn this into a net gain. Dispatched redundant G72/G73 to audit exactly this.
- Persisted synthesis/PARENT_ROUTE_051_F4_pair_energy_barrier.md.

## 2026-08-29T15:44:25.3393128+08:00 — Route052/053 and first redundant-child returns

- G67 completed: independently verifies long-Lambda nested-HB no-go. Any fixed second HB/Vaughan decomposition has a macroscopic all-unit/log boundary whose cross-j coefficient is nonzero (standard normalization gives 1), reproducing L*H^3 on the same .18,.18,.32,.32 geometry. Recombining it with other nested sectors reconstructs Lambda, so no non-circular closure by the cited Type I/II/III theorems.
- G71 completed: no current 2024-26 black box closes the endpoint. It found a genuine missed local improvement: Milicevic-Qin-Wu 2025 Thm 2.1 improves the G59 fixed-internal-modulus relative saving from x^-1/60 to x^-1/20, but the required saving is x^-1/5, leaving exponent gap 3/20 after outer normalization. Wright 2026 is architecturally close but short-factor/residue/reflected-weight hypotheses fail.
- G70 completed and produced new exact algebra: on squarefree mutual-high m=kd, pairing the two original Route006 physical terms (k,d) and (d,k) gives -mu(d)log d-mu(k)log k. Canonical semiprime d / prime k yields log(k/d), O(loglog N) across the root band and O(1) in a self-reciprocal dyadic block; semiprime/semiprime yields -log m.
- Literal Wu Lemma 2.2 transport is invalid because it is a one-sided inequality and cannot be multiplied by the signed Route006 kernel. The reciprocal pairing is Route006-native and exact.
- Persisted Route053. The large derivative is not erased globally; for critical Omega=3 it is transferred to the remaining small-complement-modulus pieces k=1,p1,p2. These are now the sharp next analytic target.
