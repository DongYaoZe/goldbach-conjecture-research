# G18 RESULT — finite modular covering obstructions to binary Goldbach

## Bottom line

**Status: proved_lemma.** There is **no genuine finite local congruence obstruction** to the binary Goldbach equation for an even integer `N`: for every finite set of primes `Q`, CRT leaves reduced residue classes for a prime summand `p` such that no `q in Q` divides `N-p`.

**Status: proved_lemma + literature.** If `Q` is fixed independently of `N`, then for all sufficiently large even `N` there is an actual Goldbach-candidate prime `p<=N-2` escaping every divisor in `Q`. If a finite set `Q_N` is allowed to grow with `N`, this conclusion is no longer uniform. Linnik's theorem gives a quantitative escape only at scale `p << M_N^5`, where `M_N=prod_{q in Q_N}q` (using Xylouris 2018).

**Status: proved_lemma.** The natural growing choice `Q_N={q prime:q<=sqrt(N)}` is a strict cover of all candidate prime summands **iff `N` is a Goldbach counterexample**. Thus “finite for each `N`” merely restates Goldbach and is not a new obstruction mechanism.

No proof or disproof of Goldbach is claimed.

---

## 1. Exact candidate-cover problem

Fix an even `N>=4` and define

`P_N = {p prime : 2 <= p <= N-2}`.

The upper cutoff excludes the irrelevant complement `N-p=1`.

For a finite set `Q` of primes:

- **weak residue cover:** for every `p in P_N`, some `q in Q` satisfies `q | N-p`, equivalently `p ≡ N (mod q)`;
- **strict modular compositeness cover:** for every `p in P_N`, some `q in Q` satisfies both `q | N-p` and `q < N-p`.

The strict inequality is essential. Divisibility by `q=N-p` does not prove compositeness.

### Lemma 1 — strict covers are exactly finite counterexample certificates

**Status: proved_lemma.** For fixed `N`, there exists some finite strict cover `Q` iff `N` is not a sum of two primes.

**Proof.** If a strict cover exists, every `N-p` with `p in P_N` has a proper prime divisor, hence is composite; therefore no Goldbach representation exists. Conversely, if `N` is a Goldbach counterexample, every `N-p>=2` is composite, hence has a prime divisor `<N-p`. Choose one such divisor for each of the finitely many `p in P_N` and take their union. ∎

So allowing an arbitrary finite `Q=Q_N` for each `N` does not create a new route: it is equivalent to the original pointwise problem.

---

## 2. CRT escape theorem

Let

`M = prod_{q in Q} q`

and define the reduced escape classes

`U_Q(N) = {a mod M : gcd(a,M)=1 and a != N (mod q) for every q in Q}`.

### Lemma 2 — exact escape-class count

**Status: proved_lemma.** For even `N`,

`|U_Q(N)| = prod_{q in Q, q>2, q|N}(q-1) * prod_{q in Q, q>2, q∤N}(q-2)`,

with the `q=2` factor equal to `1` when `2 in Q`. In particular `|U_Q(N)|>0`.

**Proof.** CRT separates the choices modulo each prime `q`.

- At `q=2`, even `N` has residue `0`, while the only unit residue is `1`, so one choice remains.
- For odd `q|N`, the forbidden residue `N mod q` is `0`, already excluded by the unit condition, leaving `q-1` choices.
- For odd `q∤N`, among the `q-1` unit residues exactly one, `N mod q`, is forbidden, leaving `q-2` choices.

Multiply the independent counts. ∎

### Consequence

**Status: proved_lemma.** No finite fixed set of prime divisors creates a local contradiction. There is always a residue class `a mod M` in which both `a` and `N-a` avoid all primes of `Q`.

Equivalently, for a prime modulus `q`, the number

`nu_q(N)=#{a mod q : a !=0 and N-a !=0}`

is

- `1` for `q=2` and even `N`;
- `q-1` for odd `q|N`;
- `q-2` for odd `q∤N`.

All local factors are positive, so every finite product modulus has locally admissible Goldbach residue pairs.

---

## 3. Fixed finite Q cannot obstruct all large even N

### Theorem 3

**Status: proved_lemma, using Dirichlet's theorem on primes in arithmetic progressions.** Fix a finite `Q`. Then there exists `B(Q)` such that every even `N>B(Q)` has a prime `p<=N-2` with

`q ∤ N-p` for all `q in Q`.

**Proof.** Let `M=prod Q`. For each residue class `b mod M` compatible with even `N`, Lemma 2 gives some reduced class `a_b in U_Q(b)`. Dirichlet's theorem gives a prime `p_b ≡ a_b (mod M)`. There are only finitely many relevant `b`; choose `B(Q)=1+max_b p_b`. If `N>B(Q)` and `N≡b (mod M)`, then `p_b<=N-2` and `p_b` avoids every congruence `p≡N (mod q)`. ∎

This proof uses no averaging and no uniform prime-distribution estimate because `Q` is fixed.

---

## 4. General finite modular predicates reduce to fixed prime divisors

### Lemma 4

**Status: proved_lemma + Dirichlet.** Any finite Boolean combination of congruence conditions that, by congruence information alone, is claimed to force an integer `x` to be composite for all sufficiently large selected `x`, reduces to finitely many fixed prime divisibility conditions.

**Reason.** A finite modular predicate depends only on `x mod M` for one finite lcm `M`. If a selected residue `r mod M` is coprime to `M`, Dirichlet gives infinitely many primes in that class, so that residue cannot universally force compositeness. Hence every selected residue is nonunit and has some prime `q|gcd(r,M)`, which divides every integer in that class. Collect these finitely many `q`.

Thus composite moduli and prime powers do not create a loophole: `m|x` or `q^k|x` already implies divisibility by a prime `q`.

Applied to `x=N-p`, every genuine finite modular compositeness rule collapses to conditions `p≡N (mod q)` for finitely many primes `q`.

---

## 5. The real loophole: Q may grow with N

The fixed-`Q` theorem is not uniform when `Q=Q_N` changes with `N`.

Let `M_N=prod_{q in Q_N}q`. CRT still gives an escaping reduced residue class modulo `M_N`, but the least prime in that class may exceed `N`.

### Quantitative Linnik corollary

**Status: literature + proved deduction.** Xylouris' published 2018 result makes exponent `L=5` admissible in Linnik's theorem. Hence there is an absolute constant `C` such that every reduced class modulo `M` contains a prime `p <= C M^5`.

Therefore a proposed modular cover `Q_N` is impossible whenever

`C M_N^5 <= N-2`.

Equivalently, any possible `N`-dependent cover must have modulus at least on the rough scale `N^(1/5)` up to the absolute constant. This is only a necessary condition and is far from sufficient.

### Canonical growing cover

Define

`Q_N = {q prime : q <= sqrt(N)}`.

**Status: proved_lemma.** `Q_N` is a strict modular compositeness cover of `P_N` iff `N` is a Goldbach counterexample.

Indeed, every composite `N-p` has a prime factor `q<=sqrt(N-p)<=sqrt(N)` and `q<N-p`. Conversely, a strict cover makes every complement composite.

This pinpoints the obstruction: the natural covering modulus is the primorial through `sqrt(N)`, enormously larger than `N`. CRT says many locally admissible residue classes remain, but it gives no reason one of those classes should contain a prime below `N`.

That is a global prime-distribution/sieve issue, not a missing finite congruence condition.

---

## 6. Local-factor consistency check

**Status: proved_lemma.** Normalizing the local count gives

- `2` at `q=2`;
- `q/(q-1)` for odd `q|N`;
- `q(q-2)/(q-1)^2 = 1-1/(q-1)^2` for odd `q∤N`.

All factors are positive. The base product over odd primes converges to a positive value because

`sum_q 1/(q-1)^2 < infinity`

and `log(1-x)=-x+O(x^2)`.

This matches the familiar positivity of Goldbach's local singular-series factors, but no Hardy-Littlewood asymptotic is assumed or inferred.

---

## 7. Reproducible finite checks

**Status: finite_verified.** Script: `outputs/G18/search_modular.py`; captured stdout: `outputs/G18/search_output.txt`.

The script uses only a sieve through 5000 and small residue enumeration.

Key checks:

- For `Q={2,3,5,7}`, `M=210`, the CRT count formula was verified for all 105 even residue classes modulo 210.
- Escape-class counts ranged from 15 to 48.
- For fixed initial-prime sets, actual prime escapes below `N` appeared after only tiny finite exceptions in the tested range through `N=5000`.
- For `Q={2,3,5,7}`, weak covers occurred for `N=4,6,8,10,12` up to 500, but no strict cover occurred.
- At `N=10`, the weak hits `10-3=7`, `10-5=5`, `10-7=3` demonstrate the equality flaw directly.

These computations validate definitions and finite examples only; they are not evidence for the infinite Goldbach conjecture.

---

## 8. Literature provenance

**Status: literature.**

1. Triantafyllos Xylouris, **“Linniks Konstante ist kleiner als 5”**, *Chebyshevskii Sbornik* 19(3) (2018), 80–94. Received 18 June 2018; accepted 10 October 2018. DOI: `10.22405/2226-8383-2018-19-3-80-94`. Primary page: https://www.mathnet.ru/rus/cheb681 . The abstract states that `L=5` is admissible. No arXiv identifier was located.

2. Triantafyllos Xylouris, **“On the least prime in an arithmetic progression and estimates for the zeros of Dirichlet L-functions”**, *Acta Arithmetica* 150 (2011), 65–91. DOI: `10.4064/aa150-1-4`. Publisher: https://www.impan.pl/en/publishing-house/journals-and-series/acta-arithmetica/all/150/1/83078/on-the-least-prime-in-an-arithmetic-progression-and-estimates-for-the-zeros-of-dirichlet-l-functions . **Theorem 1.1** states `P(a,q) <= C q^5.18` with effectively computable `C`. Related earlier arXiv record: **“On Linnik's constant”**, arXiv:`0906.2749` (submitted 15 June 2009), whose abstract gives exponent 5.2; it should not be conflated with the 2011 journal theorem.

3. Triantafyllos Xylouris, **“Über die Nullstellen der Dirichletschen L-Funktionen und die kleinste Primzahl in einer arithmetischen Progression”**, PhD dissertation, Rheinische Friedrich-Wilhelms-Universität Bonn; accepted 16 November 2011, published 23 November 2011. Repository: https://bonndoc.ulb.uni-bonn.de/xmlui/handle/20.500.11811/5074 . Repository abstract states that `L=5` is admissible.

---

## 9. Stress-test summary

- **Hidden averaging:** none in the core CRT proof or fixed-`Q` theorem.
- **Parity:** handled explicitly at `q=2`; even `N` is locally soluble with odd summands.
- **Uniformity:** the only serious limitation; fixed `Q` is easy, growing `Q_N` is not.
- **Sign:** no sign-sensitive estimate in the core argument; all local counts are positive.
- **Convergence:** only the optional infinite local-factor product needs convergence, and it follows from `sum 1/q^2`.
- **Finite exceptions:** `p<=N-2` removes complement 1; strict witnesses require `q<N-p`; fixed-`Q` theorem allows a finite threshold `B(Q)`.
- **Composite moduli / prime powers:** reduce to fixed prime divisors.
- **Equality trap:** explicitly refutes weak-cover arguments.

---

## 10. Final claim statuses and unresolved blocker

- **proved_lemma:** no finite local congruence obstruction exists for even binary Goldbach; exact CRT count above.
- **proved_lemma:** any fixed finite divisor set fails to cover all candidate prime summands for all sufficiently large even `N`.
- **proved_lemma:** arbitrary finite modular compositeness predicates reduce to finitely many fixed prime divisors.
- **literature:** Linnik/Xylouris least-prime bounds; published exponent 5 is available from Xylouris 2018.
- **finite_verified:** small searches in `search_modular.py` / `search_output.txt`.
- **refuted:** weak residue-cover arguments that forget the equality case `N-p=q`.
- **open:** obtain an escaping prime `p<N` when the forbidden-prime set grows to the natural `sqrt(N)` scale.
- **candidate_breakthrough:** none.

The unresolved blocker is exactly the global step: local admissibility survives every finite modulus, but proving that one admissible class contains a prime summand in the required finite interval when the modulus grows with `N` is essentially the binary Goldbach problem itself.
