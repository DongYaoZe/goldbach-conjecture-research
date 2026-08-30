# G13 TRACE — Conditional routes to binary Goldbach

## 2026-08-28 19:19 +08:00 — initialization
- Started new durable Local Shell session `s_4656f432aa085d60e6196498`, active run `r_cc5317f7be56d5d769b9cb94`.
- Started Goal-mode plan for conditional-route analysis.
- Bound LWS child `goldbach-g13-260828` to the durable session successfully.
- Scope reminder: write only under `outputs/G13`; no local Lean compilation; no claim of Goldbach unless all infinite steps are rigorous and stress-tested.
- Initial research question: for GRH, EH, GEH, Montgomery-type pair correlation, and prime-pair hypotheses, determine actual implication status for binary Goldbach and isolate exact missing uniformity/parity/sign/finite-exception issues.

## 2026-08-28 19:21 +08:00 — protocol/task read
- Read `00_RESEARCH_PROTOCOL.md` and `tasks/G13.md` exactly. The protocol confirms target is strong/binary Goldbach and requires provenance, adversarial checking, and claim-status labels. The task packet confirms the scope is conditional sufficiency of GRH/EH/GEH/pair-correlation/prime-pair hypotheses.
- Conflict resolution: the shared protocol mentions writing `audit/ACTIVITY.jsonl`, but the explicit child instruction says this child must not edit the shared audit log and has exclusive write scope only under `outputs/G13`; therefore this child records all activity in `outputs/G13/TRACE.md` only.
- Next: inspect only shared notes containing these conditional-keyword terms, to avoid unnecessary reads and duplicated literature work.

## 2026-08-28 — shared-note triage
- Read only relevant excerpts from `outputs/G10/TRACE.md`, `outputs/G11/TRACE.md`, and `outputs/PARENT/TRACE.md` after keyword triage.
- Imported boundary from G10/G11: the hard pointwise object is a fixed-target Type-II/shifted-prime correlation such as `sum_m a_m sum_l Lambda(l)Lambda(N-ml)`. Generic Cauchy/large-sieve operations turn it into two-linear-form prime correlations or average over target coefficients; they do not give the sign-sensitive cancellation for every fixed even `N`.
- Imported boundary from parent: current literature uses GRH to improve Goldbach exceptional-set bounds, not to eliminate all exceptions; also even ideal ordinary sieve distribution level one remains at the linear-sieve parity endpoint for detecting a prime complement. These imports will be independently checked against primary sources where they drive G13 conclusions.

## 2026-08-28 — Huang–Li: an explicit sufficient parity-twisted EH route
Claim statuses: literature (the theorem); proved_lemma (interpretation of its missing uniformity).

Primary source checked: Jing-Jing Huang and Huixi Li, “On the connection between the Goldbach conjecture and the Elliott-Halberstam conjecture”, arXiv:2005.03811v2, submitted 8 May 2020, v2 28 Aug 2022; published in *Combinatorial and Additive Number Theory IV* (2021), pp. 323–346, DOI 10.1007/978-3-030-67996-5_17, arXiv DOI 10.48550/arXiv.2005.03811, URL https://arxiv.org/abs/2005.03811 .

- Their ordinary `EH(N^theta)` is an average over moduli of the maximal prime-progressions error up to level `N^theta`.
- Crucially they introduce a *target-dependent Möbius-twisted* hypothesis `EH_mu(N^theta')` controlling, uniformly over moduli/residues and initial endpoints, the AP discrepancy of the additive shifted sequence `Lambda(n) mu(N-n)`.
- Theorem 1.1: if ordinary EH holds at level `theta` (with the stated logarithmic margin) and twisted `EH_mu` holds at complementary level `1-theta`, they obtain a positive lower-bound asymptotic for the weighted Goldbach count; they also characterize the full Hardy–Littlewood asymptotic through the global correlation `sum_{n<N} Lambda(n)mu(N-n)=o(N)` under these distribution hypotheses.
- Corollary 1: `EH(N^theta log^{12+eps}N)` plus `EH_mu(N^{1-theta})` implies the Goldbach conjecture for all sufficiently large even integers. In particular, unconditional Bombieri–Vinogradov for the ordinary prime sequence plus `EH_mu` at any fixed level `theta'>1/2` suffices.
- Important exact-uniformity point: Huang–Li remark that for their Goldbach application one can weaken the twisted max over residues to the single residue `a=N (mod q)`; what remains essential is uniformity over the internally generated moduli and over every target even `N` under consideration.

Decision: this is the cleanest verified conditional route in G13. It also demonstrates why saying “EH alone proves Goldbach” is unjustified: the published theorem has a second, parity-sensitive shifted-Möbius distribution hypothesis that standard EH does not contain.

Derived strengthening of the inventory: if full ordinary EH is available to every exponent `<1`, then *any fixed positive twisted level* `EH_mu(N^eta)` would combine with ordinary EH at some `theta>1-eta` and meet Huang–Li’s complementary-level condition. Conversely BV plus a twisted level exactly `1/2` sits on the endpoint and is not covered by the stated `theta'>1/2` corollary.

## 2026-08-28 — standard GEH is not Huang–Li’s additive twist
Claim statuses: literature (definition/consequences); refuted (shortcut “GEH automatically supplies EH_mu”); open (whether standard GEH has some different route to binary Goldbach).

Primary source checked: D. H. J. Polymath, “Variants of the Selberg sieve, and bounded intervals containing many primes”, arXiv:1407.4897v4 (22 Dec 2014), *Research in the Mathematical Sciences* 1:12 (2014), URL https://arxiv.org/abs/1407.4897 .

- Claim 2.6 defines `GEH[theta]` as distribution in arithmetic progressions, averaged over moduli, for *Dirichlet convolutions* `alpha*beta` with prescribed support, divisor bounds, and Siegel–Walfisz hypotheses. Proposition 2.7 says GEH implies ordinary EH.
- This is structurally different from Huang–Li’s sequence `Lambda(n)mu(N-n)`: the latter is an additive reflection/shift depending on the Goldbach target `N`, not a Dirichlet convolution in `n`. Therefore the standard GEH definition cannot simply be substituted for `EH_mu`; no such implication appears in the cited paper. The shortcut “GEH => Huang–Li twisted EH by definition” is refuted.
- The paper’s parity discussion is itself cautionary: under full GEH the sieve consequence reaches `H_1<=6`, and Theorem 1.5 gives a disjunction between twin primes and a near-Goldbach alternative (for large multiples of 6, one of neighboring values has a two-prime representation). It does not state binary Goldbach for every even integer.

Logical caution: this does *not* prove that GEH is logically compatible with failure of Goldbach. The correct status is only that standard GEH has no verified implication to binary Goldbach located here, and its standard formulation lacks the target-dependent signed correlation used by Huang–Li.

## 2026-08-28 — GRH route checked against exceptional-set literature
Claim statuses: literature; refuted (shortcut “GRH alone proves binary Goldbach”).

- Current primary survey/preprint: Gautami Bhowmik and Lasse Grimmelt, “The exceptional set of the Goldbach problem”, arXiv:2607.27282, submitted 29 Jul 2026, URL https://arxiv.org/abs/2607.27282 . It treats binary Goldbach as unresolved and reviews the exceptional-set method rather than a GRH proof of every case.
- Historical primary result as reported in the Goldbach exceptional-set literature: under GRH for the relevant Dirichlet `L`-functions, Hardy–Littlewood’s method gives an exceptional set of size at most `X^{1/2+epsilon}` (for fixed epsilon), not zero. Montgomery–Vaughan’s 1975 paper explicitly recalls this boundary.
- Related primary paper: R. Balasubramanian and C. J. Mozzochi, “Siegel zeros and the Goldbach problem”, *Journal of Number Theory* 16 (1983), 311–332, DOI 10.1016/0022-314X(83)90060-4. Its formulation makes clear that controlling zeros/major arcs still leaves an additional minor-arc integral estimate in a route to Goldbach.

Decision: GRH controls prime distributions/major-arc zero terms very strongly but does not supply the fixed-Fourier-coefficient/minor-arc cancellation needed to force positivity for every individual `N`. Any G13 route using GRH must state an extra pointwise or sufficiently uniform minor-arc/correlation hypothesis.

## 2026-08-28 — Montgomery-type pair correlation route
Claim statuses: literature; proved_lemma (why the exceptional-set exponent does not collapse to zero).

Primary source checked: A. Languasco and A. Perelli, “A pair correlation hypothesis and the exceptional set in Goldbach’s problem”, *Mathematika* 43 (1996), 349–361, DOI 10.1112/S0025579300011827 (received 17 Oct 1995; first published 1 Dec 1996).

- They formulate a generalized Montgomery condition `GMC(theta)` for pair correlations of zeros of Dirichlet `L`-functions, with strong cancellation averaged over residue classes/moduli, in the range `q<=X^theta` and `X^(1-theta)/q <= T <= X`.
- Their Theorems 2–3 / Corollary 1 convert this into Goldbach exceptional-set bounds. In particular `GMC(theta)` gives `E(X)<<_epsilon X^(1-2theta+epsilon)` (and a short-interval exceptional estimate); at the maximal stated `theta=1/2`, this becomes only `E(X)<<_epsilon X^epsilon`.
- Hence even this strong Montgomery-type pair-correlation hypothesis does not, as stated, imply that every sufficiently large even integer is Goldbach.

Proved lemma / hidden-uniformity stress test: a bound `E(X)<<_epsilon X^epsilon` for every *fixed* epsilon>0 does not imply `E(X)=O(1)`, much less `E(X)=0`. For example `exp(sqrt(log X))=O_epsilon(X^epsilon)` for every fixed epsilon but tends to infinity. One cannot choose epsilon=1/log X inside a theorem whose implied constant depends arbitrarily on epsilon. To eliminate all exceptions one needs a genuinely pointwise estimate, an `o(1)` integer-valued exceptional count, or quantitative uniform control of the epsilon-dependent constants strong enough to force the bound below 1.

Adjacent source: A. Languasco, “A conditional result on Goldbach numbers in short intervals”, *Acta Arithmetica* 83 (1998), uses RH plus Montgomery-type pair-correlation input to guarantee Goldbach numbers in short intervals/density statements, again not a representation for each prescribed even target.

## 2026-08-28 — prime-pair / Hardy–Littlewood hypotheses: distinguish three meanings
Claim statuses: proved_lemma (logical reductions); literature (Hardy–Littlewood Goldbach asymptotic as standard conjectural formula).

1. A *direct Goldbach Hardy–Littlewood asymptotic*, uniformly as even `N→∞`,
   `sum_{n<N} Lambda(n)Lambda(N-n) = S(N)N + o(N)`, with the usual positive singular series, does imply representations for all sufficiently large even `N` after removing the `o(N)` contribution of higher prime powers. This is essentially the binary Goldbach asymptotic itself, not an independent easier prime-pair conjecture.
2. The ordinary twin-prime or fixed-difference prime-pair conjecture concerns `Lambda(n)Lambda(n+h)` for a fixed translation `h`. Goldbach uses the reflected, target-dependent pair `Lambda(n)Lambda(N-n)`. A theorem for each fixed `h` supplies no uniform control for this changing family and therefore has no verified implication to every Goldbach target.
3. A sufficiently uniform two-linear-form Hardy–Littlewood conjecture that explicitly covers the parameter-dependent finite interval family `L_1(t)=t`, `L_2(t)=N-t` with error `o(N)` uniformly in even `N` *would* imply eventual Goldbach; but this hypothesis is essentially a uniform restatement of the desired two-prime correlation. Ordinary fixed-form Dickson/prime-tuples formulations do not automatically apply because the coefficients/constants and relevant interval depend on `N` (and `N-t` becomes negative if one naively lets the single variable tend to infinity with `N` frozen).

Finite-exception caution for every “eventual” route: a theorem valid only for `N>=N_0` yields the full Goldbach conjecture only after the finite range below `N_0` is independently verified (and, for an effective certification, `N_0` must be controlled sufficiently to match a rigorous finite computation). No asymptotic conditional route should silently erase this finite step.

## 2026-08-28 — source verification and current-2026 boundary
- Verified Huang–Li against the current arXiv HTML for v2. Exact displayed items are Theorem 1.1 and Corollary 1. The definition is
  `sum_{q<=N^theta} max_{y<N} max_{(a,q)=1} | sum_{n<=y,n=a(q)} Lambda(n)mu(N-n) - phi(q)^(-1) sum_{n<=y} Lambda(n)mu(N-n) | <<_A N/log^A N`.
  Corollary 1 states exactly that ordinary EH at level `theta` (with log margin) plus this twisted hypothesis at `1-theta` gives Goldbach for all sufficiently large even integers; BV plus any twisted level `theta'>1/2` is explicitly singled out.
- Checked the proof of Corollary 1: the positive main term can shrink with `N`, but the authors prove `1-A(N) >> 1/(log N)^2` using the least prime not dividing `N` being at most `2 log N`, while `S(N)>>1`; choosing the EH error exponent above 2 then forces positivity. Thus there is no hidden sign failure in the stated conditional theorem.
- Verified Polymath8b from the 80-page published PDF, including visual checks of p.3 (Theorem 1.5), p.6 (Claim 2.6), and p.71 (Proposition 9.1). Publication metadata: D. H. J. Polymath, *Research in the Mathematical Sciences* 1, article 12 (2014), published 17 Oct 2014, DOI 10.1186/s40687-014-0012-7, arXiv:1407.4897v4 (22 Dec 2014).
- Verified Languasco–Perelli Corollary 1 from the publisher/repository text: under their GRH-based `GMC(theta)`, `E(X,X^(2theta)) <<_eps X^eps` and `E(X)<<_eps X^(1-2theta+eps)`, with `0<theta<=1/2`; the paper itself notes GRH alone gives `E(X)<<X^(1/2+eps)`. DOI 10.1112/S0025579300011827.
- Bibliographic correction/addition for the ordinary Montgomery short-interval route: A. Languasco, “A conditional result on Goldbach numbers in short intervals”, *Acta Arithmetica* 83(2) (1998), 93–103, DOI 10.4064/aa-83-2-93-103. Under RH plus a pair-correlation bound it guarantees at least one Goldbach number in `[X,X+H]` for `H` polylogarithmic; this is existence near a target scale, not representation of each prescribed even integer.
- Historical Hardy–Littlewood source metadata verified: G. H. Hardy and J. E. Littlewood, “Some problems of ‘Partitio numerorum’; III: On the expression of a number as a sum of primes”, *Acta Mathematica* 44(1) (1923), 1–70, DOI 10.1007/BF02403921.

Current primary-literature check: Jiamin Li and Jianya Liu, “Theorem (1+1.9) on the Goldbach Conjecture”, arXiv:2606.05224, current manuscript dated 12 Aug 2026. Their Theorem 1.1 proves an unconditional `(1+1.9)` almost-prime refinement; Theorem 1.3 assumes a near-level-one *weighted* Elliott–Halberstam hypothesis `WEH(0.999)` and obtains only Proposition `(1+1.4)`, not `(1+1)`. This is not a theorem that EH/WEH cannot imply Goldbach by some other argument, but it is current evidence that even very deep distribution input inside modern weighted-sieve technology still leaves a parity gap.

Related parity-breaking analogue checked: M. Ram Murty and Akshaa Vatwani, “Twin primes and the parity problem”, *Journal of Number Theory* 180 (2017), 643–659, DOI 10.1016/j.jnt.2017.05.011. Their main result uses EH together with Möbius equidistribution over shifted primes in AP for a fixed even shift `h` to cross the twin-prime parity barrier. Huang–Li is the Goldbach/reflected analogue, but crucially its shift depends on the target `N`, which is why uniformity in `N` must not be silently replaced by a fixed-h statement.

## 2026-08-28 — adversarial stress tests of conditional routes

### ST1. Weighted positivity really gives a prime+prime representation
Claim status: `proved_lemma`.
Let `R_Lambda(N)=sum_{n<N} Lambda(n)Lambda(N-n)`. Terms for which at least one summand is a proper prime power `p^k`, `k>=2`, are negligible compared with any lower bound `N/(log N)^B` for fixed `B`: there are `O(sqrt(N))` proper prime powers up to `N` (the `k=2` contribution dominates; higher exponents sum to `O(N^(1/3) log N)`), and every Lambda-product is at most `(log N)^2`. Thus their total contribution is `O(sqrt(N)(log N)^2)=o(N/(log N)^B)`. Therefore a lower bound `R_Lambda(N) >> N/(log N)^B` forces at least one genuine prime-prime pair for all sufficiently large `N`.
This closes a possible hidden issue in both the direct Hardy–Littlewood route and Huang–Li’s positive lower bound.

### ST2. Singular-series sign and Euler-product convergence
Claim status: `proved_lemma`.
For even `N`,
`S(N)=2 prod_{p>2}(1-1/(p-1)^2) prod_{p|N,p>2}(1+1/(p-2))`.
The base product converges to a strictly positive constant because `sum_p 1/(p-1)^2<infinity`, and every `N`-dependent factor is `>=1`. Hence `S(N)>=c0>0` uniformly over even `N`. No hidden sign or convergence issue occurs in the Hardy–Littlewood main term.
Likewise Huang–Li’s `A(N)=prod_{p not| N,p>2}(1-1/(p(p-1)))` converges absolutely since `sum_p 1/(p(p-1))<infinity`; its factors lie in `(0,1)`. Their proof supplies the quantitative non-cancellation `1-A(N)>>1/(log N)^2` needed to beat the theorem’s error.

### ST3. Ordinary EH does not close the naive reflected lower sieve
Claim status: `proved_lemma` for this route only; `open` for the logical implication EH => Goldbach by arbitrary methods.
Fix even `N` and sieve the complements `N-p` with `p` prime. To certify that a surviving complement `<N` is prime by roughness alone, one must sieve all prime factors up to `z>=sqrt(N)`. If prime-progressions are controlled only to level `D=N^theta`, the one-dimensional linear-sieve parameter is `s=log D/log z <= 2theta`. Standard EH gives every fixed `theta<1`, hence `s<2`; even a hypothetical endpoint `D=N` gives `s=2`. The lower linear-sieve function is zero for `s<=2`. So “EH reaches level one, therefore the lower sieve detects a prime complement” is a failed argument. This is the parity endpoint, not a shortage of logarithmic savings.
GEH can feed richer sieve weights, but Polymath8b’s explicit parity discussion and its `H_1<=6`/Theorem 1.5 near-miss show that simply upgrading ordinary AP distribution to the standard GEH axioms still does not furnish the missing signed/reflected correlation.

### ST4. Attempt to encode Huang–Li’s twist inside standard GEH
Claim status: `refuted` as a definitional shortcut.
The target-dependent sequence is `f_N(n)=Lambda(n)mu(N-n)`. Polymath8b Claim 2.6 controls AP discrepancies of Dirichlet convolutions `alpha*beta` where both support scales are power-sized away from 1 and both satisfy divisor-type bounds, with a Siegel–Walfisz condition on one factor. The trivial formal encoding `f_N=delta_1*f_N` violates the required support-scale condition (`delta_1` lives at scale 1), and taking `beta=f_N` would simply assume a strong distribution property of the very target-dependent sequence at issue. No standard-GEH-by-definition implication to `EH_mu` exists. A nontrivial decomposition meeting Claim 2.6 and recovering the required fixed-`N` shifted product is not known.

### ST5. Hidden target averaging: EH versus pair correlation
Claim status: `proved_lemma`/interpretive.
For the Huang–Li route, the average is over internally generated moduli `q`; the Goldbach target `N` remains fixed throughout. Their remark even reduces the residue requirement to `n=N (mod q)`, so there is no hidden averaging over Goldbach targets.
By contrast, the Languasco–Perelli pair-correlation machinery culminates in a bound for the *number* of exceptional targets. At `theta=1/2`, `E(X)<<_eps X^eps` is subpolynomial but can still tend to infinity. The tempting substitution `eps=1/log X` is invalid because the implied constant depends on fixed `eps`. Thus the pair-correlation theorem cannot be upgraded to pointwise Goldbach by an epsilon trick.

### ST6. Fixed-difference prime-pair conjectures do not localize a fixed sum
Claim status: `proved_lemma` as a mismatch of the stated information; no logical independence claim.
A fixed-shift conjecture estimates sums like `sum_{n<=x} Lambda(n)Lambda(n+h)` for a prescribed translation `h`. A Goldbach coefficient is `sum_{n<N} Lambda(n)Lambda(N-n)`. In a representation `N=p+q`, the corresponding difference `h=q-p=N-2p` changes with the summation variable. Even a family of good *counts* for many fixed differences does not select the single point `p=(N-h)/2` needed to force a given sum `N`. The missing information is localization on the reflected diagonal `n+m=N`, uniformly as that diagonal moves with `N`.
Ordinary Dickson/Schinzel fixed-form formulations have a related issue: with `N` frozen, the pair of one-variable forms `t` and `N-t` does not stay positive as `t->infinity`; a parameter-uniform finite-box Hardy–Littlewood statement is needed instead.

### ST7. What a stronger pair-correlation conclusion would have to achieve
Claim status: `proved_lemma`.
Because `E(X)` is a nonnegative integer, any theorem yielding `E(X)=o(1)` (or simply `E(X)<1`) for all sufficiently large dyadic scales would eliminate all sufficiently large exceptions. Standard `GMC(1/2)` yields only `X^eps`. Hence the precise quantitative gap at the output level is enormous despite the exponent being “arbitrarily small”: one needs a bound tending below 1, or a pointwise minor-arc estimate for each Fourier coefficient. Extending the formal exponent `1-2theta` past zero is not licensed by Languasco–Perelli, whose hypothesis/theorems explicitly restrict `theta<=1/2`.

### ST8. GRH’s role is not the missing minor-arc sign
Claim status: `literature` plus derived interpretation.
Balasubramanian–Mozzochi (JNT 16 (1983), 311–332, DOI 10.1016/0022-314X(83)90060-4) state that a circle-method proof under GRH would still require a certain minor-arc integral estimate, and they show the GRH part of that setup can be weakened to nonexistence of Siegel zeros. This supports the diagnosis that the decisive unresolved input is a minor-arc/fixed-correlation estimate rather than merely better zero locations.

### ST9. Finite exceptions cannot be silently discarded
Claim status: `literature` + `proved_lemma`.
Oliveira e Silva, Herzog, and Pardi, “Empirical verification of the even Goldbach conjecture and computation of prime gaps up to 4·10^18”, *Math. Comp.* 83 (2014), 2033–2060, DOI 10.1090/S0025-5718-2013-02787-1, rigorously report verification through `4*10^18`. This closes a conditional eventual theorem only if its effective threshold is at most that bound (or if the remaining finite range is separately certified). Huang–Li’s asymptotic corollary has implicit hypothesis-dependent constants, so G13 does not claim that the existing `4*10^18` computation automatically upgrades their “sufficiently large” conditional result to every even integer.

## 2026-08-28 — synthesis decision
- No named *standard* hypothesis among GRH, ordinary EH, Polymath-style GEH, ordinary Montgomery pair correlation, Languasco–Perelli `GMC(1/2)`, or fixed-difference prime-pair/twin-prime conjectures has a verified theorem implication to binary Goldbach for every sufficiently large target located in this audit.
- The strongest clean positive route located is the **additional Möbius-twisted EH** of Huang–Li together with ordinary EH, levels summing to more than 1 (or BV + twisted level `>1/2`). It is explicitly parity-sensitive and fixed-target.
- A direct target-uniform Hardy–Littlewood Goldbach asymptotic also suffices, but is essentially the sought two-prime correlation itself.
- Therefore the honest map must distinguish “published sufficient hypothesis” from “standard hypothesis whose known consequences are merely near-misses/exceptional-set bounds”; failure of current methods is not a model-theoretic proof that EH/GEH/GRH cannot imply Goldbach.

## 2026-08-28 — final verification checkpoint
- Final RESULT.md is saved and self-contained. Required route classifications, claim-status labels, exact literature metadata/theorem references, unresolved blockers, and finite-exception cautions are present.
- UTF-8 validation: RESULT.md and TRACE.md both decode cleanly with zero U+FFFD replacement characters.
- Adversarial checklist completed: hidden target averaging, parity, target-uniformity, sign, Euler-product convergence, prime-power contamination, epsilon-dependent constants, and finite exceptions were each checked explicitly.
- No local Lean compilation was run. No push was performed. Research writes remained inside outputs/G13.
- Final conclusion remains negative for an unconditional resolution: no candidate_breakthrough. The clean positive conditional route is Huang-Li ordinary EH plus target-dependent Mobius-twisted EH at complementary distribution levels.

## 2026-08-28 — completion
- Final RESULT.md SHA-256: `ead4b68d1ed0b5c92580f87e43d1338b46596de02919490a21a037788fc6b568`.
- LWS child `goldbach-g13-260828` was marked complete successfully with completion ref `sha256:ead4b68d1ed0b5c92580f87e43d1338b46596de02919490a21a037788fc6b568`.
- LWS reported durable task status `completed`, legacy task state `COMPLETED`, generation 1, protocol revision 4.
- Unresolved blockers remain exactly those listed in RESULT.md section 12; no candidate breakthrough and no unconditional Goldbach proof are claimed.
