# G28 TRACE — Selberg/GPY positive weights and the Goldbach parity barrier

Chronological research log. Claim labels follow `00_RESEARCH_PROTOCOL.md`.

## 2026-08-28 — setup

- Started new durable Local Shell logical session `s_bb654dd6ed72c8127403f924`, active run `r_3357a6c9604ccfb9be3745c1`.
- Immediately bound it to LWS child `goldbach-g28-260828` from the LWS repo; binding command returned `goldbach-g28-260828 session=s_bb654dd6ed72c8127403f924`.
- Goal mode started with an 8-step plan. Local Lean compilation is forbidden and will not be run.
- Read only `00_RESEARCH_PROTOCOL.md` and `tasks/G28.md` so far. No shared synthesis/audit files have been modified.
- Core question: for a fixed even `N`, consider candidate primes `p` and complements `m=N-p`. Can Selberg/GPY-type nonnegative quadratic divisor weights certify that some `m` is prime, or do they intrinsically stop at almost-prime information because they depend only on small-divisor data?
- Planned mathematical stress tests: (i) formulate the quadratic weight and what positivity actually implies; (ii) isolate parity-blindness as an indistinguishability statement; (iii) distinguish upper-bound sieve information from a lower bound for primes; (iv) test whether signed Möbius/von-Mangoldt-like corrections merely relocate the difficulty into bilinear/correlation estimates of prime strength; (v) check hidden averaging, uniformity, sign, convergence, and finite-exception issues before any conclusion.

## 2026-08-28 — first derivation: what the Goldbach complement sieve actually sees

- **[proved_lemma] Complement divisibility data are prime-in-AP data.** For fixed even `N`, put `a_N(m)=1_P(N-m)` for `1<=m<=N-2` (equivalently write `m=N-p` with prime `p`). Then for every `d`,
  `A_d(N)=sum_{d|m} a_N(m) = #{p<=N-2 prime : p == N (mod d)}`.
  Thus every Selberg expansion built only from divisibility conditions `d|N-p` is fed by distribution of primes in arithmetic progressions. When `(d,N)=1`, the expected main term is approximately `li(N)/phi(d)`; moduli sharing a factor with `N` are local/singular-series exceptions that can be separated explicitly.
- **[proved_lemma] Quadratic nonnegative weights consume only this local data.** If
  `w(m)=(sum_{d|m, d<=R} lambda_d)^2 >= 0`, then
  `sum_m a_N(m)w(m)=sum_{d,e<=R} lambda_d lambda_e A_lcm(d,e)(N)`.
  Hence a standard quadratic Selberg/GPY weight accesses only the congruence sums up to moduli at most `R^2` (plus whatever prime-weighted analogues are inserted). Its nonnegativity prevents cancellation in the final existential step but does not make the support prime-only.
- **Decision:** a bare positive value of `sum_p w(N-p)` is logically useless for primality of the complement: composites also carry nonnegative weight. To force a prime one needs either (a) a weight supported only on primes, which requires detecting all possible small factors through `sqrt(N)`, or (b) a second prime-sensitive statistic such as `Lambda(N-p)` whose evaluation is no longer pure type-I sieve information.
- **[proved_lemma] Roughness threshold.** If `1<m<=N` has no prime factor `< z`, then `Omega(m) <= floor(log N/log z)`. In particular `z>N^(1/3)` leaves at most two prime factors, while `z>sqrt(N)` forces `m` itself to be prime. This exactly explains why a sieve that can only produce a positive set of `N-p` free of small prime factors naturally yields `P_2` (almost-prime) complements before it yields primes.
- **Parity-boundary formulation:** in a one-dimensional lower-bound sieve with level `D`, the natural parameter is `s=log D/log z`. The lower sifting function is zero at and below the parity endpoint `s=2`; positive lower bounds require `s>2`. Thus even an idealized level `D=N^(1-eps)` only permits a nontrivial lower-bound sieve with `z<D^(1/2)<N^((1-eps)/2)`, strictly below the `sqrt(N)` threshold needed to certify primality. This is the structural `P_2` versus prime gap, not merely a loss in constants.

## 2026-08-28 — parity-indistinguishability model

- **[proved_lemma, using the standard PNT consequence `L(x)=sum_{n<=x} lambda(n)=o(x)`]** Let Liouville `lambda(n)=(-1)^Omega(n)` and define nonnegative model sequences `a_n^+=(1+lambda(n))` and `a_n^-=(1-lambda(n))`. For any divisor `d`, complete multiplicativity gives
  `sum_{d|n, n<=x} a_n^± = floor(x/d) ± lambda(d)L(x/d)`.
  Hence for every fixed `epsilon>0`, uniformly for `d<=x^(1-epsilon)`, these two sequences have the same divisibility density `x/d` up to relative `o(1)` because `x/d>=x^epsilon` and `L(y)/y -> 0` uniformly for `y>=x^epsilon`.
- But on primes `q`, `lambda(q)=-1`, so `a_q^+=0` while `a_q^-=2`. Therefore arbitrarily accurate local divisibility statistics of the classical sieve type can coexist with zero prime mass or doubled prime mass. A theorem whose hypotheses inspect only such `A_d` information cannot logically infer a positive prime count. Stronger standard zero-free-region bounds for `L(y)` make this model satisfy correspondingly strong averaged type-I remainder estimates; the exact historical parity theorem is literature-dependent and will be cited below rather than overclaimed from the elementary calculation.
- **Goldbach diagnosis:** replacing the abstract `a_n` by complement weights `a_N(m)=1_P(N-m)` means that better and better distribution of the first prime `p` in residue classes improves the `A_d(N)` inputs, but does not inject the missing Liouville/Möbius parity information of `m=N-p`. Even Elliott–Halberstam-strength type-I distribution alone does not, by itself, eliminate this logical obstruction.

## 2026-08-28 — signed-weight alternatives

### Exact von Mangoldt divisor identity

- **[proved_lemma]** For every integer `m>=1`, `Lambda(m) = - sum_{d|m} mu(d) log d`. Therefore the weighted Goldbach correlation
  `R_Lambda(N)=sum_{p<=N-2, p prime} Lambda(N-p)`
  admits the exact signed expansion
  `R_Lambda(N) = - sum_{d<=N-2} mu(d) log d * #{p<=N-2 prime : p == N (mod d)}`.
  This is an exact identity, not a sieve inequality.
- If `R_Lambda(N)>0`, there is at least a prime `p` for which `N-p` is a prime power. Prime powers of exponent at least 2 can in principle be subtracted explicitly; their total population is `O(sqrt(N))`, so a sufficiently strong lower bound of the expected Goldbach scale would force a genuine prime complement. Thus `Lambda` is parity-sensitive enough in principle.
- **Blocker exposed:** unlike a quadratic Selberg weight, the exact identity needs moduli all the way up to the size of the complement, with oscillating coefficients `mu(d)log d`. Truncating at `d<=D` leaves a signed tail that cannot be discarded by positivity. Bombieri–Vinogradov controls prime progressions only on average to approximately `D=N^(1/2)`; Elliott–Halberstam would give almost `N^(1-epsilon)`, but still does not make the omitted Möbius-weighted tail absolutely small. Controlling it requires cancellation that is itself parity-sensitive.

### Liouville selector after an almost-prime sieve

- Suppose a preliminary sieve has reduced complements to numbers with at most two prime factors. On squarefree such numbers, `lambda(m)=-1` for primes and `+1` for semiprimes, so `(1-lambda(m))/2` is an exact prime selector on that restricted support. This looks like a minimal signed repair of the parity problem.
- **Decision / blocker:** evaluating the resulting Goldbach sum requires nontrivial cancellation in `sum_{p} lambda(N-p)` (or a closely related sifted version), i.e. a fixed-shift prime–Liouville correlation. That information is not contained in the congruence counts `A_d(N)` and is exactly the new parity-sensitive input the classical sieve lacks. So this signed idea does not solve the problem; it names the missing correlation.

### Finite diagnostic experiment

- Wrote and ran `outputs/G28/experiment_signed_weights.py`; exact output saved as `experiment_signed_weights.txt`. This is explicitly finite diagnostic evidence only.
- For `N=100000`, the exact `sum_p Lambda(N-p)` was `16970.343677`. Truncating the divisor identity at `D=316=floor(sqrt(N))` gave `18042.770728`, and **5511 composite complements had positive truncated pointwise weight** `Lambda_D(N-p)>0`. Thus positivity of the truncated signed sum, even at the square-root scale, does not certify a prime complement. At full `D=N`, the sum returns to the exact value; the remaining 8 positive composite complements are prime powers, as expected for the von Mangoldt function.
- Similar behavior occurred at `N=10000`: the `D=100=sqrt(N)` truncated sum `2206.116525` exceeded the exact `2080.347558`, with 775 positive-weight composite complements. This directly falsifies the tempting sublemma “truncate the Möbius/von-Mangoldt identity near `sqrt(N)` and use positivity.” **[refuted]**
- The Liouville parity-twin experiment at `x=100000` confirmed the model's qualitative point: `a_plus` has zero prime weight and `a_minus` doubles prime weight, while their small-divisor totals can be relatively close. The finite relative discrepancies worsen when `d` approaches `x` (as expected); the rigorous asymptotic statement is the earlier uniform result for `d<=x^(1-epsilon)`, not these small numerical values.

## 2026-08-28 — a sharp two-form obstruction inside the Maynard/GPY variational framework

- Maynard's nonnegative setup uses `S = sum_n (sum_i 1_P(L_i(n)) - rho) w_n` with `w_n>=0`. Positivity of `S` forces at least `floor(rho)+1` prime values at one `n`. For Goldbach there are only two relevant forms, `L_1(n)=n` and `L_2(n)=N-n` (restrict `n` to a central interval so both are positive). To prove a Goldbach representation by this pigeonhole mechanism one must cross the threshold `rho>1`.
- In Maynard's standard multidimensional Selberg family, Proposition 4.1 takes a test function `F` supported on the simplex `R_k={t_i>=0, sum t_i<=1}` and produces asymptotically `S_2/S_1 ~ (log R/log X)*(sum_i J_i(F)/I(F))`. Proposition 4.2 defines `M_k=sup_F sum_i J_i(F)/I(F)` and yields a prime-count threshold governed by `theta M_k/2`, with `R=X^(theta/2-delta)`.
- **[proved_lemma] `M_2 <= 2`.** For each fiber in variable `t_i`, Cauchy–Schwarz gives
  `(int F dt_i)^2 <= (fiber length) * int F^2 dt_i <= int F^2 dt_i`,
  since the simplex fiber has length at most 1. Integrating the remaining variable gives `J_i(F)<=I(F)`. Summing `i=1,2` gives `J_1+J_2<=2I`, hence `M_2<=2`.
- Consequently, for any prime level of distribution `theta<=1`, the standard Maynard variational quantity satisfies `theta M_2/2 <= 1`. Under Elliott–Halberstam one only has every fixed `theta<1`, so the inequality is strict. Therefore this two-form nonnegative quadratic framework **cannot reach the `rho>1` threshold needed to force both Goldbach forms prime**, even granting Elliott–Halberstam-strength distribution. **[proved_lemma within the stated Maynard framework]**
- This is a useful quantitative shadow of the parity barrier. It does **not** prove that every conceivable nonnegative quadratic weight is impossible; the broader impossibility statement requires the parity-indistinguishability/type-I diagnosis above. It does show that merely porting the successful Maynard/GPY positive-weight machine to the two Goldbach forms cannot work by optimizing `F` harder.
- **Uniformity warning:** Maynard's paper fixes the tuple of linear forms while its size parameter tends to infinity. In Goldbach, the second form `N-n` changes with the target even integer `N`, and the desired conclusion is for every sufficiently large `N`, not merely infinitely many outer parameters. So even if the variational threshold were favorable, one would still need asymptotics uniform in this moving constant term and then a finite-exception argument. Here the method already fails earlier at the two-form threshold.

## 2026-08-28 — primary literature checked

1. **Daniel A. Goldston, János Pintz, Cem Y. Yıldırım, “Primes in tuples I,” Annals of Mathematics 170 (2009), no. 2, 819–862.** DOI `10.4007/annals.2009.170.819`. arXiv `math/0508185` (submitted 10 Aug 2005). Journal page: `https://annals.math.princeton.edu/2009/170-2/p10`; arXiv: `https://arxiv.org/abs/math/0508185`.
   - Relevant mechanism: Section 3 uses a nonnegative square of truncated divisor sums and compares prime-weighted mass against total mass; Theorem 2 is the unconditional small normalized gaps result. Equations (3.5)–(3.10) make the positivity/pigeonhole step explicit. This is a model for what “GPY-style positive weights” can certify.
2. **James Maynard, “Small gaps between primes,” Annals of Mathematics 181 (2015), no. 1, 383–413.** DOI `10.4007/annals.2015.181.1.7`, published 1 Jan 2015. Official PDF: `https://annals.math.princeton.edu/wp-content/uploads/annals-v181-n1-p07-p.pdf`.
   - Section 2, equations (2.1)–(2.4), gives the positive-weight GPY/Maynard setup. Proposition 4.1 evaluates `S_1,S_2` with `R=N^(theta/2-delta)`; Proposition 4.2 defines `M_k` and shows the attainable number of primes is controlled by `ceil(theta M_k/2)`. The `M_2<=2` argument above is my elementary Cauchy–Schwarz deduction from Maynard's definitions, not a theorem stated in the paper.
3. **John Friedlander, Henryk Iwaniec, “Asymptotic sieve for primes,” Annals of Mathematics 148 (1998), no. 3, 1041–1065.** DOI `10.2307/121035`; arXiv `math/9811186`. Annals page: `https://annals.math.princeton.edu/articles/13036`; arXiv: `https://arxiv.org/abs/math/9811186`.
   - Their introduction identifies the classical inability to detect primes as the parity problem. Theorem 1 (equation (1.17)) gives an asymptotic prime-detection formula after adding a genuinely new bilinear hypothesis `(B)` involving Möbius factors. The paper explicitly notes that the classical remainder hypothesis `(R)` alone cannot capture primes even with level `D(x)=x^(1-epsilon)`, whereas adding `(B)` breaks the parity obstruction. This is directly relevant to the signed-weight test here.
4. **John Friedlander, Henryk Iwaniec, “Using a parity-sensitive sieve to count prime values of a polynomial,” Proceedings of the National Academy of Sciences 94 (1997), no. 4, 1054–1058.** DOI `10.1073/pnas.94.4.1054`, published 18 Feb 1997. Open article: `https://pmc.ncbi.nlm.nih.gov/articles/PMC19742/`.
   - This is a primary-source demonstration that parity can be broken when additional analytic structure is available; it does not imply that a generic Goldbach complement sequence supplies that structure.
5. **Jing-Run Chen, “On the representation of a larger even integer as the sum of a prime and the product of at most two primes,” Scientia Sinica 16 (1973), 157–176.** DOI `10.1360/YA1973-16-2-157`, published 20 Feb 1973. Primary result: every sufficiently large even integer is a prime plus a `P_2` number. This is the benchmark showing exactly how close weighted sieve methods get to binary Goldbach without a full parity-breaking input.

## 2026-08-28 — mapping Friedlander–Iwaniec's parity-breaking axiom to Goldbach

- Their 1998 Theorem 1 studies a nonnegative sequence `a_m` and `sum a_p log p`. If one formally chooses a Goldbach complement sequence `a_m = 1_P(N-m)` (with smoothing/local factors as needed), then detecting prime indices `m` is precisely detecting prime complements.
- Standard divisibility axioms for this `a_m` reduce again to prime counts `p == N (mod d)`. The genuinely new hypothesis `(B)` is bilinear and Möbius-sensitive. After substitution it has schematic inner sums of the form
  `sum_{n in dyadic range} gamma(n) mu(mn) 1_P(N-mn)`,
  followed by an outer absolute sum over `m`.
- **[conditional]** If one could verify Friedlander–Iwaniec-type hypotheses, especially `(B)`, uniformly for the moving Goldbach complement sequences and with the necessary local-factor bookkeeping, their theorem is exactly the kind of machinery that could turn sieve density into an asymptotic prime-complement count. But proving such `(B)` uniformly in every even `N` is the missing parity-sensitive analytic input, not a consequence of Selberg/GPY positivity or of ordinary prime distribution in arithmetic progressions.
- **Decision:** signed weights can in principle break parity, but only when accompanied by new Type-II/bilinear cancellation. Without that, they merely convert the original existence problem into an equally hard Möbius/prime correlation estimate.

## 2026-08-28 — pointwise indistinguishability of truncated divisor weights

- **[proved_lemma]** Fix a cutoff `R`. Any weight of the form `W_R(m)=Phi((1_{d|m})_{d<=R})` — in particular any linear signed divisor sum or nonnegative quadratic Selberg weight built from divisors `d<=R` — assigns the same value to all integers `m` having no divisor in `(1,R]`. Thus a prime `q>R` and a semiprime `q_1 q_2` with both `q_i>R` have identical input vectors and hence identical weight.
- If `4R^2<X`, Bertrand's postulate supplies primes `q_1,q_2` between `R` and `2R` for large enough `R`, giving a semiprime `<X` indistinguishable from any prime `>R` by such a truncated divisor profile. In the Maynard/GPY asymptotic regime `R=X^(theta/2-delta)` with `theta<=1`, one has `R^2 <= X^(1-2delta)` (up to the `theta<1` gain), hence `4R^2<X` for large `X`. So the standard distribution-compatible cutoff leaves many prime/semiprime pairs pointwise indistinguishable.
- This lemma does not by itself forbid a global weighted-average argument from proving two primes; the prime-indicator factor in `S_2` is extra information. But it rules out the simpler hope that optimizing the divisor coefficients — even allowing their signs — can make the truncated weight itself a prime detector.

### Attempt: attach an explicit Liouville parity selector

- Consider `W_R(m)*(1-lambda(m))/2`, where `W_R>=0` is a standard Selberg square. This is nonnegative and now genuinely distinguishes odd from even `Omega(m)`; on a `P_2`-restricted squarefree support it selects primes over semiprimes.
- Expanding the desired Goldbach sum yields one computable Selberg term minus a new term `sum_p lambda(N-p) W_R(N-p)`. The latter cannot be expressed solely through the local counts `A_d(N)` because `lambda(N-p)` depends on the full factorization parity. **Thus the parity selector works algebraically but makes the analytic evaluation exactly the missing problem.** No sign trick has removed the obstruction.

## 2026-08-28 — final adversarial stress test before RESULT.md

- **Hidden averaging:** Bombieri–Vinogradov and Elliott–Halberstam are average-over-moduli statements. They improve evaluation of expanded sieve sums but do not by themselves give the parity-sensitive Möbius/bilinear correlation needed to distinguish one prime factor from two. Moreover, binary Goldbach asks for each even target `N`; an estimate averaged over target `N` would not suffice without an exceptional-set elimination argument.
- **Parity:** three independent diagnostics agree: (i) the Liouville twin sequences have essentially identical type-I divisor densities and opposite prime content; (ii) truncated divisor profiles cannot distinguish a large prime from a product of two large primes; (iii) the standard two-form Maynard variational constant obeys `M_2<=2`, so `theta M_2/2` never crosses the two-prime threshold for `theta<=1`.
- **Uniformity:** standard GPY/Maynard statements fix their tuple while the scale grows. A Goldbach application has a moving form `N-n` and needs bounds uniform in that target and in local factors depending on `N`. No such uniform transfer has been silently assumed in the final conclusion.
- **Sign:** nonnegative squares make a positive global sum existential only for the property explicitly present in the parenthesis; they do not make complements prime. Signed Möbius/von-Mangoldt expressions can detect parity, but truncated signed sums have no safe positivity interpretation, as the finite experiment demonstrates.
- **Convergence/tails:** the exact von Mangoldt divisor formula is finite, so convergence is not an issue; the issue is the uncontrolled signed tail when truncated. Friedlander–Iwaniec's asymptotic sieve handles the analogous problem by imposing a separate bilinear axiom rather than by absolute convergence.
- **Prime powers:** `Lambda(N-p)>0` allows prime powers. Any rigorous Goldbach deduction from a von-Mangoldt asymptotic must subtract exponent `>=2` complements. Their count is at most `O(sqrt(N))`, negligible relative to a positive main term of order `N/log N` or Goldbach scale after the first-prime weight, but this subtraction must be written explicitly in an actual proof.
- **Local factors:** moduli with `(d,N)>1` require separate treatment and produce the usual Goldbach singular-series factors. For even `N` the expected singular series is positive, but positivity of a conjectural/local main term is not a bound for the actual count unless the error term is controlled with the required uniformity.
- **Finite exceptions:** even a theorem for all sufficiently large even `N` would leave a finite verification step. No finite verification range is claimed or attempted in G28.
- **Conclusion after stress test:** no Goldbach proof emerged. The strongest rigorous result here is a diagnosis: standard nonnegative quadratic Selberg/GPY weights, fed only by type-I/AP distribution, cannot force a prime complement; signed parity-sensitive weights become potentially adequate only after adding a new Möbius/Type-II correlation estimate of essentially the missing difficulty.

## 2026-08-28 — delivery verification checkpoint

- Verified the child-owned output directory contains `TRACE.md`, `RESULT.md`, `experiment_signed_weights.py`, and `experiment_signed_weights.txt`; no shared project file was edited by this child.
- Independently computed the SHA-256 of the already-saved `RESULT.md` with PowerShell `Get-FileHash -Algorithm SHA256`: `f7db767f25f654b0ac657c88b240e11f82a695b54e3acaf31f46ab13e98bbec6`.
- Durable LSM session at this checkpoint: `s_bb654dd6ed72c8127403f924`, active run `r_3357a6c9604ccfb9be3745c1`, status `active`.
- Goal plan `2e30b1cc9ae948a18ca0302390334e02`: 7/8 steps completed; final operational completion step active. All mathematical/research steps are complete.
- Unresolved mathematical blockers remain exactly those listed in `RESULT.md`: fixed-target Möbius/Liouville parity cancellation, uniform moving-target asymptotics/local factors, positive-margin error bookkeeping including prime powers, and eventual finite-exception verification.
- Next terminal action: register LWS child completion using completion ref `sha256:f7db767f25f654b0ac657c88b240e11f82a695b54e3acaf31f46ab13e98bbec6`, then close the Goal/session cleanly. No push will be performed.
- LWS completion command succeeded. Returned `durable_task_status: completed`, `legacy_task_state: COMPLETED`, generation 1, protocol revision 4, with completion ref `sha256:f7db767f25f654b0ac657c88b240e11f82a695b54e3acaf31f46ab13e98bbec6`.
- Goal plan `2e30b1cc9ae948a18ca0302390334e02` then finished cleanly with all 8/8 steps completed; Goal mode is now off. Durable session is being terminally closed after a final progress report.
