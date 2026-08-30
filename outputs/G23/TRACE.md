# G23 TRACE — induction/descent schemes for binary Goldbach

Chronological research trace. Claim-status vocabulary follows `00_RESEARCH_PROTOCOL.md`.

## 2026-08-28 19:33 +08 — session/bootstrap checkpoint
- Durable LSM session started: `s_72976e562443f813eedbf32a`; active run `r_cda0b8694ff721ef1b8af66b`.
- Bound to LWS child `goldbach-g23-260828` from the LWS repo.
- Goal mode started with steps: read task/protocol; test nearby-even replacement schemes; test prime-gap/descent variants; consult primary literature only if material; write result/hash/complete child.
- Read `00_RESEARCH_PROTOCOL.md` and `tasks/G23.md`. No shared source note has yet been read because the task is self-contained and no imported claim is presently needed.
- Hard constraints adopted: write only under `outputs/G23/`; no local Lean compilation; finite computation is diagnostic only; no Goldbach claim without a rigorous infinite argument and stress tests for averaging/parity/uniformity/sign/convergence/finite exceptions.

## Research agenda initialized
1. Formalize what an induction step from a known representation of `N-2k` to `N` would have to accomplish.
2. Test the literal shifts `N-2`, `N-4`, then more general replacement identities `p+q=N-2k -> p'+q'=N`.
3. Separate three mechanisms: preserve one prime and replace the other; replace both primes with nearby primes; use prime-gap control to choose a nearby represented even integer.
4. Search for unconditional lemmas that are true but weaker than Goldbach, and identify exactly where any route becomes equivalent to a prime-pair existence statement.
5. Use modest computation only to falsify over-strong local lemmas or expose nonuniformity.

## 2026-08-28 19:35 +08 — literal lift from `N-2`
- **Derivation.** Suppose the induction hypothesis gives `N-2=p+q` with primes `p,q`. A one-summand lift keeping `p` fixed has the form `N=p+(q+2)`, so it requires `q+2` prime; symmetrically one may require `p+2` prime. Thus ordinary Goldbach for `N-2` supplies too little information: the step needs a Goldbach representation containing a member of a lower twin-prime pair.
- **Finite refutation of the universal local-lift lemma.** A modest sieve search (Python 3.11 workbuddy environment, trial via exact Eratosthenes sieve, range below 100000) found the first nondegenerate failure at `m=38`: its Goldbach representations are `38=7+31=19+19`; `7+2=9`, `31+2=33`, `19+2=21` are composite. Therefore the statement “every represented even `m` has a representation `p+q` with `p+2` or `q+2` prime” is **refuted**, already at 38. Consequently the deterministic induction `N-2 -> N` by adding 2 to one summand fails at `N=40` even though 40 itself is Goldbach (`3+37`, etc.).
- **General fixed increment diagnostic.** For one-summand shifts by `d`, first nondegenerate failures found were: `d=2`: 38; `d=4`: 28; `d=6`: 6; `d=8`: 38; `d=10`: 28; `d=12`: 6. These are finite counterexamples to the corresponding universal replacement lemmas, not statements about Goldbach itself.

## 2026-08-28 19:36 +08 — literal lift from `N-4`
- From `N-4=p+q`, the obvious nonnegative even increment decompositions of 4 are `(4,0)`, `(0,4)`, `(2,2)`. A local lift would require one of `p+4`, `q+4`, or simultaneously `p+2` and `q+2` to be prime.
- **Finite refutation.** The first nondegenerate failure found is `m=94`, with all Goldbach representations `5+89`, `11+83`, `23+71`, `41+53`, `47+47`. None allows `+4` on one summand or `+2` on both while retaining primality. Hence the natural `N-4 -> N` replacement rule is **refuted** at `N=98`.
- Decision: simple induction cannot be salvaged by choosing among all representations of only `N-2` or only `N-4` and applying the obvious positive increment split. Next test: arbitrary nearby represented evens and two-sided replacement identities, to determine whether allowing subtraction from one prime merely restates the target Goldbach representation.

## 2026-08-28 19:38 +08 — bounded two-sided replacement experiment (failed run)
- Consider `m=p+q`, target `m+2=r+s`, and write `r=p+δ`, `s=q+(2-δ)`. For odd primes, `δ` is even. Allowing negative `δ` permits one summand to move downward while the other moves upward.
- I attempted a finite search for a universal bound `B` such that some source representation admits `|δ|<=B` and `|2-δ|<=B`. The first implementation repeatedly recomputed Goldbach representation lists and timed out after ~67 s before producing output. **Decision:** discard this inefficient run; do not infer mathematics from it.
- A second optimized attempt precomputed representation lists up to 50000 but also exceeded its 30 s budget (~37 s wall time) before output. **Decision:** stop this expensive formulation; reformulate structurally instead.

## 2026-08-28 19:43 +08 — exact translation lemma and minimal-counterexample form
- Define `R(n)={p prime : n-p is prime}`. If `m=n-d=p+q` and a replacement uses shifts `a` and `d-a`, then the target primes are `r=p+a` and `s=q+d-a`; algebraically `s=n-r`. Therefore a successful two-sided replacement is exactly the production of an element `r in R(n)`. **proved_lemma:** replacement identities themselves add no force; force can only come from an independent theorem guaranteeing the simultaneous primality of the shifted pair.
- If `N` were a least Goldbach counterexample, then every smaller even `N-d` is represented, but for every such representation and every attempted shift `a`, at least one of `p+a`, `q+d-a` must be composite. This is compatible with minimality and is not a contradiction; it is simply `R(N)=empty` rewritten in shifted coordinates.
- In particular, for every representation `N-2=p+q`, both one-summand candidates `p+2` and `q+2` must be composite. Prime-gap upper bounds do not contradict this: `p+2` composite says nothing about whether a prime lies at `p+4`, `p+6`, etc.

## 2026-08-28 19:45 +08 — prime-gap mismatch lemma
- Let `p' = p+alpha` and `q'=q+beta` be primes obtained by moving from a represented predecessor `m=p+q` to nearby primes (forward or backward). Then `p'+q'=m+alpha+beta`. To hit a prescribed target `N=m+d`, one needs the **exact identity** `alpha+beta=d`, not merely bounds such as `|alpha|<=G(p)`, `|beta|<=G(q)`.
- **proved_lemma (gap-only insufficiency as a black box):** the existence of a small prime near each summand cannot by itself close the induction step, because it controls inequalities on `alpha,beta` but not their correlated sum. Even a hypothetical uniform bounded-gap property is logically insufficient to imply an additive-basis property: the model set `A={n>=1:n≡1 (mod 4)}` has consecutive gaps exactly 4, but `A+A` contains only integers `≡2 (mod 4)` and misses every multiple of 4. This does not model all arithmetic facts about primes; it proves only that *gap control alone* cannot supply the missing additive correlation.
- A failed attempt to grep the imported initial source note for induction/gap keywords returned an LSM `FileNotFoundError` despite the file being listed at workspace root. Because no imported claim is needed for this self-contained branch, I did not broaden access or edit shared files.

## 2026-08-28 19:48 +08 — current primary literature on prime gaps
- **literature:** R. C. Baker, G. Harman, J. Pintz, “The Difference Between Consecutive Primes, II,” *Proceedings of the London Mathematical Society* 83 (2001), 532–562, DOI `10.1112/plms/83.3.532`, publisher URL `https://doi.org/10.1112/plms/83.3.532`. Theorem 1 states that for all sufficiently large `x`, `[x-x^0.525,x]` contains a prime. This is a short-interval/gap bound, but by the preceding exact-sum lemma it does not force `alpha+beta=d` for a prescribed induction increment.
- **literature:** D. H. J. Polymath, “Variants of the Selberg sieve, and bounded intervals containing many primes,” *Research in the Mathematical Sciences* 1 (2014), article 12, arXiv `1407.4897`, DOI `10.1186/s40687-014-0012-7`. Theorem 4(i) gives the unconditional bound `H_1<=246`. This proves infinitely many bounded prime gaps but not a fixed gap 2 or 4.
- **literature:** James Maynard, “Small gaps between primes,” *Annals of Mathematics* 181 (2015), 383–413, arXiv `1311.4600`, DOI `10.4007/annals.2015.181.1.7`. The abstract records `liminf(p_{n+1}-p_n)<=600` in that paper and finiteness of `liminf(p_{n+m}-p_n)` for every fixed `m`; again this supplies existence of small gaps somewhere, not the exact shift attached to a Goldbach predecessor representation.

## 2026-08-28 19:51 +08 — an infinite modular obstruction to the literal `N-2` induction
- Reinterpret a successful `N-2 -> N` one-summand lift in target coordinates: `N=(p+2)+q`, where `p,p+2,q` are prime. Thus the shifted target summand `r=p+2` is an **upper twin member** (`r-2` prime).
- **proved_lemma:** If `N≡1 (mod 3)` is even, this lift succeeds **iff `N-5` is prime**.
  - Proof, forward direction: if `N=r+q` with `r-2,r,q` prime and `r>5`, then a twin pair above 3 has residues `r-2≡2`, `r≡1 (mod 3)`. Since `N≡1`, `q≡0 (mod 3)`, so `q=3`; hence `N-5=r-2` is prime. If `r=5`, directly `q=N-5` is prime. Reverse direction: if `N-5` is prime, then `N-2=3+(N-5)` and shifting `3 -> 5` gives `N=5+(N-5)`.
- **proved_lemma / infinite refutation:** For every `N=30k+10` with `k>=1`, `N≡1 (mod 3)` and `N-5=5(6k+1)` is composite; therefore the literal `N-2` lift fails for infinitely many targets. The first is `N=40`, matching the earlier finite counterexample from `38=7+31=19+19`.
- This is stronger than a sporadic computational failure: no choice among *any* Goldbach representations of `N-2` repairs the one-summand `+2` induction on this infinite progression.

## 2026-08-28 19:54 +08 — combining the naive `N-2` and `N-4` moves
- In target coordinates, an `N-2` one-summand lift means a target summand `r` has `r-2` prime. An `N-4` one-summand `+4` lift means a target summand `r` has `r-4` prime. The `+2,+2` move from `N-4` is redundant once an `N-2` lift exists, since either target summand then already has predecessor 2 prime.
- Therefore the combined naive rule succeeds exactly when `N` has a Goldbach representation `N=r+s` in which at least one summand belongs to `B={r prime : r-2 prime OR r-4 prime}`.
- Efficient finite diagnostic: sieve to `100000`, form all sums `P+B`, and compare against Goldbach targets. `|P|=9591`, `|B|=2439`; **no even `10<=N<=100000` was missing from `P+B`**. Status: `finite_verified` only; this is not evidence of an infinite proof.
- **proved_lemma (hardness transfer by CRT):** If every sufficiently large even integer belonged to `P+B`, then `B` would be infinite. Proof: if `B` were finite, choose for each `b in B` a distinct odd prime `ell_b`, and by CRT choose arbitrarily large even `N` satisfying `N≡b (mod ell_b)` for all `b`; then every `N-b` is a composite multiple of `ell_b`, so `N notin P+B`. Thus `B` must be infinite. By pigeonhole, infinitely many elements of `B` satisfy `r-2` prime or infinitely many satisfy `r-4` prime. Hence this strengthened induction route would prove infinitude of twin-prime pairs or of prime pairs at distance 4 (and in particular `H_1<=4`), far beyond the present unconditional `H_1<=246`.
- Decision: the attractive combined `N-2/N-4` scheme is not a low-cost induction lemma; it hides a fixed-prime-gap additive-complement conjecture.

## 2026-08-28 19:58 +08 — highly relevant current preprint discovered
- **literature (current primary preprint):** Tushar Pandey, “An intermediate conjecture between Goldbach and Dubner: every even number is the sum of a prime and a twin prime,” arXiv `2608.02381v2` [math.NT], submitted 2026-08-03, revised 2026-08-26, arXiv DOI `10.48550/arXiv.2608.02381`, URL `https://arxiv.org/abs/2608.02381`.
- Its Conjecture (S) asks that every even `n>=6` be `p+t` with `t` a member of a twin-prime pair. Theorem 1 proves that if (S) even holds on a positive-lower-density set of evens, then twin primes are infinite; thus (S) implies both Goldbach and the twin-prime conjecture. This independently confirms the hardness-transfer phenomenon found above for predecessor-based induction.
- Version 2 abstract states a **conditional** Romanov/Selberg-sieve density theorem: assuming a Hardy–Littlewood-order lower bound `#twin(z) >= c z/log^2 z` for all large `z`, a positive proportion of evens satisfy (S). It also reports exhaustive verification of (S) to `10^14`, with least twin summand at most `23029`. These are conditional/finite results, not an infinite proof.
- The preprint's Theorem 2 gives an orientation-rigidity modulo 3 for twin members in Goldbach partitions. The elementary `N≡1 mod3` obstruction above is the upper-member half of that phenomenon specialized to a predecessor lift.
- Important distinction: G23's combined predecessor set `B` uses **upper twin members (`r-2` prime) or upper distance-4 members (`r-4` prime)**, whereas Pandey's (S) allows either orientation of twin membership. The paper therefore contextualizes but does not prove the G23 combined induction property.

## 2026-08-28 20:03 +08 — `N-4` residue analysis
- A one-summand `+4` lift from `N-4` gives a target prime `r` with `r-4` prime. Except for the pair `(3,7)`, such an upper distance-4 member satisfies `r≡2 (mod 3)`.
- **proved_lemma:** If `N≡2 (mod 3)`, a one-summand `+4` lift succeeds iff `N-7` is prime. Forward: for `r>7`, the complementary prime is `q=N-r≡0 (mod3)`, hence `q=3`, so `r-4=N-7` is prime; for `r=7`, the complement itself is `N-7`. Reverse: `N-4=3+(N-7)` and shift `3->7`.
- The two-summand `(+2,+2)` branch is different: target summands are both upper twin members. For members `>5` each is `1 mod3`, so their sum is naturally `2 mod3`; thus exactly in the residue class where the `+4` branch becomes degenerate, the split branch has no mod-3 obstruction. This explains why combining the obvious `N-4` moves can survive simple congruence tests even though it failed concretely at `N=98`.
- For `N≡1 (mod3)` and `N>10`, a `(+2,+2)` lift is impossible by residues (two nonexceptional upper twin members sum to `2 mod3`; involving a single `5` gives `0 mod3`). Hence in this class the `N-4` scheme relies entirely on an upper distance-4 member in a Goldbach representation, again a fixed-gap additive condition.

## 2026-08-28 20:06 +08 — prime-gap staircase is exactly Goldbach in disguise
- Enumerate odd primes `3=p_1<p_2<...`. Consider the grid of vertices `(i,j)` with weight `w(i,j)=p_i+p_j`; moving right/up changes the weight by an actual prime gap. Starting from `(1,1)`, every vertex is reachable by monotone moves.
- **proved_lemma:** “For every even `N>=6`, some prime-gap staircase path hits weight exactly `N`” is equivalent to binary Goldbach for `N`: hitting `N` is literally choosing `i,j` with `p_i+p_j=N`, while every such pair defines a reachable vertex. Thus an induction/descent proposal based on successively replacing a summand by the next/previous prime has not reduced the problem unless it supplies an independent theorem that forces the staircase to hit each prescribed even level.
- Gap bounds control the sizes of grid edge increments but do not imply that the two-dimensional set of vertex weights contains every even integer; the earlier `1 mod4` syndetic model illustrates the logical gap.

## 2026-08-28 20:09 +08 — nearby-even theorem in the bounded-gap literature
- **literature:** In the same D. H. J. Polymath 2014 paper, Theorem 5 (“Disjunction”) states under generalized Elliott–Halberstam that at least one of: (a) the twin-prime conjecture; or (b) for every sufficiently large multiple of 6, at least one of `n` and `n-2` is a sum of two primes, and similarly with `n+2` in place of `n-2`. DOI/arXiv as above (`10.1186/s40687-014-0012-7`, arXiv:1407.4897).
- This is directly relevant to descent: even a very deep conditional theorem that guarantees a Goldbach sum *within distance 2* does not identify the prescribed target. An induction step needs a mechanism transporting representability from the neighbor to `n`; the `N-2` transport is exactly what the infinite modular obstruction refutes. Hence “there is a represented nearby even” and “the target is represented” are distinct uniform statements.
- The paper also explicitly discusses Selberg's parity barrier and says purely sieve-theoretic methods cannot push its conditional `H_1<=6` to a smaller bound. This supports the diagnosis that fixed exact prime correlations, not merely average distribution or bounded gaps, are the bottleneck.

## 2026-08-28 20:12 +08 — older twin-Goldbach computation
- **literature:** Dan Zwillinger, “A Goldbach Conjecture Using Twin Primes,” *Mathematics of Computation* 33(147) (July 1979), p.1071, DOI `10.1090/S0025-5718-1979-0528060-5`. The note computationally tested representation as a sum of two twin-prime members up to `10^6` and found 33 exceptions, all below 5000 (including the triple `94,96,98`). No infinite theorem is claimed.
- Relevance: strengthened Goldbach statements involving fixed-gap prime subsets have long displayed abundant finite success while remaining conjectural. The appearance of `98` is also a useful warning: our `N-4` local-lift failure at target `98` is not accidental; this neighborhood is exceptional for an even stronger twin-member sum property too, though the two properties are not identical.

## 2026-08-28 20:16 +08 — general finite-step induction hardness lemma
- Let `D` be any finite set of positive even increments, and define `B_D={r prime : r-d is prime for some d in D}`.
- **proved_lemma:** Suppose a proposed induction proves every sufficiently large even `N` by selecting some `d in D`, taking a Goldbach representation of `N-d`, and increasing one summand by exactly `d` while keeping it prime. Then at least one fixed `d in D` occurs as a difference of two primes infinitely often.
  - A successful lift gives `N=r+s` with `r in B_D`, `s` prime, so all sufficiently large evens lie in `P+B_D`.
  - If `B_D` were finite, choose a distinct odd prime `ell_b` for each `b in B_D`; CRT gives arbitrarily large even `N` with `N≡b (mod ell_b)` for every `b`. Choosing `N` large enough makes every `N-b>ell_b` composite, contradicting `N in P+B_D`.
  - Thus `B_D` is infinite. Since `D` is finite, pigeonhole gives some fixed `d in D` for which `r-d,r` are prime infinitely often.
- Consequences: `D={2}` would force the twin-prime conjecture; `D={2,4}` forces infinitely many prime pairs at distance 2 or 4. More generally, any *finite menu* of one-summand replacement steps is at least as hard as proving one fixed Polignac-type gap in that menu occurs infinitely often.
- The same conclusion applies to the obvious split `(+2,+2)` because every successful target then contains an upper twin member; adding such finitely many split templates does not remove the fixed-gap hardness.

## 2026-08-28 20:20 +08 — “approximate then correct the residual” descent
- Candidate scheme: from a represented predecessor `m=p+q<N`, use a short-interval theorem to choose a prime `q'` near `q+(N-m)`, obtaining `p+q'=N-e` with a smaller even residual `e`; then invoke strong induction on `e` and somehow merge the representation of `e` into the two summands.
- **parity failure of the naive merge:** if `e=a+b` with odd primes `a,b` and `p,q'` are odd primes, the tempting replacement `(p+a)+(q'+b)` has both would-be summands even and >2, hence composite. Goldbach of the residual supplies odd summands, whereas admissible prime-to-prime shifts between odd primes must be even. Thus strong induction on the residual is not naturally composable with the predecessor representation.
- One may rewrite even shifts using differences of residual primes, e.g. `a-b`, but then one is again asking that specific shifted values such as `p+(a-b)` and the complementary shift of `q'` are prime. By the exact translation lemma this reinstates a simultaneous prime-correlation problem rather than descending to a smaller Goldbach instance.
- **decision:** approximation by prime gaps can reduce numerical error but does not create a well-founded descent parameter whose Goldbach representation composes into a two-prime target representation.

## 2026-08-28 20:23 +08 — explicit stress test of proof obligations
- **Averaging:** positive-density or “almost all” representability is insufficient for induction on a specified `N`; an exceptional set can contain the target. Pandey v2's conditional theorem deliberately yields only a positive proportion, illustrating this gap.
- **Parity:** naive merging of a residual Goldbach pair into odd prime summands produces even composites; sieve parity barriers also obstruct forcing exact two-prime/fixed-gap patterns.
- **Uniformity:** short-interval prime theorems give primes for all sufficiently large locations with size bounds, but do not uniformly coordinate *two* locations so their displacements sum to a prescribed `d`. Bounded-gap theorems give infinitely many favorable locations, not one attached to each target `N`.
- **Sign:** forward-only moves are monotone but can skip the target; allowing backward moves makes the shift equation `alpha+beta=d` flexible enough to become a restatement of `R(N)≠empty`, and introduces no independent descent.
- **Convergence/termination:** iterative next-prime moves form a monotone staircase whose weights may jump over `N`; if backtracking is allowed there is no demonstrated contraction and cycles are possible. No candidate scheme supplies a decreasing integer measure that both preserves primality and forces eventual exact equality.
- **Finite exceptions:** all computational checks here are explicitly finite. The strongest relevant current preprint verifies its stronger twin-touching statement to `10^14`, yet still labels the infinite statement a conjecture; finite verification cannot substitute for the missing uniform theorem.

## 2026-08-28 20:26 +08 — delivery checkpoint
- `RESULT.md` written with self-contained proofs, failure taxonomy, literature provenance, claim-status labels, and unresolved blockers.
- Recomputed SHA-256 of `RESULT.md`: `2e859cb699454ea0390a99b9d1ed8f0993251d1f49b0a9d2c5c62c261eef93dd`.
- Required outputs present: `TRACE.md` and `RESULT.md`; no Lean/lake command was run.
- Unresolved blocker summary: every tested induction/descent route ultimately needs either (i) a uniform two-prime additive-correlation theorem at the exact target, (ii) a fixed-gap prime-pattern theorem strong enough to be Polignac-hard, or (iii) a genuinely well-founded descent transformation that does not presuppose target representability. None was found.
- LSM status immediately before completion: durable session `s_72976e562443f813eedbf32a`, run `r_cda0b8694ff721ef1b8af66b`, Goal mode active with research steps completed and only final delivery/closure remaining.

## 2026-08-28 20:30 +08 — closure
- Goal plan `0032ab3c36594f81a927611bf56a0845` finished successfully with all 5 steps completed; Goal mode is now off because the plan is terminal/completed.
- LWS child `goldbach-g23-260828` marked `completed` with completion ref `sha256:2e859cb699454ea0390a99b9d1ed8f0993251d1f49b0a9d2c5c62c261eef93dd`; LWS reported durable task status `completed`, generation 1, protocol revision 4.
