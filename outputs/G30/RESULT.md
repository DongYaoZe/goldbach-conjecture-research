# G30 RESULT — adversarial audit of `session001-chat01-Goldbach conjecture.md`

## Executive verdict

**Overall status: `open`.** The source note does **not** prove or disprove the binary Goldbach conjecture. It contains several correct structural observations and one genuinely useful Fourier sufficient-condition idea, but that idea needs repairs before it is a rigorous statement. Two concrete mathematical errors occur in the sieve section, and the comparison with the 2026 Grimmelt–Teräväinen theorem omits essential terms/hypotheses.

The strongest salvageable statement is a **`proved_lemma`**: a uniform square-root-scale Fourier approximation to a nonnegative rough-number model, together with a uniform positive lower bound for that model's localized binary convolution, forces Goldbach for all sufficiently large even integers. It does **not** by itself settle the finite range.

## Line-by-line substantive audit

| Source lines | Status | Audit conclusion |
|---|---|---|
| 1 | `literature` | Correct: binary Goldbach remains open. Bhowmik–Grimmelt v2 (13 Aug 2026) explicitly says it remains unanswered and cites verification through `4·10^18`. |
| 17–47 | `literature` | Correct Hardy–Littlewood weighted prediction and singular series. For even `N`, `S(N)=2C_2∏_{p|N,p>2}(p-1)/(p-2)`, hence `S(N)>=2C_2>0`. |
| 50–54 | `heuristic` | Correct only as a local-density statement. Positive local factors rule out a fixed local congruence obstruction; they do not prove that every conceivable global congruence construction is impossible. |
| 60–104 | `proved_lemma` | Correct: if an element `a=N-p` with `a<N` survives sieving by every prime `q<=sqrt(N)`, then `a` is prime. Thus `S(A_N,sqrt N)>0` implies a Goldbach representation. |
| 106–132 | `refuted` | The displayed heuristic product is literally wrong as written: it includes `q=2`, for which `1-1/(q-1)=0`. Primes `q|N` also require separate local treatment. The intended corrected product over odd `q∤N` has order `N/log^2 N` after the proper local factors are restored. |
| 138–164 | `literature` | Broadly correct: Bombieri–Vinogradov gives level `D=N^{1/2-o(1)}` and the one-dimensional linear-sieve lower function vanishes for `s=log D/log z<=2`. |
| 174–202 | `refuted` | Hard error: sieving only to `z=N^{1/4-ε}` does **not** force a survivor to be `P_2`; it can have 3 or 4 large prime factors. Concrete counterexample to the sublemma: `N=872060`, `p=127`, `N-p=871933=89·97·101`, `ε=0.01`; all three factors exceed `N^0.24≈26.65`, yet the survivor is `P_3`. |
| 202 / ref. [3] | `refuted` | The cited ScienceDirect square-free-number paper is not Chen's theorem. The correct classical source is Jing-Run Chen, Scientia Sinica 16 (1973), 157–176. Chen's `1+2` result needs substantially more than the elementary cutoff argument. |
| 204–208 | `heuristic` | The parity-problem diagnosis is standard and directionally correct, but “almost certainly cannot” is a methodological judgment, not a theorem excluding every refinement. |
| 214–228 | `proved_lemma` | Exact Fourier identity by orthogonality: `r_2(N)=∫_0^1 S_N(α)^2e(-Nα)dα`. |
| 230–250 | `literature` + `heuristic` | Classical major arcs do yield a positive `S(N)N` main term with a small uniform error. Therefore a counterexample forces the remaining terms to cancel it. Calling that an “extreme event” is heuristic rhetoric. |
| 252–258 | `literature` | The `0.72` exponent is Pintz's 2018 theorem (`E(X)<X^0.72` for sufficiently large `X`), not a new exponent proved by Bhowmik–Grimmelt. Bhowmik–Grimmelt survey it and add a new fully explicit major-arc formula. |
| 274–296 | `literature` | The Cramér model and a power-saving Fourier approximation are real current results, but the simplified theorem has an auxiliary arithmetic error `E`. Full Theorem 7.9 also changes the main model in the exceptional-zero case. |
| 277–281 | `open` (notation defect) | The product/indicator scope is ambiguous in the note. Intended: `r_P(n)=W(P)·1_{(n,∏_{p<P}p)=1}` with `W(P)=∏_{p<P}(1-1/p)^(-1)`. |
| 302 | `open` | “central interval `I`” is not defined. A clean repair for target even `M` is `I_M=(M/3,2M/3]`, so both summands lie on the same dyadic-scale support. |
| 305–346 | `proved_lemma` | Once the supports are fixed, the convolution identity and norm bound are correct: Fourier inversion, `L∞×L1`, Cauchy–Schwarz and Parseval give the stated coefficient estimate. |
| 350–358 | `literature` / `proved_lemma` | `||Λ||_2=O(sqrt(N log N))` is correct. In the intended rough-model range, `||r_P||_2=O(sqrt(N log N))` is also correct, but it needs a mean-value/sieve argument and a parameter restriction. |
| 360–365 | `proved_lemma` | If `||fhat||∞=o(sqrt(N/log N))`, multiplying by the `O(sqrt(N log N))` norm gives an `o(N)` convolution error. This exponent arithmetic is correct. |
| 368–379 | `open` / `refuted` as stated | The bare assertion `(r_P*r_P)(N)~S(N)N` for power-sized `P` is not established by “basic sieve” as written. For fixed `P=N^δ`, fundamental-lemma accuracy depends on `1/δ`; a relative `1+o(1)` asymptotic is not automatic as `N→∞`. The argument needs only a uniform lower bound `>=cN`, which should be stated/proved separately. |
| 381–403 | `conditional` | With the model lower bound added, the Fourier argument proves Goldbach for **all sufficiently large** even integers. The source's wording “Goldbach follows” suppresses the finite-exception/effectivity step. |
| 389 | `proved_lemma` | Correct: contributions involving a proper prime power are `O(sqrt(N)log^2N)=o(N)`, so they can be removed from an `Ω(N)` positive weighted convolution. |
| 411–444 | `proved_lemma` arithmetic, `refuted` comparison | `R^{40}<=P<=N^{1/5}` implies `R<=N^{1/200}` and residual scale `N^{599/600}`; the exponent gap to `N^{1/2}/sqrt(log N)` is about `0.4983`. But the published theorem controls `Λ-r_P-E`, not `Λ-r_P`, so it is not directly the same `f` used in condition (A). |
| 447–449 | `literature` | Correct in spirit but underspecified: Grimmelt–Teräväinen's Theorem 1.1 is a power-saving exceptional-set theorem for sums of **two Chen primes** in the admissible class `m≡4 mod 6`, not an exceptional-set theorem for ordinary prime+prime Goldbach. |
| 457–463 | `literature` | Correct: Helfgott proved every odd integer `>5` is a sum of three primes using the circle method, large sieve and exponential sums. |
| 465–485 | `heuristic` | The “extra factor `S(α)` gives averaging room” explanation is good intuition and can be schematically reflected by `∫_minor|S|^3 <= sup_minor|S| ∫|S|^2`; it is not an impossibility theorem for the binary problem. |
| 491–515 | `literature` | Correct modulo ordered/unordered normalization: Hardy–Littlewood predicts order `S(N)N/log^2N`, and peer-reviewed computation verifies Goldbach through `4·10^18`. |
| 520–528 | `heuristic` | The probabilistic intuition is explicitly non-proof and should remain so. |
| 536–539 | `open` | Frequency localization / weighted `L^2` as a way to beat the crude `||fhat||∞||ghat||1` loss is a legitimate research direction, but no such pointwise estimate is established here. Any averaging in target `N` must not be mistaken for a pointwise theorem. |
| 541–543 | `literature` with wording correction | Pintz/Bhowmik–Grimmelt show the **generalized singular-series coefficient** is small unless the relevant conductors divide a bounded multiple of the target `N` and the product character has small conductor. The note overstates this as a restriction on existence of “dangerous zeros” themselves. |
| 545–546 | `literature` + `heuristic` | Helfgott–Radziwiłł prove substantial Liouville correlation results that genuinely address parity phenomena, but not the uniform shifted-prime parity control binary Goldbach would need. |
| 548 | `open` | Correct final disclaimer: no proof was obtained. After this audit the rough-model route is still a research direction, not a candidate proof. |
| 550–554 | `literature` audit | [1], [4], [5] are appropriate primary arXiv sources after removing tracking parameters; [2] is secondary and unnecessary; [3] is the wrong source for Chen's theorem. |

## Corrected Fourier/Cramér sufficient condition

### Lemma

**Status: `proved_lemma`.** Let `M` run through sufficiently large even integers and put

`I_M=(M/3,2M/3]`,

`A_M(n)=Λ(n)1_{I_M}(n)`, `B_M(n)=r_{P(M)}(n)1_{I_M}(n)`, and `F_M=A_M-B_M`.

Assume, uniformly in even `M`, that

1. **Fourier closeness**
   `||Fhat_M||∞ = o(sqrt(M/log M))`;
2. **second moments**
   `||A_M||_2+||B_M||_2 = O(sqrt(M log M))`;
3. **positive model convolution**
   `(B_M*B_M)(M) >= cM` for some fixed `c>0`.

Then every sufficiently large even `M` is the sum of two primes.

### Proof

Since `A_M=B_M+F_M`,

`A_M*A_M-B_M*B_M=F_M*A_M+B_M*F_M`.

For a fixed coefficient at `M`, Fourier inversion gives

`|(F_M*A_M)(M)| <= ||Fhat_M||∞ ||Ahat_M||_1 <= ||Fhat_M||∞||A_M||_2`,

and identically for `B_M*F_M`. Thus assumptions 1–2 give

`|(A_M*A_M)(M)-(B_M*B_M)(M)|=o(M)`.

By assumption 3,

`(A_M*A_M)(M)>=cM-o(M)>0`.

This weighted convolution may include proper prime powers. The number of proper prime powers `<=M` is `O(sqrt M)`, and each relevant pair has von Mangoldt weight `O(log^2M)`, so their total contribution is `O(sqrt M log^2M)=o(M)`. Hence a positive `Ω(M)` contribution remains from genuine prime-prime pairs. ∎

### What this does and does not prove

- **`proved_lemma`:** the implication above is rigorous and has no hidden sign or Fourier-convergence problem.
- **`open`:** the source note did not prove hypothesis 3 in the exact parameter regime it invoked.
- **`open`:** current Fourier technology is nowhere near hypothesis 1 pointwise for primes, and the published 2026 theorem also has `E` / exceptional-zero complications.
- **`conditional`:** even if hypotheses 1–3 were proved asymptotically, they initially yield only “all sufficiently large even integers.” Full Goldbach additionally needs an effective threshold and a finite verification below it.

## Current Grimmelt–Teräväinen theorem versus the proposed condition

**Status: `literature`.** In Grimmelt–Teräväinen, *The Exceptional Set in Goldbach's Problem with two Chen Primes*, arXiv:2508.16400v2, Theorem 1.2 assumes

`exp((log N)^{1/2}) <= R^{40} <= P <= N^{1/5}`

and, in the no-exceptional-zero case, produces an arithmetic function `E` such that

`sup_α |Σ_{N/2<n<=N}(Λ(n)-r_P(n)-E(n))e(αn)| << N R^{-1/3}`.

The full Theorem 7.9, equation (7.21), states the same residual bound for `Λ*`; if an exceptional zero exists, equation (7.23) replaces the main model by a character-corrected `r_P(1-n^{β-1}χ(n))` and includes conductor losses. The paper notes that under GRH the `E` term can be omitted, but the residual exponent remains far above the square-root target.

From `R^{40}<=P<=N^{1/5}`, the best exponent obtainable from that simplified residual estimate is

`N R^{-1/3} >= N^{599/600}`

in the sense that maximizing allowed `R` makes the upper-bound scale `N^{599/600}`. The repaired pointwise lemma wants `o(N^{1/2}/sqrt(log N))`. The exponent gap is

`599/600-1/2=299/600≈0.4983`.

So the source note's numerical exponent comparison is sound, but its identification of the current theorem with a bound for `Λ-r_P` is not.

## Rough-model convolution issue

**Status: `open`.** The normalized rough model is nonnegative and incorporates the correct local obstructions, but one must distinguish two statements:

- a **uniform positive lower bound** `(B_M*B_M)(M)>=cM`, which is all the sufficient-condition lemma needs;
- the stronger asymptotic `(B_M*B_M)(M)~S(M)M`.

For power-sized `P=M^δ` with fixed `δ`, the ratio `log M/log P=1/δ` is fixed. Fundamental-lemma errors are controlled by this ratio, so a `1+o(1)` asymptotic does not follow merely from sending `M→∞` with fixed `δ`. Grimmelt–Teräväinen themselves formulate high-precision rough-sieve replacements with accuracy depending on the separation of sifting level and sifting range; e.g. their Proposition 6.3 has explicit errors of fundamental-lemma type. Thus lines 368–373 of the source are missing a real theorem/hypothesis.

This does **not** kill the general sufficient-condition strategy: the model requirement can be weakened to positivity and attacked separately by a suitable lower-bound sieve when the parameter hierarchy permits it. But that step must be written down rather than assumed.

## Required adversarial stress tests

- **Averaging — `open`:** a mean-square or “all but `O(N^{1-δ})` targets” Fourier/convolution estimate is not enough. The repaired condition must be uniform in every even target. This is the exact gap between exceptional-set theorems and Goldbach.
- **Parity — `open`:** the logical Fourier lemma avoids direct use of a parity-blind combinatorial lower sieve, but proving its Fourier hypothesis for primes can encode the same deep parity/correlation difficulty. No parity barrier has been bypassed by the note.
- **Uniformity — `open`:** the little-`o`, norm bounds, model parameters and positive constant must be uniform over even `M`; target-dependent asymptotics are insufficient.
- **Sign — `proved_lemma` for repaired model, `open` for current theorem:** the repaired `r_P` model is nonnegative and the Fourier error is bounded absolutely. The current theorem's `E` term cannot be dropped by sign, and the exceptional-zero correction must be incorporated explicitly.
- **Convergence — `proved_lemma`:** all Fourier sums in the repaired lemma have finite support. The Hardy–Littlewood singular-series product has the usual convergent correction factors and is uniformly positive for even targets. No hidden divergent interchange is needed in the lemma.
- **Finite exceptions — `open`:** an asymptotic little-`o` condition supplies no effective `M_0`. Verification to `4·10^18` closes the finite part only if the analytic threshold lies below that bound or the remaining finite interval is separately verified.

## Most important corrections to carry into later research

1. Do not reuse the product in lines 125–129 without removing `q=2` and treating `q|N` correctly.
2. Do not infer `P_2` from survival past `N^{1/4-ε}`. Chen's theorem is not that elementary sieve statement.
3. When invoking Grimmelt–Teräväinen, retain the `E` term and the exceptional-zero alternative from Theorem 7.9; do not silently replace their theorem by `||Λ-r_P||^_∞ << NR^{-1/3}`.
4. State the Cramér sufficient condition with a concrete symmetric support, uniformity in the target, and a separate positive model-convolution hypothesis.
5. Distinguish “all sufficiently large” from the full conjecture and explicitly close any finite range.

## Primary literature and exact provenance

1. **Gautami Bhowmik, Lasse Grimmelt**, *The exceptional set of the Goldbach problem*, arXiv:2607.27282v2, submitted 29 Jul 2026, revised **13 Aug 2026**, to appear in *Analysis Mathematica*. URL: https://arxiv.org/abs/2607.27282v2 . arXiv DOI: **10.48550/arXiv.2607.27282**. Relevant: Introduction; §2.1, equation (2.10) and Conjecture 2.1; §6.2 equations (6.5)–(6.7) and Theorem 6.3; §7, especially Proposition 7.5 for the new fully explicit smoothed formula.
2. **Lasse Grimmelt, Joni Teräväinen**, *The Exceptional Set in Goldbach's Problem with two Chen Primes*, arXiv:2508.16400v2, submitted 22 Aug 2025, revised **29 Jul 2026**. URL: https://arxiv.org/abs/2508.16400v2 . arXiv DOI: **10.48550/arXiv.2508.16400**. Relevant: Theorem 1.1; equation (1.6); Theorem 1.2; Theorem 7.9, equations (7.21)–(7.24); Proposition 6.3.
3. **János Pintz**, *A new explicit formula in the additive theory of primes with applications II. The exceptional set in Goldbach's problem*, arXiv:1804.09084v2, submitted 24 Apr 2018, revised **30 Apr 2018**. URL: https://arxiv.org/abs/1804.09084v2 . arXiv DOI: **10.48550/arXiv.1804.09084**. Relevant: Theorem 1, `E(X)<X^0.72` for sufficiently large `X` (ineffective threshold).
4. **Harald A. Helfgott**, *The ternary Goldbach conjecture is true*, arXiv:1312.7748v2, submitted 30 Dec 2013, revised **17 Jan 2014**. URL: https://arxiv.org/abs/1312.7748 . arXiv DOI: **10.48550/arXiv.1312.7748**. Proves every odd integer greater than 5 is a sum of three primes.
5. **Harald Andrés Helfgott, Maksym Radziwiłł**, *Expansion, divisibility and parity*, arXiv:2103.06853v2, submitted 11 Mar 2021, revised **13 Apr 2021**. URL: https://arxiv.org/abs/2103.06853v2 . arXiv DOI: **10.48550/arXiv.2103.06853**.
6. **Tomás Oliveira e Silva, Siegfried Herzog, Silvio Pardi**, *Empirical verification of the even Goldbach conjecture and computation of prime gaps up to `4·10^18`*, *Mathematics of Computation* **83** (2014), 2033–2060. DOI: **10.1090/S0025-5718-2013-02787-1**. Exact finite verification through `4·10^18`.
7. **Jing-Run Chen**, *On the representation of a larger even integer as the sum of a prime and the product of at most two primes*, *Scientia Sinica* **16** (1973), 157–176. Bibliographic DOI: **10.1360/YA1973-16-2-157**. Classical `1+2` theorem for all sufficiently large even integers.

## Unresolved blockers

- **`open`: Pointwise Fourier strength.** No known theorem gives the repaired square-root-scale uniform Fourier approximation for primes at every target.
- **`open`: Exact model lower bound in a compatible parameter hierarchy.** The source did not prove the two-factor localized rough-model lower bound/asymptotic under the same parameters used for its Fourier comparison.
- **`open`: Exceptional-zero / `E` management.** Current unconditional Fourier approximation includes terms that the source's simplified `f=Λ-r_P` argument does not absorb.
- **`open`: Effectivity and finite closure.** Even a successful asymptotic theorem must provide or bypass an effective threshold before the verified finite range can close the full conjecture.

## Session / Goal status at result write

- Durable LSM session: `s_30a2f806ac9eddd8e0d900d0`
- Active run used for this audit: `r_c6e1639cc60c1fec5005b627`
- Goal mode: **true**
- LWS child: `goldbach-g30-260828`, bound to the durable session
- Goal progress at result write: source/protocol read complete; line audit complete; primary-literature verification complete; this result/final stress test complete; final SHA-256 + child-complete action remains.

## Bottom line

**No candidate proof survives this audit.** The source note's most valuable idea is not the claimed rough-convolution asymptotic, but the abstract pointwise Fourier reduction. After repair, it is a rigorous sufficient-condition lemma for **sufficiently large** binary Goldbach. The genuinely hard unresolved content has merely been isolated into a pointwise square-root Fourier approximation (plus compatible model positivity and finite closure); current 2026 technology remains far from that threshold.
