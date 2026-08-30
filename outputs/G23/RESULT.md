# G23 RESULT — induction/descent schemes for binary Goldbach

## Bottom line

**[open]** No induction/descent proof of the binary Goldbach conjecture was obtained.

The main outcome is a rigorous failure taxonomy plus several self-contained lemmas showing why the most natural schemes do not close. The strongest negative result is that the literal `N-2 -> N` lift by adding 2 to one prime summand fails on an **infinite arithmetic progression**, not merely at sporadic examples. More generally, any induction using a finite menu of fixed one-summand prime shifts would force at least one corresponding fixed prime gap to occur infinitely often, so it hides a Polignac-type problem. Allowing variable/two-sided shifts avoids that exact fixed-gap statement but turns the step into an exact two-prime correlation condition equivalent to producing a Goldbach representation of the target.

No `candidate_breakthrough` is claimed.

---

## 1. Exact replacement formulation

Let

`R(n) = { p prime : n-p is prime }`.

Suppose a smaller even integer `m=n-d` has a Goldbach representation

`m=p+q`.

A general replacement identity has

`n=(p+a)+(q+d-a)`.

### [proved_lemma] Translation lemma

Such a replacement succeeds exactly when `r=p+a` belongs to `R(n)`, because

`q+d-a = n-(p+a)=n-r`.

So an algebraic replacement formula by itself does not reduce the problem. It becomes useful only if an independent theorem forces simultaneous primality of the two shifted terms.

For a hypothetical least counterexample `N`, strong induction gives `R(N-d) != empty` for every smaller even predecessor, but `R(N)=empty` precisely says that **every** attempted shift from **every** predecessor representation has at least one composite target summand. This is compatible with minimality and is not a contradiction.

---

## 2. Literal `N-2` induction

From

`N-2=p+q`

one may try

`N=(p+2)+q` or `N=p+(q+2)`.

This requires a representation of `N-2` containing a prime whose translate by 2 is also prime.

### [refuted] Universal local `+2` lift

It already fails at

`38=7+31=19+19`,

because `7+2=9`, `31+2=33`, and `19+2=21` are composite. Thus the induction step fails at target `N=40`, even though 40 itself is Goldbach.

### [proved_lemma] Infinite modular obstruction

If `N` is even and `N≡1 (mod 3)`, then the `N-2 -> N` one-summand lift succeeds **iff `N-5` is prime**.

Proof. A successful lift gives

`N=r+q`, with `r-2`, `r`, and `q` prime.

If `r>5`, the twin pair `(r-2,r)` has residues `(2,1) mod 3`, so `r≡1 mod3`; since `N≡1 mod3`, the complementary prime satisfies `q≡0 mod3`, hence `q=3`. Therefore `N-5=r-2` is prime. If `r=5`, then directly `q=N-5` is prime. Conversely, if `N-5` is prime, then

`N-2=3+(N-5)`

and shifting `3 -> 5` yields `N=5+(N-5)`. ∎

Consequently, for every

`N=30k+10`, `k>=1`,

we have `N-5=5(6k+1)` composite, so the literal `N-2` induction fails. This gives infinitely many blocked targets.

---

## 3. Literal `N-4` induction

From `N-4=p+q`, the obvious nonnegative even splits of 4 are

`(+4,0)`, `(0,+4)`, `(+2,+2)`.

### [refuted] Universal obvious `N-4` lift

The first nondegenerate failure found is predecessor `94`, target `98`. All Goldbach representations of 94 are

`5+89`, `11+83`, `23+71`, `41+53`, `47+47`.

None allows `+4` on one summand, and none allows `+2` on both summands while keeping both prime. Hence the obvious `N-4 -> N` rule is false.

### [proved_lemma] Residue structure of the `+4` branch

A successful one-summand `+4` move produces a target prime `r` with `r-4` prime. Except for `(3,7)`, such an upper distance-4 member has `r≡2 mod3`.

If `N≡2 mod3`, the `+4` branch succeeds iff `N-7` is prime. The proof is the same mod-3 degeneracy argument as above: the complementary prime must be 3 unless `r=7`, and both cases reduce to `N-7` prime.

The `(+2,+2)` branch behaves differently: two nonexceptional upper twin members are both `1 mod3`, so their sum is naturally `2 mod3`. Thus the two branches have complementary residue behavior; simple congruence arguments alone do not kill the full `N-4` scheme.

---

## 4. Finite menus of fixed replacement steps

For a finite set `D` of positive even increments define

`B_D = { r prime : r-d is prime for some d in D }`.

### [proved_lemma] Fixed-step induction is Polignac-hard

Assume every sufficiently large even `N` can be proved by choosing some `d in D`, taking a Goldbach representation of `N-d`, and increasing one summand by exactly `d` while keeping it prime. Then at least one fixed `d in D` occurs as a difference of two primes infinitely often.

Proof. Every successful lift gives `N=r+s` with `r in B_D` and `s` prime, so all sufficiently large even integers lie in `P+B_D`.

If `B_D` were finite, choose for each `b in B_D` a distinct odd prime `ell_b`. By the Chinese remainder theorem there are arbitrarily large even `N` satisfying

`N≡b (mod ell_b)` for every `b in B_D`.

Take such an `N` large enough that `N-b>ell_b` for every `b`. Then every `N-b` is composite, so `N` cannot lie in `P+B_D`, contradiction. Therefore `B_D` is infinite. Since `D` is finite, one `d in D` occurs infinitely often. ∎

Consequences:

- `D={2}` would prove infinitely many twin primes.
- `D={2,4}` would prove infinitely many prime pairs at distance 2 or 4.
- Adding the fixed split `(+2,+2)` does not remove this hardness, because every successful target then contains an upper twin member.

This explains why a finite fixed-template induction is not a soft consequence of ordinary Goldbach induction.

---

## 5. Combined naive `N-2/N-4` rule

The combined rule is equivalent to requiring a Goldbach representation

`N=r+s`

where at least one summand belongs to

`B={r prime : r-2 prime OR r-4 prime}`.

### [finite_verified] Diagnostic to 100000

A modest exact sieve found no even `10<=N<=100000` missing from `P+B` (`|P|=9591`, `|B|=2439` in that range).

This finite success is not promoted to an infinite claim. By the preceding CRT lemma, an eventual theorem `P+B` contains all sufficiently large evens would already force infinitely many distance-2 or distance-4 prime pairs.

---

## 6. Prime-gap schemes

Let a represented predecessor be `m=p+q`, and move to nearby primes

`p'=p+alpha`, `q'=q+beta`.

Then

`p'+q'=m+alpha+beta`.

### [proved_lemma] Exact-sum mismatch

To hit the prescribed target `N=m+d`, one needs the exact equation

`alpha+beta=d`.

Prime-gap or short-interval theorems give inequalities on `alpha` and `beta`, not this correlated equality. Therefore they can show that a sum of two primes lies **near** the target without selecting the target itself.

A clean black-box countermodel shows why gap control alone is insufficient: the set

`A={n>=1 : n≡1 mod4}`

has consecutive gaps exactly 4, but `A+A` contains only numbers `≡2 mod4`, missing every multiple of 4. This does not model all properties of primes; it proves only that a gap bound, by itself, cannot imply an additive-basis conclusion.

### [proved_lemma] Prime-gap staircase equivalence

Enumerate odd primes `3=p_1<p_2<...` and give grid vertex `(i,j)` the weight

`w(i,j)=p_i+p_j`.

Moving one coordinate to the next prime changes the weight by a prime gap. Every vertex is reachable from `(1,1)` by monotone moves. Hence

“for every even `N>=6`, some prime-gap staircase hits weight `N`”

is exactly equivalent to Goldbach: hitting `N` is precisely finding `p_i+p_j=N`.

Thus a next-prime/previous-prime walk has not reduced the problem unless it adds an independent theorem forcing every even level to be hit.

---

## 7. “Approximate, then descend on the residual”

A tempting variant is:

1. use a short-interval theorem to produce `p+q'=N-e` with small even residual `e`;
2. invoke strong induction to write `e=a+b` with primes `a,b`;
3. merge the residual representation into the two main summands.

### [refuted] Naive residual merge

For odd primes, `(p+a)` and `(q'+b)` are even and greater than 2, hence composite. Goldbach of the residual supplies odd summands, whereas a prime-to-prime shift between odd primes must be even.

Rewriting the residual using even differences merely creates conditions such as `p+(a-b)` prime and a complementary shifted term prime, returning to the simultaneous-prime translation condition of Section 1. No well-founded descent parameter was found that both decreases and composes into a two-prime representation.

---

## 8. Literature directly relevant to the obstruction

### [literature] Short intervals / prime gaps

R. C. Baker, G. Harman, J. Pintz, “The Difference Between Consecutive Primes, II,” *Proceedings of the London Mathematical Society* 83 (2001), 532–562. Theorem 1: for all sufficiently large `x`, `[x-x^0.525,x]` contains a prime.

- DOI: `10.1112/plms/83.3.532`
- URL: `https://doi.org/10.1112/plms/83.3.532`

This controls gap size but not the exact correlated displacement needed by an induction step.

### [literature] Bounded gaps and parity barrier

D. H. J. Polymath, “Variants of the Selberg sieve, and bounded intervals containing many primes,” *Research in the Mathematical Sciences* 1 (2014), article 12.

- arXiv: `1407.4897`
- DOI: `10.1186/s40687-014-0012-7`
- Theorem 4(i): unconditional `H_1<=246`.
- Theorem 5 (under generalized Elliott–Halberstam): either the twin-prime conjecture holds, or for every sufficiently large multiple of 6 at least one of `n,n-2` is a Goldbach number, and similarly with `n+2`.
- The paper's parity-problem section explains why its sieve framework cannot push the conditional gap bound below 6 by purely sieve-theoretic means.

Theorem 5 is especially instructive here: even a deep theorem ensuring a represented even within distance 2 does not provide the missing transport from the neighbor to the prescribed target.

James Maynard, “Small gaps between primes,” *Annals of Mathematics* 181 (2015), 383–413.

- arXiv: `1311.4600`
- DOI: `10.4007/annals.2015.181.1.7`

It establishes bounded gaps (600 in that paper) and finite `liminf(p_{n+m}-p_n)` for fixed `m`, but again at favorable locations rather than uniformly attached to each Goldbach target.

### [literature] Twin-prime strengthened Goldbach statements

Dan Zwillinger, “A Goldbach Conjecture Using Twin Primes,” *Mathematics of Computation* 33(147) (1979), p.1071.

- DOI: `10.1090/S0025-5718-1979-0528060-5`

It computationally found 33 exceptions below 5000 to representation as a sum of two twin-prime members and no further exceptions up to `10^6`; this is finite evidence only.

Tushar Pandey, “An intermediate conjecture between Goldbach and Dubner: every even number is the sum of a prime and a twin prime,” arXiv `2608.02381v2` [math.NT].

- submitted: 2026-08-03
- revised v2: 2026-08-26
- URL: `https://arxiv.org/abs/2608.02381`
- arXiv DOI: `10.48550/arXiv.2608.02381`
- Conjecture (S): every even `n>=6` is a prime plus a member of a twin-prime pair.
- Theorem 1: if (S) holds on a positive-lower-density set of evens, twin primes are infinite; in particular (S) implies both Goldbach and the twin-prime conjecture.
- Theorem 2: orientation rigidity modulo 3 for twin members in Goldbach partitions.
- v2 abstract: conditional Romanov/Selberg-sieve positive-density result assuming a Hardy–Littlewood-order lower bound for twin primes; exhaustive verification of (S) through `10^14`, least twin summand at most 23029.

This very recent preprint independently confirms the central hardness phenomenon: forcing a Goldbach representation to contain a fixed-gap prime member is stronger than ordinary Goldbach in a way that already reaches the twin-prime conjecture.

---

## 9. Failure taxonomy

| Scheme | Status | Exact obstruction |
|---|---|---|
| `N-2`, add 2 to one summand | **refuted** | Infinite failures `N=30k+10`; in class `N≡1 mod3` success iff `N-5` prime. |
| `N-4`, obvious `+4` / `+2,+2` | **refuted** | Concrete failure at target 98; branches require fixed-gap prime patterns. |
| Finite menu of fixed one-summand shifts | **proved_lemma: hardness transfer** | Universal success forces at least one fixed gap in the menu to occur infinitely often. |
| Arbitrary two-sided replacement | **open / circular without new theorem** | Successful shift is exactly an element of `R(N)`; unrestricted flexibility restates Goldbach. |
| Prime-gap bounds | **insufficient as black box** | Bounds give `alpha,beta` ranges, not exact `alpha+beta=d`. |
| Next-prime staircase | **equivalent reformulation** | Hitting every even grid level is exactly Goldbach. |
| Approximate target then induct on residual | **refuted in naive form** | Residual Goldbach primes have wrong parity for prime-to-prime shifts; corrected versions restore simultaneous-prime constraints. |
| Positive-density / almost-all neighbor results | **insufficient for induction** | No uniform control of the specified target or exceptional set. |

---

## 10. Stress test of hidden proof issues

- **Averaging:** no average or positive-density statement was promoted to a pointwise theorem.
- **Parity:** odd-prime shifts must be even; the residual-merging idea fails immediately on parity, and sieve parity remains a known barrier for fixed prime patterns.
- **Uniformity:** prime-gap theorems apply at many/all sufficiently large locations only in the sense of locating some nearby prime; they do not coordinate two summands uniformly for every target.
- **Sign:** forward-only moves can skip `N`; allowing negative moves removes monotonicity and turns the replacement equation into a restatement of target representability.
- **Convergence/termination:** no iterative scheme produced a strictly decreasing invariant that preserves the two-prime structure and forces exact termination at residual 0.
- **Finite exceptions:** finite computations were used only to refute local lemmas or test strengthened properties. They do not prove any infinite statement.

---

## 11. Unresolved blockers

**[open]** A successful induction/descent proof would need a genuinely new theorem of one of the following types:

1. a **uniform additive-correlation theorem** guaranteeing, for every large target `N`, simultaneous primality of two correlated shifted summands; or
2. a **well-founded descent transformation** that maps a hypothetical least Goldbach counterexample to a smaller counterexample without presupposing a representation of the target; or
3. a replacement principle strong enough to transport a nearby Goldbach representation to the exact target while avoiding fixed-gap Polignac hardness and sieve parity.

No such theorem was found.

**[heuristic]** Hardy–Littlewood heuristics make strengthened sets such as prime + twin-member look very plausible and explain the strong finite coverage, but this is not an induction mechanism and supplies no uniform proof.

**[conditional]** Pandey v2 obtains only positive-density representability under a Hardy–Littlewood-order lower bound for twin primes; Polymath obtains nearby-even Goldbach alternatives only under generalized Elliott–Halberstam. Neither closes the pointwise induction step.

**[candidate_breakthrough]** None.

---

## Session / Goal status at conclusion

- Durable LSM session: `s_72976e562443f813eedbf32a`
- Active run used for this child: `r_cda0b8694ff721ef1b8af66b`
- Goal mode: active during research; all research steps completed before final delivery step.
- Local Lean compilation: **not run**.
- Write scope respected: only `outputs/G23/` was modified.
