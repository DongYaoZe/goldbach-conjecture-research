# G32 RESULT — independent disproof attempt / necessary properties of a hypothetical counterexample

Research child: `goldbach-g32-260828`  
Durable LSM session: `s_5d7c106167e7a936ea4cfb88`  
Active run at synthesis checkpoint: `r_e02c38cfb977bcf2716bdc66`  
Date: 2026-08-28

## 0. Bottom line

**[open] No disproof of binary Goldbach was found, and no candidate counterexample was found.**

The most useful output is instead a family of rigorous necessary properties for any hypothetical counterexample, especially a quantitative obstruction to congruence-covering constructions.

The strongest result obtained here is:

> **[proved_lemma + literature] Rough-complement cloud theorem.** Fix any `epsilon` with `0<epsilon<1/5`. For every sufficiently large even Goldbach counterexample `N`, there are at least
> 
> `N^(1/5-epsilon+o(1))`
> 
> distinct primes `p<N/2` such that `r=N-p` is composite but its least prime factor satisfies
> 
> `P^-(r) > (1/5-epsilon) log N`.
>
> Thus a sufficiently large counterexample cannot be explained by a covering system that assigns to every prime summand `p<N/2` a complementary divisor drawn only from primes `q <= (1/5-epsilon)log N`.

The exponent `1/5` comes from the `L=5` theorem stated in Genheng Zhao's 2026 arXiv v2 preprint; the general mechanism replaces it by `1/L` whenever a Linnik exponent `L` is available. The Zhao-dependent corollary is therefore explicitly literature-dependent rather than presented as independently re-proved or peer-reviewed here.

This is a genuine pointwise necessary property, but it is **not** close to a contradiction: composites with least prime factor merely logarithmic in `N` remain abundant. The missing information is exactly parity/prime detection among these rough complements.

---

## 1. Exact reflected-cover characterization

Let `N` be an even Goldbach counterexample.

### Claim 1.1

**[proved_lemma]** For every prime `p<N-1`, the complement `m=N-p>1` is composite, hence has a prime divisor

`q <= sqrt(m) < sqrt(N)`.

Consequently

`p ≡ N (mod q)`

for at least one prime `q<sqrt(N)`.

If `q|N`, then `p≡0 (mod q)`, and primality forces `p=q`. Hence, apart from the prime divisors of `N` themselves, the required covering primes satisfy `q∤N`.

Equivalently, with `P(z)=∏_{q<=z}q`, if a prime `p<N-1` satisfied

`gcd(N-p, P(sqrt(N)))=1`,

then `N-p` would have no prime factor at most its square root and therefore would itself be prime, contradicting that `N` is a counterexample.

This characterization is exact, but it merely repackages Goldbach as a reflected roughness problem; it does not cross the parity barrier.

---

## 2. Exact finite local density: why finite congruences do not obstruct Goldbach

For `z>=2`, put

`M_z = ∏_{q<=z} q`

and, for even `N`, define

`B_z(N) = #{a mod M_z : gcd(a(N-a),M_z)=1}`.

### Claim 2.1 — local count

**[proved_lemma]** Chinese remaindering gives

`B_z(N)
 = ∏_{3<=q<=z, q|N}(q-1)
   ∏_{3<=q<=z, q∤N}(q-2)`.

Proof: modulo `2`, exactly one residue is allowed because `N` is even. For an odd prime `q`, the forbidden residues are `a=0` and `a=N mod q`. If `q|N` these coincide, leaving `q-1` residues; otherwise they are distinct, leaving `q-2`. Multiplication over primes by CRT proves the formula.

In particular `B_z(N)>0` for every finite `z` and every even `N`. There is no finite local congruence obstruction.

### Claim 2.2 — exact truncated singular-series factor

Define

`C_{2,z} = ∏_{3<=q<=z} q(q-2)/(q-1)^2`.

Then

`[B_z(N)/M_z] / [phi(M_z)/M_z]^2
 = 2 C_{2,z} ∏_{3<=q<=z,q|N} (q-1)/(q-2)`.

**[proved_lemma]** This is algebraically identical to the usual truncated Goldbach singular-series local factor.

A useful sign consequence is immediate: making `N` divisible by an odd prime `q` multiplies the normalized local density by

`(q-1)/(q-2) > 1`.

So the naive idea “make `N` highly divisible by small primes so that Goldbach becomes locally difficult” goes in the wrong direction: such divisibility makes the Hardy–Littlewood local factor larger.

---

## 3. Quantitative obstruction to a finite congruence certificate

Let `Q` be a finite set of odd primes and set

`M = 2 ∏_{q in Q} q`.

For fixed even `N`, consider reduced residue classes `a mod M` satisfying

`a != N (mod q)` for every `q in Q`.

Their exact number is

`A_Q(N)
 = ∏_{q in Q,q|N}(q-1)
   ∏_{q in Q,q∤N}(q-2) > 0`.

Every prime `p≡a (mod M)` in one of these classes escapes every selected certificate, because no `q in Q` divides `N-p`.

### Claim 3.1 — Linnik escape

**[proved_lemma + literature]** Zhao, Theorem 1.4, gives Linnik exponent `5`: for every sufficiently large modulus `M` and every reduced residue class `a mod M`, there is a prime in that class no larger than `M^5`.

Therefore, if

`N > 2 M^5`,

then every one of the `A_Q(N)` allowed classes contains a distinct escaping prime

`p <= M^5 < N/2`.

Hence the selected set `Q` cannot certify all complements `N-p` composite by divisibility with one of its members.

A necessary condition for such a selected-`Q` certificate at a sufficiently large target is therefore roughly

`M >= (N/2)^(1/5)`.

This does **not** rule out a Goldbach counterexample: an escaping `N-p` can still be composite because of a prime factor outside `Q`.

### Claim 3.2 — composite covering moduli give no loophole

**[proved_lemma]** Allowing composite moduli or prime powers does not make this divisibility-cover approach more powerful. If `d|N-p` with `d>1`, then some prime `q|d` also divides `N-p`; if `q^k|N-p`, then already `q|N-p` certifies compositeness. Thus all such covering systems may be reduced losslessly to prime moduli.

Moreover, once `N` is fixed, the forbidden class modulo `q` is rigidly `N mod q`; it is not a freely chosen covering-system residue.

---

## 4. Main result: a polynomial-size cloud of rough composite complements

The previous finite-modulus observation can be made asymptotic and quantitative.

### Theorem 4.1 — Linnik-to-rough-cloud principle

**[proved_lemma]** Assume a Linnik-type theorem with exponent `L`: for every sufficiently large modulus `m` and every reduced class `a mod m`, there is a prime `p<=m^L`.

Fix `epsilon` with `0<epsilon<1/L`. If `N` is a sufficiently large even Goldbach counterexample, then there are at least

`N^(1/L-epsilon+o(1))`

distinct primes `p<N/2` for which `N-p` is composite and

`P^-(N-p) > (1/L-epsilon) log N`.

#### Proof

Set

`y=(1/L-epsilon)log N`,

and let

`M=∏_{q<=y}q`.

By the prime number theorem in the form `theta(y)=sum_{q<=y}log q = y+o(y)`,

`log M = y+o(y)`,

so

`M^L = N^(1-L epsilon+o(1)) = o(N)`.

Hence `M^L<N/2` for sufficiently large `N`.

Count the reduced classes `a mod M` that avoid `N mod q` for every odd prime `q<=y`. Their number is

`A(N,y)
 = ∏_{3<=q<=y,q|N}(q-1)
   ∏_{3<=q<=y,q∤N}(q-2)`.

By the assumed Linnik theorem, every such class contains a prime `p_a<=M^L<N/2`. Distinct classes give distinct primes. For every prime `q<=y`, one has `q∤N-p_a`; modulo `2` this is automatic because `N` is even and `p_a` is odd. Therefore

`P^-(N-p_a)>y`.

Since `N` is a Goldbach counterexample, `N-p_a` cannot be prime, so it is a composite `y`-rough number.

It remains to count the allowed classes. Uniformly in `N`,

`A(N,y) >= ∏_{3<=q<=y}(q-2)`.

Thus

`A(N,y)/M
 >= (1/2) ∏_{3<=q<=y}(1-2/q)`.

Using the exact factorization

`∏_{3<=q<=y}(1-2/q)
 = C_{2,y} [∏_{3<=q<=y}(1-1/q)]^2`

and Mertens' product theorem,

`A(N,y)/M >= c/(log y)^2`

for some fixed `c>0` and all sufficiently large `y` (indeed the asymptotic constant is `2 C_2 e^(-2 gamma)`). Since `M=exp(y+o(y))=N^(1/L-epsilon+o(1))`,

`A(N,y) >= N^(1/L-epsilon+o(1))`.

This proves the claim. QED.

### Corollary 4.2 — using Zhao v2 as the literature input

**[literature + proved_lemma]** Taking Zhao v2, Theorem 1.4, as the stated primary-preprint literature input supplies `L=5`. Hence, for every fixed `0<epsilon<1/5`, any sufficiently large even Goldbach counterexample must possess at least

`N^(1/5-epsilon+o(1))`

distinct primes `p<N/2` whose complements are composite and satisfy

`P^-(N-p) > (1/5-epsilon)log N`.

This is the strongest rigorous necessary property obtained in G32.

### Why this still does not prove Goldbach

**[open]** Logarithmically rough composites are not rare enough to force a contradiction. The theorem produces many complements on which all *small-prime* divisibility explanations have failed, but it supplies no parity-sensitive mechanism distinguishing a prime from a product of two or more larger primes.

That is precisely the sieve-parity obstruction in a different form.

---

## 5. Necessary structure of a least counterexample

Suppose now that `N` is the *least* even Goldbach counterexample.

### Claim 5.1 — translation shadow

**[proved_lemma]** Let `h` be even with `2<=h<=N-4`. Since `N-h` is a smaller even number, it has at least one Goldbach representation. More strongly, for every representation

`N-h = p+q`,

both `p+h` and `q+h` must be composite.

Indeed, if `p+h` were prime then

`N=(p+h)+q`

would be a Goldbach representation of `N`; similarly for `q+h`.

Thus a least counterexample must cast a simultaneous compositeness shadow over every translated Goldbach representation of every smaller even target.

### Claim 5.2 — the shift-6 bridge has no local obstruction

**[proved_lemma]** For fixed even `N`, consider

`L1(t)=t`, `L2(t)=t+6`, `L3(t)=N-6-t`.

These three linear forms are locally admissible for every even `N`:

- modulo `2`, the odd class avoids all three zeros;
- modulo `3`, `L1` and `L2` have the same zero and `L3` contributes at most one additional zero, so not all three residues are forbidden;
- modulo every prime `ell>=5`, at most three residues are forbidden, fewer than `ell`.

Thus there is no local congruence reason preventing all three forms from being prime simultaneously. If such a triple existed, then

`N=(t+6)+(N-6-t)`

would be a Goldbach representation.

**[open]** Proving such a prime triple for every sufficiently large `N` is much stronger than known unconditional technology; it would in particular involve fixed gap-6 prime pairs. This is not a hidden proof of Goldbach.

**[heuristic]** Hardy–Littlewood prime-tuple heuristics predict a positive singular series and roughly `N/(log N)^3` such bridges, so a least counterexample would again require an enormous pointwise collapse to zero despite local admissibility.

---

## 6. Computational attempts and their failures

All computations were modest and are evidence only.

### 6.1 Greedy finite covering

Files: `experiment_covering.py`, `experiment_covering.txt`.

**[finite_verified]** For the 5,132 odd primes at most `50,000`, greedily choosing one residue class per odd prime modulus left the following uncovered fractions:

- moduli through `7`: `30.77%` uncovered;
- through `13`: `25.10%`;
- through `29`: `19.88%`;
- through `53`: `16.23%`;
- through `97`: `13.27%`.

The CRT modulus simultaneously grew from `3` digits to `37` digits, and `M^5` from `12` digits to `182` digits.

The script also brute-force checked Claim 2.1 for sample even targets with `z=7,13`; every check matched.

### 6.2 Actual greedy CRT targets

Files: `experiment_construct.py`, `experiment_construct.txt`.

**[finite_verified]** The least CRT representatives for greedy constraints still had immediate deterministic-64-bit Goldbach witnesses:

- `68 = 7 + 61`;
- `5948 = 67 + 5881`;
- `4813784918 = 181 + 4813784737`.

In each case the smaller witness prime escaped every selected forbidden residue class.

### 6.3 Adaptive witness-killing “hydra”

Files: `experiment_hydra.py`, `experiment_hydra.txt`.

At each stage a current witness `N=p+r` was killed by adjoining a fresh prime `q` and imposing `N≡p (mod q)`, so that the old complement at the new target became divisible by `q`.

**[finite_verified / refuted specific route]** New witnesses reappeared at every tested stage. The sequence reached

`3659842180042844528 = 199 + 3659842180042844329`

after twelve witness-killing extensions. Killing that representation with `q=59` moved the next CRT target to

`1600528607562355036298 > 2^64`,

where the deliberately 64-bit experiment stopped.

This refutes only the tested naive one-witness-at-a-time strategy as a practical construction; it does **not** prove that every adaptive congruence scheme fails.

Primality checks for complements below `2^64` used the standard deterministic Miller–Rabin base set

`{2, 325, 9375, 28178, 450775, 9780504, 1795265022}`.

No finite search result is used as an infinite proof.

---

## 7. Hardy–Littlewood consistency check

Bhowmik–Grimmelt record the standard binary Goldbach prediction

`r_2'(N) ~ S(N) N/(log N)^2`

for even `N`, with

`S(N)=2 C_2 ∏_{q|N,q>2}(q-1)/(q-2)`.

### Observation 7.1

**[heuristic]** Since every factor `(q-1)/(q-2)>1`, the smallest local-factor prediction is obtained when `N` has no odd prime divisors contributing extra factors. At `N=4*10^18`, the baseline value

`2 C_2 N/(log N)^2`

is already about

`2.8786 * 10^15`

ordered representations.

Thus a hypothetical counterexample above the classical verified frontier would require a pointwise collapse from an immense positive Hardy–Littlewood mean to exactly zero. A Poisson-style probability `exp(-mu)` would make this fantastically unlikely, but that probabilistic interpretation is **[heuristic]**, not a theorem.

Zhao's exceptional-set theorem `E(X)=O(X^(7/10))` likewise says counterexamples, if any, form a sparse set in cardinality; it does not prove that the set is empty.

---

## 8. Primary literature used

### 8.1 Current Goldbach exceptional-set / singular-series reference

**[literature]** Gautami Bhowmik and Lasse Grimmelt, *The exceptional set of the Goldbach problem*, arXiv:2607.27282v2, revised 13 August 2026, to appear in *Analysis Mathematica*.  
URL: https://arxiv.org/abs/2607.27282v2  
arXiv DOI: 10.48550/arXiv.2607.27282.  
Relevant location: Section 2; equation (2.10) for the singular series and Conjecture 2.1 for the Hardy–Littlewood binary Goldbach asymptotic.

### 8.2 Linnik exponent and exceptional-set exponent

**[literature]** Genheng Zhao, *The exceptional set of Goldbach problem and Linnik's constant*, arXiv:2511.05631v2, revised 23 January 2026 (primary preprint; not promoted here to peer-reviewed consensus).  
URL: https://arxiv.org/abs/2511.05631v2  
arXiv DOI: 10.48550/arXiv.2511.05631.  
Relevant results:

- Theorem 1.1: `E(X)=O(X^(7/10))`, with ineffective implied constant;
- Theorem 1.4: Linnik exponent `5` in the form needed above: for sufficiently large modulus `q`, every reduced residue class has a prime by `X=q^theta` for fixed `theta>=5`.

### 8.3 Original Hardy–Littlewood source

**[literature]** G. H. Hardy and J. E. Littlewood, *Some problems of 'Partitio numerorum'; III: On the expression of a number as a sum of primes*, *Acta Mathematica* 44 (1923), 1–70.  
DOI: 10.1007/BF02403921.

### 8.4 Peer-reviewed computational frontier used only as context

**[literature]** Tomás Oliveira e Silva, Siegfried Herzog, Silvio Pardi, *Empirical verification of the even Goldbach conjecture and computation of prime gaps up to 4·10^18*, *Mathematics of Computation* 83 (2014), 2033–2060; electronically published 18 November 2013.  
DOI: 10.1090/S0025-5718-2013-02787-1.  
The abstract states exhaustive verification of the even Goldbach conjecture through `4*10^18` and reports close empirical agreement with Hardy–Littlewood prime-tuple predictions.

A 2026 web project claiming a modest extension beyond `4*10^18` was noted in `TRACE.md` but deliberately not promoted here to the same evidentiary status as the peer-reviewed computation.

---

## 9. Adversarial stress test

### Hidden averaging

**Passed for the proved lemmas.** Claims 1–5 are pointwise statements about a fixed target `N`. Zhao's Linnik theorem is invoked per reduced residue class, not via an exceptional-set average. The Hardy–Littlewood and Zhao exceptional-set discussions are separately labeled `heuristic` / `literature` and are not used to infer pointwise Goldbach.

### Parity

**Unresolved blocker.** The rough-complement cloud only proves that many complements evade small prime divisors. It cannot distinguish a prime from a product of larger primes. No step claims otherwise.

### Uniformity

**Qualified.** The Linnik-to-rough-cloud theorem is asymptotic for each fixed `epsilon>0` and applies only once Zhao's sufficiently-large-modulus threshold and the PNT/Mertens asymptotics are valid. No effective finite cutoff was derived here.

### Sign

**No hidden favorable sign assumption.** The local-density formulas are exact positive counts. The positive Hardy–Littlewood main term is used only heuristically.

### Convergence

**No problematic infinite rearrangement is used.** The exact arguments use finite primorial products. Passage to `C_2` and Mertens products occurs only in a standard asymptotic lower bound; the finite formula itself is independent of the limiting product.

### Finite exceptions

**Unresolved in the new theorem, and not confused with proof.** The rough-cloud result is only for sufficiently large `N`. The saved experiments are finite falsification/stress tests. The 2014 verification to `4*10^18` is imported literature, not re-run here, and does not by itself prove the infinite conjecture.

### Computational primality / reproducibility

**Finite-only and reproducible.** Scripts and outputs are saved in this directory. The hydra/CRT tests remain below `2^64` while deterministic Miller–Rabin claims are made; the experiment stops after the next target exceeds that range. No integer is claimed to be a Goldbach counterexample.

### Prime powers / composite moduli

**Handled.** Any divisibility certificate by a composite or prime-power modulus reduces to one by a prime divisor, so the prime-modulus covering analysis is lossless for this construction class.

---

## 10. Unresolved blockers and research value

1. **[open] Parity after roughness.** The central theorem creates many logarithmically rough composite complements under the counterexample hypothesis, but gives no way to force one to be prime.
2. **[open] Target-dependent deep covering.** A hypothetical congruence construction could use covering primes much larger than `(1/5-epsilon)log N`; the Linnik argument does not exclude such a hierarchy.
3. **[open] Adaptive self-consistency.** Finite witness-killing always has a CRT solution, but the target grows with the modulus and new prime representations appear. No invariant was found that makes this iteration terminate in a counterexample.
4. **[open] Least-counterexample translation shadow.** The shadow is a strong structural requirement, but current technology cannot guarantee a shift-6 prime bridge pointwise for every target.
5. **[open] Hardy–Littlewood pointwise error.** The huge positive predicted main term is compelling evidence but no known uniform error estimate excludes a structured exceptional target.

The main reusable contribution for the parent synthesis is the **Linnik-to-rough-cloud principle**: any improvement in the least-prime-in-progressions exponent `L` mechanically strengthens the counterexample constraint from the threshold `1/5` to `1/L`, while also showing exactly why that information alone still cannot cross parity.

---

## 11. Claim ledger

- **[proved_lemma]** Exact reflected prime-cover necessity for any counterexample.
- **[proved_lemma]** Exact finite local pair-density formula and truncated singular-series identity.
- **[proved_lemma + literature]** Finite selected-modulus Linnik escape obstruction.
- **[proved_lemma + literature]** Rough-complement cloud theorem; exponent `1/5` follows when Zhao v2's stated Linnik exponent `5` is used as the literature input.
- **[proved_lemma]** Composite/prime-power covering moduli reduce to prime moduli.
- **[proved_lemma]** Translation shadow for a least counterexample.
- **[proved_lemma]** Local admissibility of the shift-6 three-linear-form bridge.
- **[finite_verified]** Greedy covering, CRT target, and iterative hydra experiments.
- **[refuted]** The tested naive static/greedy and one-witness-at-a-time CRT constructions as routes to an explicit counterexample; this label does not extend to all conceivable adaptive covering constructions.
- **[heuristic]** Hardy–Littlewood predicts enormous positive representation counts and positive prime-triple bridge counts.
- **[open]** Binary Goldbach itself; no proof or disproof is claimed.
- **[candidate_breakthrough]** None.

## 12. LSM / Goal status at synthesis checkpoint

Durable session `s_5d7c106167e7a936ea4cfb88` is active and bound to LWS child `goldbach-g32-260828`. Goal mode is active. Research, computation, and literature steps are complete; only final integrity hashing / LWS completion bookkeeping remains after this file is frozen.

No local Lean compilation was run. Within the Goldbach research workspace, no files outside `outputs/G32/` were modified by this child; the separately required LWS session-binding/completion metadata lives in the LWS infrastructure repo. Nothing was pushed.

