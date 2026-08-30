# G18 TRACE — finite modular covering obstructions

Chronological research trace. Claim labels follow `00_RESEARCH_PROTOCOL.md`.

## 2026-08-28 — initialization

- Started new durable Local Shell session `s_00aa6c03c5c9bf3edb454608`, active run `r_151959404479ff86bcccf6eb`, Goal mode enabled.
- Bound LWS child `goldbach-g18-260828` to that session from the LWS repository.
- Read `00_RESEARCH_PROTOCOL.md` and `tasks/G18.md`.
- Scope decision: obey the explicit G18/user write restriction and write only under `outputs/G18/`; do **not** edit the shared `audit/ACTIVITY.jsonl` even though the generic protocol mentions it. This TRACE is the child-local chronological provenance record.
- Objective restated: formalize finite modular candidate covers for the set of prime summands `p`, determine whether finitely many congruence divisibility conditions can force `N-p` composite for every prime `p<N`, use CRT carefully, and test candidate formulations with modest reproducible searches.
- Safety checkpoint: no local Lean commands will be run; no push; computations will be small and diagnostic only.

## 2026-08-28 — exact formulation and first lemmas

### Candidate-cover definitions

Let `N >= 4` be even and let `P_N = {p prime : 2 <= p <= N-2}`. Let `Q` be a finite set of primes.

1. A **weak residue cover** is the condition that for every `p in P_N` there exists `q in Q` with `q | (N-p)`, equivalently `p ≡ N (mod q)`. This is *not* enough to prove compositeness because the case `N-p=q` is prime.
2. A **strict modular compositeness cover** is the condition that for every `p in P_N` there exists `q in Q` with `q | (N-p)` and `q < N-p`. Then every `N-p` is composite, so a strict cover at a particular `N` is a finite certificate that `N` is a Goldbach counterexample.
3. Conversely, if `N` were a Goldbach counterexample, every `N-p >= 2` would be composite; choosing one prime divisor `< N-p` for each `p` and taking their finite union produces a strict modular cover. Hence, with `Q` allowed to depend arbitrarily on `N`, existence of a finite strict cover is **equivalent** to Goldbach failure at that `N`; it is not an independent local mechanism.

### Reduction of arbitrary modular compositeness rules to fixed prime divisors

Consider a congruence class `x ≡ r (mod m)` used as a rule claiming all sufficiently large members are composite. If `gcd(r,m)=1`, Dirichlet's theorem gives infinitely many primes in that class, so the rule cannot universally certify compositeness. If `gcd(r,m)>1`, choose a prime `q | gcd(r,m)`; then every member is divisible by the fixed prime `q` (apart from the equality case `x=q`). Thus any finite family of genuine modular compositeness rules reduces to a finite set `Q` of fixed prime divisors. Applied to `x=N-p`, every such rule becomes `p ≡ N (mod q)`.

### CRT escape lemma (proved_lemma)

Let `Q` be finite and `M=prod_{q in Q} q`. For even `N`, define

`U_Q(N) = {a mod M : gcd(a,M)=1 and a != N (mod q) for every q in Q}`.

CRT makes the choices independent prime-by-prime. For `q=2`, evenness of `N` forces `N≡0 (mod 2)`, so the unique unit residue `a≡1` is automatically allowed. For odd `q`:
- if `q|N`, all `q-1` nonzero residues are allowed;
- if `q∤N`, exactly one nonzero residue, namely `N mod q`, is forbidden, leaving `q-2` choices.

Therefore

`|U_Q(N)| = prod_{q in Q, q>2, q|N} (q-1) * prod_{q in Q, q>2, q∤N} (q-2) > 0`.

So **no finite set of fixed primes produces a local congruence contradiction** for an even `N`: there is always at least one reduced residue class modulo `M` in which `p` avoids every divisibility condition `q | N-p`.

### What this does and does not prove

Dirichlet then supplies infinitely many primes in every `a in U_Q(N)`. This disproves a putative cover of *all primes* by the tied classes `p≡N (mod q)`. But for a fixed `N`, Dirichlet does not ensure an escaping prime `p<N`; the least such prime may be larger than `N`. That finite-range issue is the first genuine loophole.

For **fixed Q**, the loophole disappears asymptotically without any uniform-in-modulus estimate: only finitely many even residue classes `b mod M` occur. For each such `b`, choose one `a_b in U_Q(b)` and one prime `p_b ≡ a_b (mod M)` by Dirichlet. Let `B(Q)=max_b p_b`. Then every even `N>B(Q)` has `b=N mod M` and the corresponding fixed `p_b<N`, with no `q in Q` dividing `N-p_b`. Hence a single fixed finite set `Q` cannot strictly or weakly cover all prime candidates for all sufficiently large even `N`.

The remaining nontrivial loophole is an `N`-dependent family `Q_N` whose modulus `M_N=prod Q_N` grows with `N`. Qualitative Dirichlet is not uniform enough to guarantee the escaping prime lies below `N`.

## 2026-08-28 — literature lookup relevant to the growth loophole

- Triantafyllos Xylouris, **“On the least prime in an arithmetic progression and estimates for the zeros of Dirichlet L-functions”**, *Acta Arithmetica* 150 (2011), 65–91, DOI `10.4064/aa150-1-4`. Publisher metadata: https://www.impan.pl/en/publishing-house/journals-and-series/acta-arithmetica/all/150/1/83078/on-the-least-prime-in-an-arithmetic-progression-and-estimates-for-the-zeros-of-dirichlet-l-functions . Related arXiv record: `arXiv:0906.2749`, https://arxiv.org/abs/0906.2749 . The journal result is widely cited as permitting Linnik exponent `L=5`; the 2009 arXiv thesis version explicitly states `L=5.2` in its abstract, so these versions must not be conflated.
- Relevant imported theorem (literature): Linnik's theorem gives an absolute effective `C,L` such that the least prime in any reduced class `a mod M` is at most `C M^L`; Xylouris gives the record exponent `L=5` in the 2011 journal paper. No theorem number was confirmed from the publisher HTML metadata, so none is invented here.
- Consequence for G18 (conditional on that literature theorem, but otherwise rigorous): for an `N`-dependent finite cover set `Q_N`, CRT gives an escaping reduced class modulo `M_N`. Linnik gives an escaping prime `p << M_N^5`. Therefore any proposed modular cover with `C M_N^5 < N-2` is impossible. The only possible growth loophole must have `M_N` at least on the rough scale `N^{1/5}` (up to the unknown absolute constant) or exploit a sharper exceptional behavior of least primes. This is only a necessary condition on a hypothetical cover, not evidence one exists.

### Shared-note check

A keyword-only scan of the immutable initial source note found an earlier discussion of a “congruence obstruction” and Hardy–Littlewood local factors, but the local-shell console rendered that Chinese text mojibake. I did not rely on any unreadable wording or formulas from that scan; the CRT argument above was derived independently and is self-contained.

## 2026-08-28 — literature correction after opening primary sources

The earlier note above said “Xylouris gives the record exponent `L=5` in the 2011 journal paper.” That wording is **incorrect and is superseded here**.

Primary-source check:
- Xylouris, **“On the least prime in an arithmetic progression and estimates for the zeros of Dirichlet L-functions”**, *Acta Arithmetica* 150 (2011), 65–91, DOI `10.4064/aa150-1-4`. **Theorem 1.1** on p.66 states `P(a,q) <= C q^5.18`, with effectively computable `C`. Publisher PDF: https://www.impan.pl/shop/en/publication/transaction/download/product/83078 .
- Xylouris, **“Über die Nullstellen der Dirichletschen L-Funktionen und die kleinste Primzahl in einer arithmetischen Progression”**, Bonn PhD dissertation, accepted 16 Nov 2011, published 23 Nov 2011. The Bonn repository abstract states that `L=5` is admissible. Repository: https://bonndoc.ulb.uni-bonn.de/xmlui/handle/20.500.11811/5074 .
- Xylouris, **“Linniks Konstante ist kleiner als 5”**, *Chebyshevskii Sbornik* 19:3 (2018), 80–94, received 18 Jun 2018, accepted 10 Oct 2018, DOI `10.22405/2226-8383-2018-19-3-80-94`. The primary MathNet abstract states that `L=5` is admissible. URL: https://www.mathnet.ru/rus/cheb681 . This is the clean published primary source I will use for the quantitative corollary.

Therefore the safe quantitative statement for G18 is: there exists an effective absolute `C` such that an escaping prime occurs below `C M^5`. Consequently a hypothetical `N`-dependent cover with modulus `M_N` is impossible whenever `C M_N^5 <= N-2`. The rough necessary scale is `M_N >> N^(1/5)` up to the absolute constant. (The 2011 Acta paper alone would only yield exponent 5.18.)

## 2026-08-28 — reproducible small search

Saved `outputs/G18/search_modular.py` and re-ran it successfully. It performs only a sieve to 5000 and exhaustive residue checks modulo small primorials.

Results:
- For `Q={2,3,5,7}`, `M=210`, the exact CRT formula for `|U_Q(b)|` was verified for **all 105 even residues** `b mod 210`.
- The minimum escape-class count was `15`; the maximum was `48` (at `b=0`). Thus even this small covering set leaves many reduced residue classes, not merely one.
- For fixed sets of initial primes and even `N<=5000`, the last `N` with no actual prime `p<=N-2` escaping all divisors was tiny: `6` for `{2,3}`, `8` for `{2,3,5}`, `12` for `{2,3,5,7}`, `14` for `{2,3,5,7,11}`, and `18` for `{2,3,5,7,11,13}`. These are finite observations only, consistent with the fixed-Q theorem.
- For `Q={2,3,5,7}`, weak residue covers occurred at `N=4,6,8,10,12` up to 500, but **no strict cover** occurred up to 500.
- Equality trap at `N=10`: `p=3` is hit by `q=7` because `10-3=7`; `p=5` is hit by `q=5`; `p=7` is hit by `q=3`. These are prime complements, so the weak cover coexists with Goldbach representations and cannot certify compositeness.

No computation is used as evidence for the infinite conjecture; it only tests the definitions and the CRT count.

## 2026-08-28 — the natural growing cover and the real obstruction

A particularly important `N`-dependent choice is

`Q_N = {q prime : q <= sqrt(N)}`.

For every candidate `p<=N-2`, if `N-p` is composite then it has a prime divisor `q <= sqrt(N-p) <= sqrt(N)`, and in fact `q < N-p`. Therefore:

**proved_lemma:** `N` is a Goldbach counterexample **iff** `Q_N` is a strict modular compositeness cover of `P_N`.

This shows precisely why “finite for each N” is too weak: the canonical finite cover problem at scale `sqrt(N)` is just Goldbach restated. Its modulus is the primorial `M_N=prod_{q<=sqrt(N)} q`, which grows extremely rapidly, so Dirichlet/Linnik escape primes modulo `M_N` can lie far above `N` and give no Goldbach summand.

A small diagnostic calculation (not a proof) quantified this mismatch. For `z=sqrt(N)` and `Q={q<=z}`:
- `z=10`: `log10 M≈2.322`, minimum normalized local escape fraction `≈0.3125`.
- `z=100`: `log10 M≈36.363`, minimum fraction `≈0.15915`.
- `z=1000` (`N=10^6`): `log10 M≈415.292`, minimum fraction `≈0.10691`.

So the local allowed set remains a visibly positive fraction of reduced residue classes while the modulus already dwarfs the interval `[1,N]`. The failure is not local compatibility; it is locating a **prime representative below N** in an allowed class (or union of classes).

This is also the point at which the classical sieve parity barrier becomes relevant conceptually: sieving `N-p` by all primes through `sqrt(N-p)` would distinguish prime complements from composites and would solve the binary problem. The CRT argument itself does not cross that global prime-detection barrier.

## 2026-08-28 — local pair-count formulation and adversarial stress test

### Exact local solvability of the two-prime congruence (proved_lemma)

For a prime `q`, let

`nu_q(N) = #{a mod q : a != 0 mod q and N-a != 0 mod q}`.

These are exactly the residue classes in which both prospective summands are locally prime-like modulo `q`.

For even `N`:
- `q=2`: `nu_2(N)=1` (`a=1`, and `N-a=1 mod 2`);
- odd `q|N`: `nu_q(N)=q-1` because `N-a ≡ -a`, nonzero whenever `a` is nonzero;
- odd `q∤N`: `nu_q(N)=q-2`, because among the `q-1` nonzero `a`, exactly `a=N mod q` makes `N-a=0`.

Every factor is positive. Hence for any finite squarefree modulus `M` the CRT gives exactly `prod_{q|M} nu_q(N) > 0` locally admissible ordered residue pairs `(a,N-a) mod M` with both coordinates coprime to `M`. This is the pair version of the escape lemma and proves directly that **binary Goldbach has no finite local congruence obstruction for even N**.

Optional consistency check with the classical singular-series local factors: after normalizing against two independent reduced residues, the factor is
- `2` at `q=2`;
- `q/(q-1)` for odd `q|N`;
- `q(q-2)/(q-1)^2 = 1 - 1/(q-1)^2` for odd `q∤N`.
All are positive. The base infinite product over odd primes converges to a positive limit because `sum_q 1/(q-1)^2 < infinity` and `log(1-x)=-x+O(x^2)`. This is only a local-factor consistency check; no Hardy–Littlewood asymptotic is assumed.

### General finite modular predicates

A finite Boolean combination of congruence conditions depends only on `x mod M` for one finite lcm `M`. If such a predicate is claimed to force `x` composite for all sufficiently large `x` in every selected residue, no selected residue may be a unit modulo `M`, because Dirichlet gives infinitely many primes in each reduced residue class. Each selected nonunit residue has at least one fixed prime divisor of `M`. Collecting these finitely many primes reduces the whole scheme to the finite-prime-divisor model already treated. Prime powers or composite moduli add no new obstruction: `q^k | x` or `m|x` implies some prime `q|x`.

### Adversarial checks requested by protocol

- **Hidden averaging:** none in the CRT/counting lemmas. The fixed-Q asymptotic escape uses one Dirichlet prime per finitely many residue classes and takes a maximum; no average-to-pointwise step occurs.
- **Parity:** `q=2` is handled separately. For even `N`, the odd-prime candidate class `a=1 mod 2` is locally compatible with `N-a=1 mod 2`; there is no mod-2 obstruction. The special prime summand `p=2` is finite and irrelevant to the asymptotic escape proof.
- **Uniformity:** this is the central limitation. The fixed-Q theorem is not uniform when `Q=Q_N` grows. The 2018 Xylouris/Linnik input gives a uniform but very weak least-prime bound `p << M^5`, which is useless for the canonical primorial modulus through `sqrt(N)`.
- **Sign:** the elementary argument has no oscillatory or sign-sensitive estimate. Every local count is a positive integer. The optional infinite product has positive factors.
- **Convergence:** only the optional normalized local product requires convergence; it is secured by comparison with `sum 1/q^2`. No infinite product is used to infer Goldbach.
- **Finite exceptions / equality:** candidate primes are restricted to `p<=N-2`, so `N-p>=2`; the irrelevant case `N-p=1` is removed. A divisibility witness is a compositeness witness only when `q<N-p`; equality `q=N-p` is explicitly excluded. Dirichlet/Linnik escape primes lie in reduced classes and hence are not any `q in Q`.
- **Composite moduli / prime powers:** no loophole; they reduce to prime divisors.
- **N-dependent divisors:** genuine loophole. A counterexample would itself generate a finite strict cover, and `Q_N={q<=sqrt(N)}` is already universal enough to detect every composite complement. Ruling this out uniformly is essentially the original Goldbach problem, not a local CRT problem.

### Decision

Finite modular congruence obstructions in the usual local sense are ruled out. The nontrivial loophole is not a hidden local residue obstruction but the global finite-interval/primality problem when the sieving modulus grows with `N`. No candidate breakthrough proving Goldbach was found.

## 2026-08-28 — finite-edge correction to fixed-Q theorem

While auditing the synthesis I noticed that the first fixed-Q proof only wrote `p_b<N`, which permits the irrelevant edge case `p_b=N-1` and complement `1`. The theorem is strengthened by defining `B(Q)=1+max_b p_b`; then `N>B(Q)` implies `p_b<=N-2`, so the escape prime lies in the actual candidate set `P_N`. `RESULT.md` was corrected accordingly before hashing.

## 2026-08-28 — final checkpoint

- `RESULT.md` is frozen and saved.
- Final SHA-256 of `RESULT.md`: `19736beb76d3cd4bf1a75f32f9febf524b47c7b117d8e152ef11590654854382`.
- Reproducibility artifacts saved: `search_modular.py`, `search_output.txt`, `growth_probe.py`, `growth_probe_output.txt`.
- Unresolved blocker: when the forbidden-prime set grows with `N` to the natural scale `q<=sqrt(N)`, CRT still proves local admissibility but gives no prime representative `p<=N-2`; the canonical strict-cover test at that scale is equivalent to deciding Goldbach for that `N`. This is a global prime-distribution/sieve problem, not a finite local congruence obstruction.
- Durable Local Shell session: `s_00aa6c03c5c9bf3edb454608`; active run used for this work: `r_151959404479ff86bcccf6eb`; Goal plan reached its finalization step.
- No local Lean/`lake` command was run. No push was performed. No file outside `outputs/G18/` was edited by this child.
