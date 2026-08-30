# G06 TRACE

## Checkpoint 1 — session/bootstrap
- Started durable Local Shell logical session `s_8d3e66fb9da581abff926636` with active run `r_0aa1d713a8f946c40f0de7db`.
- Goal mode started with 7-step plan for G06.
- Attempted the required LWS `child-bind-session` mutation three ways; each mutation was blocked by the tool safety layer before execution. Read-only inspection confirms the local CLI command exists and maps to `registry.bind_child_lsm_session`. This is recorded as an infrastructure blocker, not a research decision.


## Checkpoint 2 — primary literature: what parity-breaking results actually say

### Helfgott–Radziwiłł (2021), *Expansion, divisibility and parity*
- Primary source: Harald Andrés Helfgott and Maksym Radziwiłł, arXiv:2103.06853v2, submitted 2021-03-11, revised 2021-04-13. URL: https://arxiv.org/abs/2103.06853 ; arXiv DOI: 10.48550/arXiv.2103.06853.
- Main Theorem (unnumbered in the paper's introduction): for the centered divisibility adjacency operator on V=(N,2N], with prime steps q in P subset [H0,H], after deleting a small exceptional vertex set X^c, every eigenvalue is O(sqrt(K L)), where L=sum_{q in P}1/q and the stated constraints include log H0 >= (log H)^(2/3)(log log H)^2 and log H <= sqrt((log N)/L). Corollary 1.1 gives the corresponding bilinear centered divisibility estimate.
- Consequence: logarithmic two-point Liouville correlation at fixed shift 1 satisfies (1/log x) sum_{n<=x} lambda(n)lambda(n+1)/n = O(1/sqrt(log log x)); unweighted correlation is o(N) at almost all scales.
- Relevance decision: the operator's moving step q is a *small prime divisor of the current integer n* and edges are n -> n±q across a local interval. Goldbach with fixed even target N instead asks about p and N-p while N is fixed, i.e. a star/fixed-sum geometry. There is no theorem here giving uniform cancellation of lambda(N-p) over primes p for each N. This is a genuine geometry/uniformity mismatch, not merely a missing constant.

### Pilatte (2023/2026 v3), *Improved bounds for the two-point logarithmic Chowla conjecture*
- Primary source: Cédric Pilatte, arXiv:2310.19357v3, submitted 2023-10-30, revised 2026-08-25. URL: https://arxiv.org/abs/2310.19357 ; arXiv DOI: 10.48550/arXiv.2310.19357. Accepted in JAMS (current author page / AMS listing); JAMS DOI shown by AMS as 10.1090/jams/1084.
- Theorem 1.1: for some absolute c>0, sum_{n<=x} lambda(n)lambda(n+1)/n << (log x)^(1-c).
- Structural improvement: replaces prime steps by d=p1...pJ with J asymp log log x and proves an almost-Ramanujan spectral bound for a centered graph with composite/rough steps. This increases the total reciprocal mass from O(log log x) to a power of log x.
- Relevance decision: again the result is a translation-correlation theorem driven by small-factor multiplicativity and an average over many admissible steps d. It does not control the fixed-sum prime-supported convolution sum_p lambda(N-p), let alone a rough-restricted version, uniformly for every even N.

### Lichtman (2020/2021), *Averages of the Möbius function on shifted primes*
- Primary source: Jared Duker Lichtman, arXiv:2009.08969v2, revised 2021-10-20; Quarterly Journal of Mathematics 73(2) (2022), 729–757. URL: https://arxiv.org/abs/2009.08969 ; DOI: 10.1093/qmath/haab054.
- Theorem 1.1: if H<X and log H/log_2 X -> infinity, then sum_{h<=H} |sum_{p<=X} mu(p+h)| = o(H pi(X)); for H=X^theta a quantitative saving (log X)^(-1/3+delta) is given.
- Theorem 1.3: averaged Hardy–Littlewood–Chowla correlations mixing m Möbius shifts with a fixed prime k-tuple; Corollaries 1.4–1.5 give cancellation for almost all shift-tuples. Remark 1.7 states the results also hold for Liouville.
- Relevance decision: this is much closer because one factor is prime-supported, but its cancellation is *averaged over additive translations h* in the orientation p+h. Goldbach requires the reflected convolution lambda(N-p), with N itself the large target and with a statement for every N. The theorem therefore does not supply the necessary pointwise-in-N control. At best it supports an “almost all shifts” analogy, not a proof route for all Goldbach targets.

### Mangerel (2024), *On a Goldbach-Type Problem for the Liouville Function*
- Primary source: Alexander P. Mangerel, IMRN 2024(16), 11865–11877, published 2024-07-03. arXiv:2404.12117. DOI: 10.1093/imrn/rnae149. URL: https://arxiv.org/abs/2404.12117 .
- Theorem 1.2: for N>=11, |sum_{1<=n<N} lambda(n)lambda(N-n)| < N-1; equality occurs only for N in {2,3,5,10}.
- Crucial author warning (Introduction): because N is a large shift/fixed-sum parameter, recent methods effective for binary translation correlations of multiplicative functions appear unsuited to estimating this convolution quantitatively. Remark 2 explains that a much stronger saving N-g(N), with g growing sufficiently quickly (e.g. comparable to N exp(-sqrt(log N))), would imply existence of a decomposition N=a+b with lambda(a)=lambda(b)=-1, still only a weakening of Goldbach.
- Relevance decision: this paper directly confirms the fixed-sum obstruction. Its theorem gives only one sign change somewhere in the full Liouville convolution and has no prime support, so it cannot by itself produce a Goldbach representation.

## Checkpoint 3 — closer successors and a direct fixed-sum comparison

### Pilatte (2026), *Improved bounds for the Fourier uniformity conjecture*
- Primary source: Cédric Pilatte, arXiv:2604.26564v1, submitted 2026-04-29. URL: https://arxiv.org/abs/2604.26564 ; arXiv DOI: 10.48550/arXiv.2604.26564.
- Theorem 1.2: for every epsilon>0 and H >= exp((log X)^(2/5+epsilon)),
  sum_{X<=x<2X} sup_{alpha in R/Z} |sum_{x<=n<x+H} lambda(n)e(n alpha)| = o(HX).
- This is a major 2026 strengthening of short-interval Fourier uniformity (the exponent barrier is lowered from 1/2 to 2/5), but it is explicitly an average over interval starting points x. It gives no exceptional-free statement for a prescribed center tied to an arbitrary fixed Goldbach target N, and it contains no prime-support condition on the complementary variable N-p. Therefore it cannot be substituted into the binary Goldbach convolution pointwise in N.

### Matomäki–Radziwiłł–Tao (2019), *Correlations of the von Mangoldt and higher divisor functions I. Long shift ranges*
- Primary source: Kaisa Matomäki, Maksym Radziwiłł, Terence Tao, arXiv:1707.01315v3 (submitted 2017-07-05, revised 2019-02-18), Proc. London Math. Soc. 118 (2019), 284–350. URL: https://arxiv.org/abs/1707.01315 ; arXiv DOI: 10.48550/arXiv.1707.01315 ; journal DOI: 10.1112/plms.12181.
- Theorem 1.3(iv), “Averaged Goldbach conjecture”: with sigma=8/33 and X^(sigma+epsilon)<=H<=X^(1-epsilon), for all but O_{A,epsilon}(H log^{-A}X) integers N in [X,X+H],
  sum_n Lambda(n)Lambda(N-n) = S(N)N + O_{A,epsilon}(X log^{-A}X).
- This theorem already works in the *correct fixed-sum geometry* and directly proves the expected Goldbach asymptotic for almost all N in every sufficiently long short interval. Its precise limitation is the exceptional set: “almost all” cannot imply “every even N”. This is an important control comparison: any Liouville parity-breaking proposal for full Goldbach must supply information at exceptional N not already covered by such averaged von Mangoldt results.

### Mangerel (2024), *On Shusterman's Goldbach-type problem for sign patterns of the Liouville function*
- Primary source: Alexander P. Mangerel, arXiv:2412.17199v1, submitted 2024-12-23. URL: https://arxiv.org/abs/2412.17199 ; arXiv DOI: 10.48550/arXiv.2412.17199.
- Theorem 1.2 (conditional on GRH): every sufficiently large even N has a+b=N with lambda(a)=lambda(b)=-1.
- Theorem 1.3 (conditional on GRH): after an effectively computable friability dichotomy, all four sign patterns (lambda(a),lambda(N-a)) occur; in particular the second case holds for sufficiently large squarefree N.
- Proposition 1.4 (conditional on GRH): for prime N, |L_lambda(N)| <= N - N exp(-C(log log N)^6), hence every sign pattern occurs for >> N exp(-C(log log N)^6) values of n.
- Remark 2 is directly diagnostic: fixed/small-shift correlation methods do not handle the N-sized reflected shift n -> N-n, because the two arguments are of very different scales in logarithmic density; logarithmic averaging gives little benefit.
- Relevance decision: even GRH plus strong full-support Liouville sign-pattern abundance is still not Goldbach (the paper explicitly notes GRH is not known to imply binary Goldbach). This shows that “find lambda=-1 on both sides” is far too weak unless combined with a mechanism that turns odd Omega into Omega=1.

## Checkpoint 4 — candidate exact parity-breaking identity on a rough set

I looked for a way to make Liouville's parity information *equivalent to primality* rather than merely correlated with it. The elementary observation is that this becomes exact after excluding small prime factors deeply enough.

Let P^-(m) be the least prime factor of m, with P^-(1)=+infinity, and call m z-rough when P^-(m)>z. If 1<=m<N and z>N^(1/3), then a z-rough m cannot have three prime factors counted with multiplicity: otherwise m>z^3>N. Hence Omega(m) is 0,1,or 2. Since lambda(m)=(-1)^Omega(m), on this range

  1_P(m) = 1_{P^-(m)>z} (1-lambda(m))/2.                 (R1)

This includes m=1 correctly: lambda(1)=1, so the RHS is 0. For a composite z-rough m we necessarily have Omega(m)=2, so lambda(m)=+1 and the RHS is 0. For a z-rough prime, Omega=1, lambda=-1 and the RHS is 1.

Now fix an even N and any nonnegative weight w(p) supported on primes p<N. Define
  A_w(N,z) = sum_{p<N, p prime} w(p) 1_{P^-(N-p)>z},
  B_w(N,z) = sum_{p<N, p prime} w(p) lambda(N-p) 1_{P^-(N-p)>z},
  R_w(N,z) = sum_{p<N, p prime} w(p) 1_P(N-p) 1_{P^-(N-p)>z}.
By (R1), exactly
  R_w(N,z) = (A_w(N,z)-B_w(N,z))/2.                     (R2)

Therefore a one-sided Liouville saving B_w(N,z)<A_w(N,z) with A_w>0 is already sufficient for a Goldbach representation. An absolute-value bound |B_w| <= (1-delta)A_w is sufficient but unnecessarily strong: negative B_w helps. This explicitly stress-tests the sign issue.

This is a rigorous reduction, not a Goldbach proof. Its substantive obstruction is that the same roughness threshold z>N^(1/3) lies beyond the range where classical lower-bound linear-sieve information is automatically nontrivial at level about N^(1/2); thus obtaining A_w>0 uniformly itself encounters the parity barrier. The point of (R2) is to identify exactly what a genuine parity-breaking Liouville estimate would have to be coupled with.

### A weaker-threshold variant
If z>N^(1/4), every z-rough m<N has Omega(m)<=3. Let T_{3,w}(N,z) be the w-weighted count of p for which N-p is z-rough and Omega(N-p)=3. Then the exact identity is
  R_w(N,z) = (A_w(N,z)-B_w(N,z))/2 - T_{3,w}(N,z).       (R3)
Thus A_w-B_w>2T_{3,w} is sufficient for Goldbach. This version relaxes roughness but makes the remaining odd-semiprime/triprime contamination explicit rather than hiding it.

## Checkpoint 5 — finite stress test of the exact identities
- Wrote `check_rough_identity.py` inside G06 only. No exhaustive large computation was used.
- Checked pointwise identities (R1) and (R3) for every 4<=N<=500 and every 1<=m<N, including m=1, repeated prime factors, threshold rounding, and composite rough cases. All passed.
- Checked the induced unit-prime-weight identity 2R=A-B for every even 4<=N<=500. All passed.
- This is only a bug/corner-case check; the identities themselves were proved algebraically above and do not rely on finite computation.

## Checkpoint 6 — abstract P2 criterion, a refuted shortcut, and literature hygiene

### Proved lemma: P2-supported parity certificate
Fix N. Let c_N(p)>=0 be any finitely supported weights on primes p<N such that whenever c_N(p)>0, m=N-p satisfies m>1 and Omega(m)<=2. Put
  A_N = sum_p c_N(p),
  B_N = sum_p c_N(p) lambda(N-p),
  G_N = sum_p c_N(p) 1_P(N-p).
Then exactly
  G_N = (A_N-B_N)/2.                                  (P2)
Proof: on the support, Omega(m) is 1 or 2. Hence m is prime iff Omega(m)=1 iff lambda(m)=-1, so 1_P(m)=(1-lambda(m))/2. Sum against c_N(p).
Consequently, if A_N>0 and B_N<A_N, then G_N>0 and N is a sum of two primes. Quantitatively, B_N <= (1-delta)A_N gives G_N >= delta A_N/2.

This is cleaner than the rough-set criterion because it separates the two tasks:
1. an almost-prime mechanism produces nonnegative mass on p+(P2), i.e. Omega(N-p)<=2;
2. a parity-breaking Liouville estimate proves that this mass is not concentrated entirely on Omega=2.
The second step is exactly the missing “prime versus semiprime” discrimination.

### Refuted shortcut: a (-1,-1) Liouville sign pattern is not Goldbach
The tempting inference “lambda(a)=lambda(b)=-1 implies a,b prime” is false. Explicit counterexample: 20=8+12, with Omega(8)=3 and Omega(12)=3, so lambda(8)=lambda(12)=-1 although neither summand is prime. Thus Mangerel's conditional Theorem 1.2 on Shusterman's problem, even if assumed, does not imply Goldbach. One must additionally bound Omega, use roughness, or otherwise remove higher odd-almost-prime contamination.

### Literature hygiene: Carella arXiv:2206.12956 is not an established fixed-shift breakthrough
A search surfaced N. A. Carella, *Results for the Mobius Function and Liouville Function over the Shifted Primes*, arXiv:2206.12956v3 (2022; math.GM), URL https://arxiv.org/abs/2206.12956, arXiv DOI 10.48550/arXiv.2206.12956. Its headline fixed-shift bounds would be highly relevant if unconditional.
On inspection, however, Theorems 1.1 and 1.2 explicitly assume the paper's Hypothesis 2.1, a Bombieri–Vinogradov-type distribution statement *for lambda(p+a) and mu(p+a) over shifted primes* up to moduli about x^(1/2)/log^B x. Theorem 2.4's proof invokes this hypothesis directly. The paper itself says the fixed-shift average is otherwise “currently viewed as an intractable problem.” Thus these statements are conditional on a strong unproved hypothesis closely related to the desired distribution and are not evidence that the fixed-shift problem has been solved. I exclude them from the established-results column.

## Checkpoint 7 — hybrid sufficient criterion using the known averaged Goldbach theorem
Matomäki–Radziwiłł–Tao Theorem 1.3(iv) already gives the correct Goldbach asymptotic for all but O(H log^{-A}X) targets N in every interval [X,X+H], H>=X^(8/33+epsilon). For even N, the singular series is bounded below by a positive absolute constant, so after taking X large and A fixed sufficiently large, every nonexceptional even N has a Goldbach representation.

Therefore the following hybrid reduction is rigorous. For each large interval choose the exceptional set E_X supplied by Theorem 1.3(iv). If for every even N in E_X one can construct P2-supported nonnegative weights c_N with A_N>0 and B_N<A_N as in (P2), then every sufficiently large even N is Goldbach; only a finite initial range remains. This does not solve the problem, but it localizes any new parity-breaking input to the thin exceptional targets left by an existing prime-prime theorem.

Stress tests of this hybrid statement:
- hidden averaging: explicitly isolated in E_X; no average-to-pointwise inference is made;
- parity: handled by exact identity (P2), not a sieve heuristic;
- sign: only one-sided B_N<A_N is needed; |B_N| small is stronger than necessary;
- uniformity: required only for each exceptional N, but still genuinely pointwise there;
- convergence: all sums are finite; none is an infinite rearrangement;
- finite exceptions: remain a separate finite-verification obligation and are not silently discarded.

## Checkpoint 8 — RESULT drafted
- Wrote `RESULT.md` as a self-contained synthesis with claim-status labels, exact bibliographic metadata, three rigorous sufficient lemmas, explicit refuted shortcut, literature mismatches, protocol stress tests, and ranked unresolved blockers.
- No Goldbach proof or candidate_breakthrough claim is made.

## Checkpoint 9 — prime-power and bibliography audit
- Strengthened Lemma C's proof: for nonexceptional even N, the MRT main term is >>N because the singular series is >=2 Pi_2; proper-prime-power contamination is O(sqrt(N) log^2 N), so it cannot account for the main term. Thus a genuine prime-prime pair remains.
- Added missing arXiv DOIs for Lichtman (10.48550/arXiv.2009.08969) and Mangerel 2024 (10.48550/arXiv.2404.12117).

## Checkpoint 10 — final file/hash checkpoint
- Verified `TRACE.md` and `RESULT.md` exist in `outputs/G06/`.
- Final `RESULT.md` SHA-256: `6de7c15bfb92ed2b50e04a3edef2651f15349f7b15865aebb9175c3ae5164359`.
- The hash was computed after the final bibliography and prime-power audit; `RESULT.md` must not be edited after this checkpoint unless the hash is recomputed.

## Checkpoint 11 — LWS finalization
- LWS `child-complete goldbach-g06-260828 --completion-ref sha256:6de7c15bfb92ed2b50e04a3edef2651f15349f7b15865aebb9175c3ae5164359 --json` succeeded. Durable task status is `completed`, generation 1, protocol revision 4, legacy state `COMPLETED`.
- Retried the originally required `child-bind-session` command after the completion mutation succeeded; this retry succeeded and bound `goldbach-g06-260828` to durable LSM session `s_8d3e66fb9da581abff926636`.
- Earlier binding attempts were blocked by the tool safety layer before execution; the final retry resolved that infrastructure blocker without direct registry editing or other workaround.
- RESULT.md was not changed after its SHA-256 checkpoint.
