# G19 RESULT — exact finite-verification architecture for binary Goldbach

## Status

- `[proved_lemma]` A segmented Eratosthenes sieve supplied with every base prime up to the square root of its upper endpoint gives an exact prime/composite classification on the segment; no probabilistic primality error is involved.
- `[proved_lemma]` Exact prime bits for a suitable `q=n-p` segment plus exhaustive coverage by a finite set of prime shifts `p` give an exact proof of Goldbach for every covered even integer in the block.
- `[finite_verified]` A simple reference implementation in `verify_goldbach_exact.py` was run only on modest ranges. It exactly verified every even `4 <= n <= 10^6` with a cutoff `p<=1000` and independently cross-checked the result against a separate full-range Eratosthenes implementation. The observed largest minimal witness on that range was 523.
- `[refuted]` “No witness below a small cutoff implies a Goldbach counterexample” is false. With cutoff 522, the modest test left exactly `503222` unresolved; raising the cutoff to 523 resolved it. Cutoff failure means only “unresolved at this cutoff.”
- `[literature]` The conservative literature-grade large finite benchmark remains Oliveira e Silva–Herzog–Pardi's verification through `4·10^18`, published in *Mathematics of Computation* 83 (2014).
- `[open]` This finite-verification architecture does **not** prove the infinite binary Goldbach conjecture. The missing bridge is an explicit rigorous theorem proving Goldbach for every even integer above some finite threshold. No such unconditional all-large theorem is currently available.

## 1. Exact acceptance model

The acceptance path must contain no probable-prime inference. A prime is accepted only because it is a survivor of an exact Eratosthenes sieve whose base-prime completeness is itself exact, or because an optional deterministic primality certificate is checked. Miller–Rabin/Baillie–PSW-style probable-prime tests may be used as disposable prefilters, but their positive result must never contribute to the proof state.

For a requested finite bound `B`, generate the authoritative base-prime set

`P_base = { primes r : r <= floor(sqrt(B)) }`.

This can be produced by an ordinary bit-packed sieve if memory permits or by a recursively segmented sieve. Completeness matters: a merely sampled or probable-prime base list is not acceptable.

### [proved_lemma] Segmented-sieve exactness

For an inclusive segment `[A,D]`, initialize all `x>=2` as potential primes. For every base prime `r <= floor(sqrt(D))`, mark

`max(r^2, ceil(A/r) r), max(...) + r, ... <= D`.

If a surviving `x` were composite, it would have a prime divisor `r <= sqrt(x) <= sqrt(D)` and so would have been marked. A true prime cannot be marked by a smaller prime divisor; beginning at `r^2` prevents marking `r` itself. Thus the survivors are exactly the primes in `[A,D]`.

Production implementations should avoid overflow in `r*r`, endpoint rounding, and offset arithmetic. For a 64-bit target domain, use checked arithmetic or `unsigned __int128` intermediates and specify inclusive/exclusive endpoints precisely.

## 2. Exact block verifier

Partition the target evens into disjoint blocks `[L,U]` of cache-friendly width `W`. Fix an initial witness cutoff `P` and list all primes `p<=P`.

Handle the unique even-prime boundary separately:

`4 = 2 + 2`.

For `n>4`, both primes in a Goldbach partition are odd. If a witness `p<=P` exists, then `q=n-p` lies in

`[max(2,L-P), U-3]`.

Exactly sieve that `q` interval. The simplest checker loops over each even `n` and each candidate prime `p`, testing the exact `q` bit. A faster production form, matching the idea of Oliveira e Silva–Herzog–Pardi Algorithm 1.4, loops over each prime `q` in the segment and marks the even positions

`q+p_1, q+p_2, ..., q+p_k`

for a short ordered list of small primes. In bitset language this is an OR of shifted exact prime bitsets.

### [proved_lemma] Coverage implication

If every even position of `[L,U]` is marked by some pair `(p,q)` with both entries certified prime and `p+q=n`, then Goldbach is proved on that entire finite block. This is a direct exhaustive finite implication; no averaging or heuristic step enters it.

### Cutoff escalation

If a block is not fully covered, do **not** record a counterexample. Increase `P` and replay only the failing block (or use another exact deterministic fallback). The process can use geometric expansion such as `P -> 2P` until coverage appears.

For a specific `n`, a genuine computational counterexample certificate would require exhausting every prime `p<=n/2` and showing every `n-p` composite. That is finite and exact but may be prohibitively expensive. Therefore the scalable pipeline is fast when witnesses stay small, but it does not assume they do.

The 2014 paper's Table 4 gives useful finite-range engineering context: among record-breaking minimal witnesses for `n<=4·10^18`, the final record shown is `p(n)=9781` at `n=3,325,581,707,333,960,528`. `[literature]` This is empirical finite data only and must never be extrapolated as a theorem beyond the checked range.

## 3. Sieve scaling strategy

A production implementation should use the following deterministic optimizations without changing the proof semantics.

1. Represent only candidates coprime to 30 (wheel `2·3·5`), while explicitly handling 2, 3, 5 and `n=4`.
2. Use cache-sized subsegments. For small base primes, maintain their next strike offset between adjacent segments.
3. Bucket large sieving primes by the future segment in which their next multiple occurs, rather than scanning every large base prime for every small segment. This is the central cache-efficiency idea behind Oliveira e Silva–Herzog–Pardi Algorithm 1.2.
4. For Goldbach coverage, process prime `q` values and mark `q+p_i` rather than running a fresh primality test for each `(n,p)` pair.
5. Parallelize only on disjoint target-even blocks. Each worker receives explicit block bounds, cutoff, `q`-segment overlap, base-prime digest, and deterministic parameters; there is no hidden shared mutable proof state.
6. On any uncovered block, enlarge its cutoff independently. Successful neighboring blocks need not be rerun unless an integrity check fails.

For `B≈4·10^18`, `sqrt(B)≈2·10^9`. An exact bit-packed odd base sieve at this scale is sizable but plausible on modern hardware. G19 deliberately did not launch such a computation.

## 4. Certificate architecture

There are two distinct notions of certificate and they should not be conflated.

### 4.1 Scalable replay/integrity certificate

For each run, emit a canonical run manifest containing at least:

- target bound `B`, block width `W`, wheel modulus, initial/escalated cutoff policy;
- source revision / immutable code digest, compiler and build flags;
- integer width and overflow policy, endianness, segment endpoint convention;
- base-prime limit, count, and SHA-256 digest;
- for every block: `[L,U]`, effective cutoff, exact `q` interval, prime-bitset digest, coverage or witness digest, prime counts and selected residue-class counts, unresolved count;
- independent checker identity and its matching block digest;
- a global SHA-256 or Merkle root over all canonical block records.

`[proved_lemma]` When an independent verifier regenerates the exact base primes, re-sieves every block, verifies every coverage relation, and obtains zero unresolved evens, the finite range has been exactly reverified.

`[open]` The hashes themselves are integrity anchors, not a mathematical proof. A tiny manifest cannot certify trillions of individual coverage statements unless the verifier replays computation or one adopts a separate proof-producing/succinct-verification system.

### 4.2 Standalone witness certificate

For smaller ranges one may store, for every even `n`, a witness `p` and prove both `p` and `n-p` prime. Pocklington-style recursive certificates provide a deterministic optional route for individual primes. This is conceptually self-contained but scales as `Theta(B)` witnesses and is not a realistic archive format at multi-exa bounds.

A useful hybrid is to rely on exact sieve replay for ordinary blocks and store explicit deterministic primality certificates only for exceptional/fallback numbers or externally imported prime data.

## 5. Hardware and implementation fault model

Exact number theory does not make physical hardware infallible. Oliveira e Silva–Herzog–Pardi §1.3 explicitly reports rare bad results attributed to hardware/memory faults and describes recomputation and independent aggregate checks.

For a new literature-grade bound, G19 recommends a stronger fail-closed policy:

- every block is checked by two genuinely independent implementations, preferably on different machines/architectures;
- compare exact prime-bitset/coverage digests, not merely a random sample;
- additionally compare prime counts and counts in fixed residue classes as orthogonal diagnostics;
- use ECC memory where available and end-to-end file hashes;
- any mismatch invalidates the block until it is recomputed and reconciled.

This does not constitute a metaphysical proof that hardware never failed, but it makes the computation reproducible and removes probabilistic primality error from the mathematical acceptance logic.

## 6. Modest local tests

All test artifacts are under `outputs/G19/`; no large computation was attempted.

- `[finite_verified]` `test_exact_1e6.json`: exact segmented verification through `1,000,000`, block size `100,000`, cutoff `1000`, plus independent full-range Eratosthenes cross-check. `499,999` even integers covered, zero unresolved, maximal minimal witness observed `523`.
- `[refuted]` `test_cutoff522_1e6.json`: cutoff `522` leaves exactly one unresolved even, `503222`.
- `[finite_verified]` `test_cutoff523_1e6.json`: raising the cutoff to `523` covers the entire range through `10^6`.
- `[finite_verified]` `test_boundary_200k.json`: `4..200000` with odd/non-round block width `9973`, cutoff `1000`, independent full-sieve cross-check; all `99,999` evens covered. This probes block-boundary/parity bookkeeping.
- `[finite_verified]` `test_n4.json`: regression test for `4=2+2` with a block containing only `n=4`.
- `[refuted]` `test_cutoff3.json`: cutoff 3 leaves 40,407 values unresolved below `100000`; this is a negative control showing why unresolved-at-cutoff cannot mean counterexample.

The reference script is intentionally simple Python and is not a performance implementation. Its purpose is to make acceptance semantics and edge cases reproducible.

## 7. How finite verification can combine with analytic bounds

The combination rule is simple and rigorous.

### [proved_lemma] Finite/analytic splice

Assume a theorem `T` proves, with fully explicit effective constants, that every even integer `n >= N0` has a Goldbach representation. If an exact finite verifier proves Goldbach for every even `4 <= n < N0`, then Goldbach follows for all even `n>=4`.

If `T` is conditional on an unproved hypothesis `H`, the combined conclusion is only `[conditional]` on `H`. If `T` contains an ineffective constant, the finite side cannot know where to stop.

### [open] Present binary-Goldbach blocker

Known “almost all” or exceptional-set estimates are insufficient for this splice: a bound such as “at most `O(x^theta)` exceptions up to `x`” with `theta<1` can still allow isolated exceptions above every finite verification limit. Chen-type theorems proving “prime + semiprime” for all sufficiently large evens also do not give two primes.

Thus, with current unconditional binary-Goldbach theory, finite verification can extend the verified range but cannot by itself close the infinite conjecture.

### [literature] Successful ternary analogue

H. A. Helfgott's **“The ternary Goldbach conjecture is true”** supplies the instructive pattern: an explicit all-large analytic result plus finite computation below the analytic threshold closes the ternary problem. The paper states the Main Theorem that every odd integer greater than 5 is a sum of three primes. Binary Goldbach lacks the corresponding all-large theorem.

### [literature / conditional context, current 2026]

Marco Cantarini, **“Averages of diagonal Elliott-Halberstam problem twisted by Möbius function with Sobolev and Hölder-Zygmund weights”**, arXiv:2607.09110v1 (July 2026), notes that suitable classical Elliott–Halberstam plus a Möbius-twisted Elliott–Halberstam conjecture would imply binary Goldbach, and studies conditional/average variants. This is evidence of the kind of distributional input still missing; it is not an explicit unconditional `N0` theorem suitable for the finite/analytic splice.

## 8. Literature provenance

1. `[literature]` Tomás Oliveira e Silva, Siegfried Herzog, Silvio Pardi, **“Empirical verification of the even Goldbach conjecture and computation of prime gaps up to 4·10^18”**, *Mathematics of Computation* 83 (2014), 2033–2060. Electronically published 2013-11-18. DOI: `10.1090/S0025-5718-2013-02787-1`. Primary PDF: `https://www.ams.org/journals/mcom/2014-83-288/S0025-5718-2013-02787-1/S0025-5718-2013-02787-1.pdf`. Relevant numbered items: Algorithms 1.1 and 1.2 (segmented/cache-efficient Eratosthenes), Algorithms 1.3 and 1.4 (minimal Goldbach partition computation), §1.3 (computational/error-detection measures), Table 4 (record `p(n)` values).
2. `[literature]` Jörg Richstein, **“Verifying the Goldbach conjecture up to 4·10^14”**, *Mathematics of Computation* 70 (2001), 1745–1749. Electronically published 2000-07-18. DOI: `10.1090/S0025-5718-00-01290-4`. Primary PDF: `https://www.ams.org/journals/mcom/2001-70-236/S0025-5718-00-01290-4/S0025-5718-00-01290-4.pdf`.
3. `[literature]` H. A. Helfgott, **“The ternary Goldbach conjecture is true”**, arXiv:`1312.7748` (submitted 2013-12-30; v2 2014-01-17), `https://arxiv.org/abs/1312.7748`. Relevant item: **Main Theorem**, every odd integer greater than 5 is the sum of three primes.
4. `[literature]` H. C. Pocklington, **“The determination of the prime or composite nature of large numbers by Fermat's theorem”**, *Proceedings of the Cambridge Philosophical Society* 18 (1914–1916), 29–30. Used only as provenance for the optional deterministic primality-certificate route.
5. `[literature]` Marco Cantarini, **“Averages of diagonal Elliott-Halberstam problem twisted by Möbius function with Sobolev and Hölder-Zygmund weights”**, arXiv:`2607.09110v1`, July 2026; DOI `10.48550/arXiv.2607.09110`; `https://arxiv.org/abs/2607.09110`. No theorem from this paper is used to assert binary Goldbach; only its stated conditional context is cited.

Recent web claims of finite verification beyond `4·10^18` were not promoted to the literature-grade baseline here because G19 did not find a comparably established primary/reproducible record during this bounded review.

## 9. Unresolved blockers

- `[open]` No unconditional explicit theorem currently gives Goldbach for **every** even integer above a finite threshold, so there is no analytic `N0` with which this finite verifier can close the infinite conjecture.
- `[open]` A compact, standalone, deterministic proof certificate for an exa-scale exhaustive coverage run is not supplied. The proposed scalable artifact is a replay/integrity certificate requiring exact independent recomputation.
- `[open]` Worst-case cutoff escalation can become expensive if a block contains an even integer whose least Goldbach witness is unexpectedly large. The protocol remains exact because it fails closed; scalability is empirical/engineering, not guaranteed by a proved global bound on the least witness.
- `[open]` A new record computation would need audited high-performance code, checked-overflow arithmetic, fully independent second implementation, durable block manifests, and complete double checking. None of that large-scale execution was attempted by G19.

## 10. Reproducible local commands

From the research workspace:

```text
python outputs\G19\verify_goldbach_exact.py --limit 1000000 --block-size 100000 --cutoff 1000 --cross-check --manifest outputs\G19\test_exact_1e6.json
python outputs\G19\verify_goldbach_exact.py --limit 200000 --block-size 9973 --cutoff 1000 --cross-check --manifest outputs\G19\test_boundary_200k.json
python outputs\G19\verify_goldbach_exact.py --limit 4 --block-size 2 --cutoff 3 --cross-check --manifest outputs\G19\test_n4.json
```

No local Lean command was run.

## Bottom line

`[proved_lemma]` The finite side can be made exact, deterministic, segmented, resumable, independently replayable, and free of probabilistic primality acceptance. The scalable core is “exact segmented prime generation + small-prime shifted coverage + fail-closed cutoff escalation + independent block replay.”

`[open]` This is an architecture for trustworthy finite verification, not a proof of Goldbach. Its natural role in a complete proof would be to discharge the finite interval below a future explicit analytic all-large threshold.
