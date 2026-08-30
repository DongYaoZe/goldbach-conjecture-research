# G04 TRACE — linear/beta sieve route for A_N={N-p}

## 2026-08-28 initial checkpoint

- Durable LSM session: `s_1b0c799e79f1ccff2ddab8f8`; active run: `r_29031215bf5739eb6fae99a0`; Goal mode started and bound to LWS child `goldbach-g04-260828`.
- Read `00_RESEARCH_PROTOCOL.md` and `tasks/G04.md`. Per the child-specific instruction, all writes are confined to `outputs/G04`; the shared `audit/ACTIVITY.jsonl` is intentionally not edited.
- Read only lines 50–225 of the immutable shared note `session001-chat01-Goldbach conjecture.md`, because G04 explicitly asks to verify its linear-sieve `s` discussion.
- Session001 defines `A_N={N-p: p <= N-sqrt(N), p prime}`, target sifting limit `z=sqrt(N)`, Bombieri–Vinogradov-style level `D=N^{1/2-o(1)}`, and `s=log D/log z`, hence `s≈1`. It states the dimension-1 linear-sieve lower function vanishes for `s<=2`, and that choosing `z=N^{1/4-epsilon}` makes `s>2`.
- First-principles check: for squarefree `d` with `(d,N)=1`, `A_d=#{p<=N-sqrt(N): p≡N (mod d)}` has main density `g(d)=1/phi(d)`; at primes `q∤N`, `g(q)=1/(q-1)`, while primes `q|N` are exceptional/local-good factors and should be removed from the sifting set (apart from the single possible term `p=q`). This is a one-dimensional sieve because `sum_{q<=y,q∤N} log(q)/(q-1)=log y+O(1)`.
- **Candidate correction to session001:** the inference “sift only to `N^{1/4-epsilon}` -> survivor is `P_2`” is false if based on roughness alone. If `a<N` has no prime factor `<z`, then `Omega(a) < log N/log z`; for `z=N^{1/4-epsilon}` this bound is just above 4, so roughness alone permits products of 4 primes (and depending on boundary conventions, the clean guaranteed statement is `Omega(a)<=4` for fixed small epsilon and sufficiently large N only when `4(1/4-epsilon)<1` does not exclude 4 factors). To force `P_2` from roughness alone one needs `z>N^{1/3}`. Therefore Chen's `P_2` conclusion cannot follow from the plain lower linear sieve at the `s>2` threshold; it uses extra weighted/switching information.
- No claim of Goldbach proof. Main unresolved items: derive the exact normalized lower function and strict positivity range; account quantitatively for the `D` allowed by Bombieri–Vinogradov; determine how weighted/Richert/Chen-style sieve changes the almost-prime output while leaving the prime parity obstruction; verify theorem statements against primary sources.

## 2026-08-28 quantitative derivation and literature checkpoint

### 1. Clean formulation of the sifted sequence

To avoid a hidden local-factor loophole, use
`A={N-p: p prime, 3<=p<=N-3}` and sifting primes `P={q prime: q∤N}` (equivalently, remove the finitely many terms with p|N from the session001 truncation and use the same P). If a composite `a=N-p<N` has a prime divisor `q<sqrt(N)` with `q|N`, then `q|p`, forcing `p=q`; excluding those exceptional p removes this possibility. Thus survival against every `q∤N` below `sqrt(N)` detects a prime (up to the harmless strict `<z` boundary, handled by taking `z>sqrt(N)` infinitesimally or checking equality separately).

For squarefree `d` with `(d,N)=1`,
`#A_d = pi(N-3; d,N) + O(1) = Li(N)/phi(d) + R_d`.
Writing standard sieve form `#A_d = X omega(d)/d + R_d` with `X=Li(N)` gives `omega(d)/d=1/phi(d)` and, at primes `q∤N`, `omega(q)=q/(q-1)`; hence the local removal density is `omega(q)/q=1/(q-1)`. For `q|N`, set `omega(q)=0` / omit q from P.

This is dimension 1 because
`sum_{q<=y,q∤N} omega(q) log q/q = sum log q/(q-1) = log y+O(log log N)` uniformly in the local factors, and for a fixed N the usual dimension-one estimate holds with the omitted divisors represented by the singular factor. The Euler product is
`V_N(z)=prod_{q<z,q∤N}(1-1/(q-1))`.
For odd q,
`1-1/(q-1)=(1-1/q)(1-1/(q-1)^2)`, so Mertens plus the absolutely convergent product `prod_{q>2}(1-1/(q-1)^2)` yields `V_N(z) asymp_N 1/log z`; the N-dependence is exactly the familiar positive local factor `prod_{q|N,q>2}(q-1)/(q-2)`. No sign or convergence obstruction occurs in the local singular factor.

### 2. Exact lower-linear-sieve threshold

Primary/expository source checked: D. R. Heath-Brown, **“Lectures on sieves”**, arXiv:math/0209360v1, submitted 25 Sep 2002, DOI `10.48550/arXiv.math/0209360`, URL `https://arxiv.org/html/math/0209360v1`. Section 4 defines the dimension-one sieve functions by `f(s)=0` for `0<s<=2`, and for `2<=s<=4`, `f(s)=2 e^gamma log(s-1)/s`; §5, Theorem 5.1 (Iwaniec) and Corollary 5.1 give the Rosser-Iwaniec lower estimate. In Example 3 after Corollary 5.1, the shifted-prime/twin-prime sequence with Bombieri-Vinogradov level `y=x^(1/2)(log x)^(-c)` yields a positive lower bound iff a fixed `s>2`, hence allows `z=x^theta` for every fixed `theta<1/4` and produces `P_4`, not `P_2`.

Current source cross-check: Kaisa Matomäki and Sebastian Zuniga-Alterman, **“Weighted sieves with switching”**, arXiv:2405.19063 (submitted 29 May 2024), Math. Proc. Camb. Phil. Soc. 179 (2025), 351–372, first published online 28 May 2025, DOI `10.1017/S0305004125000258`, URLs `https://arxiv.org/abs/2405.19063` and Cambridge article. Lemma 2.5 states the linear sieve with `s=log(x^theta)/log z`, lower main factor `f(s)+O((log x)^(-1/6))`; equations (2.4)-(2.5) give `f(s)=0` through 2 and `f(s)=2e^gamma log(s-1)/s` on [2,4].

Therefore the *limiting sieve-function* lower threshold is exactly and strictly
`f(s)>0 <=> s>2`, i.e. `D>z^2` in exponent language. At `s=2` the lower main term is exactly zero. If `D=N^(theta-o(1))` and `z=N^alpha`, then `s=theta/alpha+o(1)`, so fixed-margin positivity requires `alpha<theta/2`.

Bombieri-Vinogradov gives `D=N^(1/2)/(log N)^B`, hence every fixed exponent `theta<1/2`. Thus the plain lower linear sieve is positive for every fixed `alpha<1/4`, and is not positive at `alpha=1/4` with the logarithmic loss. At the Goldbach prime-detection target `alpha=1/2`, one has `s=1-o(1)`, far inside the zero region.

**Endpoint stress test:** even a hypothetical full distribution level `D=N^(1-o(1))` gives only `s=2-o(1)` at `z=sqrt(N)`. Even an idealized exact level exponent theta=1 lands at `s=2`, where `f(2)=0`. Thus merely improving Bombieri-Vinogradov all the way to Elliott-Halberstam/full exponent 1 does not make the ordinary lower linear sieve prove Goldbach; the optimal dimension-one lower sieve would need formally `D>z^2≈N`, beyond the natural sequence length. This isolates the parity endpoint independently of the current 1/2 distribution barrier.

**Near-threshold nuance:** `s>2` is the limiting sieve-function condition. A quoted finite-x theorem has an error term (Heath-Brown Cor. 5.1: `O((log y)^(-1/3))`; Matomäki–Zuniga-Alterman Lemma 2.5: `O((log x)^(-1/6))`). Since `f(2+eta)~e^gamma eta`, if `eta=eta(N)->0`, positivity additionally requires it to dominate the theorem's error. All fixed-epsilon exponent choices used here have a fixed margin and are safe for sufficiently large N.

### 3. Verification and correction of session001

Session001's arithmetic `s≈1` at `z=N^(1/2)` is correct. Its statement that the lower linear-sieve function vanishes for `s<=2` is correct. Its fixed-epsilon claim `z=N^(1/4-epsilon) => s>2` is also correct: with BV exponent 1/2,
`s≈(1/2)/(1/4-epsilon)=2/(1-4epsilon)>2`.

**Refuted sublemma:** session001 then says a survivor at this cutoff may be `q1 q2` and concludes the plain sieve reaches `N=p+P_2`. Roughness alone does not imply this. If all prime factors of `a<N` exceed `N^alpha`, then `Omega(a)<1/alpha`; for `alpha=1/4-epsilon` this still permits four prime factors for small fixed epsilon. To force `P_2` from roughness alone one would require `alpha>1/3`, incompatible with the `alpha<1/4` lower-sieve range supplied by BV.

Exact reproducible finite counterexample generated with Python 3.11.15 in `outputs/G04/check_thresholds.py` and `thresholds.txt`: take `N=10^12`, `epsilon=0.01`, so `z=N^0.24=758.5775750291835`; primes 761, 769, 773, 787 are all >z and their product is `356012480359<N`, with `Omega=4`. Therefore `N^(1/4-epsilon)`-rough does not even imply `P_3`, let alone `P_2`.

This correction exactly agrees with Heath-Brown §5 Example 3: ordinary Rosser-Iwaniec + BV gives `P_4` for shifted primes. So the correct structural ladder is not “plain sieve naturally stops at P2”; it is “plain lower sieve + BV reaches P4; standard logarithmic weights can reach P3; Chen's extra structural switching reaches P2; P1 remains blocked by parity.”

### 4. Standard weighted sieve: quantitative threshold

Heath-Brown §6, Theorem 6.2 gives a Richert-type logarithmic weighted sieve. If the admissible level is `gamma` and
`Lambda_r = r+1 - log(4/(1+3^(-r)))/log 3`, then the theorem yields `P_r` provided `gamma>1/Lambda_r` (under its stated dimension-one and square-factor/remainder assumptions). Example 2 applies this **exactly** to the Goldbach sequence `A={N-p}`, takes `P={q:q∤N}`, `omega(q)=q/(q-1)`, `X=Li(N)`, and notes BV allows every `gamma<1/2`.

Local calculation saved in `thresholds.txt`:
- `Lambda_2 = 1.834043767146`, so `1/Lambda_2 = 0.545243258592`.
- `Lambda_3 = 2.771243749161`, so `1/Lambda_3 = 0.360848806715`.
- `Lambda_4 = 3.749309212448`, so `1/Lambda_4 = 0.266715798388`.
Thus BV (`gamma<0.5`) comfortably passes the P3 threshold but fails the P2 threshold of this standard weighted theorem. Heath-Brown Example 2 explicitly records exactly this conclusion: sufficiently large even N is prime + P3 by the weighted sieve; `Lambda_2` is just below 2, so P2 requires a new idea.

Conclusion for this variant: **weights genuinely change the almost-prime obstruction (P4 -> P3) but do not remove the parity obstruction or reach P1; this standard Richert optimization does not even reach P2 at BV level.**

### 5. Chen switching versus mere reweighting

Heath-Brown §6, Chen theorem/sketch: Chen uses weighted lower/upper sieve terms but then treats the remaining three-prime contribution using the *precise structure* of A, rewrites it as a different switched sequence `B={N-p1 p2 p3}`, and obtains a suitable BV-type remainder theorem for B. The text explicitly says that prior steps used only `#A_d=X omega(d)/d+R_d`, whereas the reversal-of-roles / “Chen's twist” imports additional information; its remark says parity limits methods based purely on that local relation but additional information can circumvent it. This yields prime + P2, not prime + prime.

Matomäki–Zuniga-Alterman (2025), introduction, independently cross-checks the mechanism: Chen first obtains a P3 lower bound and removes three-prime products by an upper-bound sieve after switching roles; it also notes Fouvry–Grupp obtained P2 without switching only by using a *better level of distribution from deep Kloosterman-sum estimates*. Their paper studies how improved weights within a switching framework improve P3 detection thresholds (abstract: original and switched levels at least 0.267 suffice in their general P3 setup). Therefore “weighted sieve” must not be conflated with “same local data but clever coefficients”: P2 successes import extra arithmetic distribution/structure.

### 6. Optimality/parity literature checkpoint

Henryk Iwaniec, **“Rosser's sieve”**, Acta Arithmetica 36 (1980), 171–202, DOI `10.4064/aa-36-2-171-202`, publisher URL `https://www.impan.pl/en/publishing-house/journals-and-series/acta-arithmetica/all/en/publishing-house/journals-and-series/acta-arithmetica/all/36/2/102606/rosser-s-sieve`. Heath-Brown cites this as the source of Theorem 5.1 for the Rosser-Iwaniec one-dimensional linear sieve. The `f(s)=0` endpoint is therefore not a poor ad-hoc inclusion-exclusion choice but the standard optimized dimension-one lower-sieve behavior.

D. H. J. Polymath, **“Variants of the Selberg sieve, and bounded intervals containing many primes”**, arXiv:1407.4897, submitted 18 Jul 2014, URL `https://arxiv.org/abs/1407.4897`. Its abstract and §8 discuss/modify Selberg's parity argument and state limits of purely sieve-theoretic information even under strong distribution hypotheses. This is conceptual corroboration rather than a Goldbach-specific theorem; do not import its bounded-gap conclusions verbatim into Goldbach.

J.-R. Chen, **“On the representation of a larger even integer as the sum of a prime and the product of at most two primes”**, Scientia Sinica 16 (1973), 157–176 (Heath-Brown reference [3]); English-edition DOI metadata encountered in search: `10.1360/YA1973-16-2-157`. Heath-Brown states Chen's theorem as: every sufficiently large even N is a sum of a prime and a P2 almost-prime. This is literature-dependent, not reproved here.

### 7. Adversarial checks at this checkpoint

- **Hidden averaging:** BV supplies a sum/max error over moduli, exactly the type needed for the sieve remainder sum; no inference from average distribution to pointwise-in-d distribution is being made. The chosen residue class is `N mod d`, and for `(N,d)=1` the max-over-reduced-residue form is uniform enough for fixed even N.
- **Local factors:** primes dividing N are omitted/set density zero; the possible `p=q|N` terms are explicitly exceptional and negligible, rather than silently applying `1/(q-1)` where the residue is zero.
- **Sign:** the lower main term is used only when `f(s)>0` with a margin dominating errors. At `s<=2` no positive lower claim is made.
- **Parity:** P2/P3 almost-prime conclusions are not promoted to primality. Chen switching is recorded as additional information and still stops at P2.
- **Convergence:** the correction Euler product converges absolutely because the factor differs from 1 by O(1/q^2); all local factors for admissible even N are positive.
- **Uniformity:** statements are “for sufficiently large N”; no fixed-N Goldbach conclusion is inferred from asymptotics. BV's logarithmic level loss is kept when discussing the exact `alpha=1/4` endpoint.
- **Finite exceptions/boundaries:** session001's truncated `p<=N-sqrt(N)` ensures `N-p>1`; replacing by the standard `3<=p<=N-3` changes only the convenient prime-detection cutoff argument, not the level calculation. The `<z` versus `<=sqrt N` equality is handled explicitly, not ignored.

No candidate Goldbach proof has emerged. The obstruction is sharper than session001 stated: at the prime-detection cutoff, the ordinary lower sieve is at `s≈1` under BV and still exactly at the zero endpoint `s=2` under hypothetical full level 1; standard Richert weighting improves the almost-prime count to P3 but does not supply parity-sensitive information.

## 2026-08-28 weighted-variant scope correction

I checked whether the Richert numerical failure at `r=2` could legitimately be upgraded to a theorem that **every** standard weighted sieve using only BV fails to reach `P_2`. It cannot be stated that strongly from the sources checked.

Heath-Brown §6 explicitly says the optimal choice of the almost-prime weights `w_p` is not known before presenting the Richert choice. G. Greaves developed stronger weighted linear sieves; metadata checked for G. Greaves, **“The weighted linear sieve and Selberg's lambda^2-method”**, Acta Arithmetica 47 (1986), 71–96, DOI `10.4064/aa-47-1-71-96`, and **“A comparison of some weighted sieves”**, Banach Center Publications 17 (1985), 143–153. Later literature describes Greaves weights as generally stronger than Richert weights in some almost-prime applications, often especially when bilinear remainder information permits a larger effective distribution level.

Therefore the precise status is:

1. **proved/literature-specific:** ordinary dimension-one Rosser-Iwaniec/beta lower sieve has exact lower threshold `s>2`; under BV on `A={N-p}`, a fixed roughness cutoff gives P4.
2. **proved/literature-specific:** Heath-Brown Theorem 6.2's Richert logarithmic weighted sieve has P3 threshold below 1/2 but P2 threshold `0.545243...>1/2`; hence this standard variant reaches P3, not P2, from BV alone.
3. **literature:** Chen reaches P2 only after adding extra switched-sequence structure/distribution in the classic argument; later alternatives reaching P2 without switching use deeper distribution/Kloosterman-sum information. This demonstrates that weights plus extra arithmetic input can change the P2 obstruction.
4. **open/avoid overclaim:** I did not locate a theorem saying every conceivable choice of weighted almost-prime coefficients based on the same BV Type-I/local data must fail specifically at P2. Since optimal weighted coefficients are not known, the Richert number alone is not such a no-go theorem.
5. **parity no-go for P1:** this is stronger. Heath-Brown §4 constructs Selberg's Liouville-parity extremal sequences `A^+` and `A^-` with the same sieve input (`X`, `omega(d)`, remainder order) but opposite parity support; `A^-` has essentially no sifted primes once `z>sqrt(x)`. Lines corresponding to the lower-bound linear program show the zero lower bound is essentially optimal; Theorem 4.1 reproduces the exact `f(s)=0` region. Thus any method whose information is only the local divisor counts/remainder bounds cannot distinguish the parity needed for primality. Changing ordinary sieve coefficients/weights without importing new parity-sensitive information cannot by itself yield Goldbach's P1 conclusion.

This distinction will be explicit in RESULT.md: **P4->P3 is a genuine gain from standard weighting; P3->P2 can be achieved with weight+switch/deeper arithmetic; P2->P1 remains the parity obstruction.** The only categorical no-go claimed is for the pure local-data sieve framework, not for all conceivable analytic number theory methods and not for all imaginable P2-oriented weights.

## 2026-08-28 exact plain-sieve almost-prime threshold

A useful from-first-principles synthesis sharpens “P4” into an exact feasibility inequality. Let the available distribution level be `D=N^(theta-o(1))` and sieve to `z=N^alpha`.

- Linear lower-bound positivity with a fixed margin requires `alpha<theta/2` (`s=theta/alpha>2`).
- If `a<N` is `N^alpha`-rough and `Omega(a)>=r+1`, then `a>=N^{alpha(r+1)}`. Thus roughness alone guarantees `P_r` once `alpha>=1/(r+1)` (strict/boundary conventions are harmless because `a<N`).
- Hence the plain lower-sieve + roughness method can force `P_r` exactly when there exists an alpha with
  `1/(r+1) <= alpha < theta/2`,
  equivalently `r+1>2/theta`.

For Bombieri-Vinogradov `theta=1/2`, this condition is `r+1>4`, so the first possible integer is `r=4`. Indeed choose any `alpha` with `1/5<=alpha<1/4`. For `P_3`, roughness requires `alpha>=1/4`, while positivity requires `alpha<1/4`: the two thresholds meet at the forbidden endpoint `s=2`. This is the exact reason the unweighted route stops at P4. P2 would require `alpha>=1/3`; P1/primality requires `alpha>=1/2`.

Under a hypothetical full natural level `theta=1`, the same plain argument would have nonempty range `1/3<=alpha<1/2` and could force P2, but P1 still requires `alpha>=1/2`, exactly where the lower sieve has `s<=2`. Thus the P1 parity endpoint persists even at full level.

For the Goldbach local factor define unambiguously
`C2* := prod_{q>2}(1-1/(q-1)^2)`
and
`L(N):=prod_{q|N,q>2}(q-1)/(q-2)`.
Then for z tending to infinity,
`V_N(z) ~ (2 e^{-gamma} C2* / log z) L(N)`
(up to factors from divisors of N exceeding z, which disappear once z exceeds them; for asymptotic N-varying statements use the standard singular-factor bookkeeping as in Heath-Brown's Goldbach example).
For `2<s<4` and `z=N^alpha`, multiplying `X~N/log N`, this V-factor, and `f(s)=2e^gamma log(s-1)/s` gives the explicit limiting lower main term
`S(A,z) >= [ (4 C2*/theta) L(N) log(theta/alpha-1) + o(1) ] N/(log N)^2`
provided the remainder hypothesis is strong enough and alpha,theta are fixed with `2<theta/alpha<4`. Under BV one may take theta arbitrarily close to 1/2; formally at theta=1/2 this constant becomes
`8 C2* L(N) log(1/(2alpha)-1)`
for fixed `1/8<alpha<1/4`, with the practical theorem using a slightly smaller theta to absorb logarithmic losses. The constant tends to 0 as alpha approaches 1/4 from below, quantitatively matching the endpoint obstruction.

This is a quantitative lower bound of the expected `N/(log N)^2` order for rough shifted-prime survivors, not a Goldbach lower bound because those survivors may have several prime factors.

## 2026-08-28 finalization checkpoint before LWS completion

- `RESULT.md` is finalized with only protocol claim-status vocabulary. Final SHA-256 computed from the saved file: `122ECC00CBFDFF4673F9FDA2468F7D0E958269EA35F635F45E98ACE61EB8520E`.
- Durable LSM session `s_1b0c799e79f1ccff2ddab8f8` is active on run `r_29031215bf5739eb6fae99a0`; Goal plan `0e0af8798faa41c083c88133dd773ff1` is active with five research steps complete and only finalization active.
- Final unresolved blockers: (1) parity-sensitive/primality information uniform in each even N is absent from the ordinary local sieve data; even natural full level exponent 1 lands at f(2)=0 for prime detection; (2) Richert weights reach P3 but not P2 at BV level, while no universal P2 no-go for every possible weighted scheme is claimed; (3) Chen-style extra structure reaches P2 but no parity-breaking P1 step was found.
- Final checks: no local Lean compilation was run; no shared workspace files were edited; no Git push was performed. All created/modified research artifacts are under `outputs/G04`.
- Next irreversible bookkeeping action: mark LWS child `goldbach-g04-260828` complete using completion ref `sha256:122ECC00CBFDFF4673F9FDA2468F7D0E958269EA35F635F45E98ACE61EB8520E`. This is now authorized because the referenced RESULT.md is already saved.

## 2026-08-28 LWS completion bookkeeping

- Executed LWS `child-complete` only after RESULT.md was saved and re-hashed.
- LWS response: child `goldbach-g04-260828`; durable task status `completed`; generation 1; protocol revision 4; legacy task state `COMPLETED`.
- Completion reference: `sha256:122ECC00CBFDFF4673F9FDA2468F7D0E958269EA35F635F45E98ACE61EB8520E`.
- RESULT.md was not modified after hashing/completion registration.

## 2026-08-28 Goal closure checkpoint

- Goal plan `0e0af8798faa41c083c88133dd773ff1` finished successfully with all six steps completed; Goal mode is now false and plan status is `completed`.
- Durable session `s_1b0c799e79f1ccff2ddab8f8` remains active only long enough to record/close this final run; it will be finished next with no further mathematical edits.
- RESULT.md remains unchanged at SHA-256 `122ECC00CBFDFF4673F9FDA2468F7D0E958269EA35F635F45E98ACE61EB8520E`.
