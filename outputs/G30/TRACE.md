# G30 TRACE

Chronological audit trace for `session001-chat01-Goldbach conjecture.md`.

## 2026-08-28T19:56:56+08:00 — initialization
- Started durable LSM session `s_30a2f806ac9eddd8e0d900d0` (run `r_c6e1639cc60c1fec5005b627`) in Goal mode.
- Bound LWS child `goldbach-g30-260828` to that session.
- Read `00_RESEARCH_PROTOCOL.md` and `tasks/G30.md`; write scope restricted to `outputs/G30/`; local Lean compilation forbidden.
- Audit target is immutable shared source `session001-chat01-Goldbach conjecture.md`.

## 2026-08-28T20:02:13+08:00 — first-pass line audit, sections I–V

### Lines 1–54: status and Hardy–Littlewood local factors
- **literature / correct (L1):** Bhowmik–Grimmelt, *The exceptional set of the Goldbach problem*, arXiv:2607.27282v2 (13 Aug 2026), states in its Introduction that binary Goldbach remains unanswered and that the conjecture is empirically supported through `4·10^18`. URL: https://arxiv.org/abs/2607.27282 ; arXiv DOI: 10.48550/arXiv.2607.27282. The underlying computation is T. Oliveira e Silva, S. Herzog, S. Pardi, *Empirical verification of the even Goldbach conjecture and computation of prime gaps up to 4·10^18*, Math. Comp. 83 (2014), 2033–2060, DOI 10.1090/S0025-5718-2013-02787-1.
- **literature / correct (L17–47):** for even `N`, the weighted Hardy–Littlewood conjecture is `r_2(N) ~ S(N)N`; Bhowmik–Grimmelt Conjecture 2.1 gives this, and their (2.10) gives the singular series. The source note's formula `S(N)=2 C_2 ∏_{p|N,p>2}(p-1)/(p-2)` is algebraically equivalent. Hence `S(N) >= 2 C_2 > 0` is correct.
- **overstatement (L15, L50–54):** positivity of every local factor rules out a *fixed local congruence obstruction* in the Hardy–Littlewood sense. It does not by itself rule out an adversarial global construction in which different candidate complements fail for different arithmetic reasons. The phrase “同余条件不会制造坏偶数” is acceptable only as a local-density statement, not a proof that no congruence-based global counterexample scheme can exist.

### Lines 58–208: direct sieve route
- **proved_lemma / correct (L60–104):** with `A_N={N-p: p<=N-sqrt(N), p prime}`, every element lies in `[sqrt(N),N)`. If an element survives sieving by all primes `q<=sqrt(N)`, it cannot be composite, because every composite `a<N` has a prime divisor `<=sqrt(a)<sqrt(N)`. Thus `S(A_N,sqrt(N))>0 => N=p+q` with both prime. Boundary `a=1` is excluded automatically by `a>=sqrt(N)` for large `N`.
- **formula error / refuted (L106–132):** the displayed heuristic product `∏_{q<=sqrt N}(1-1/(q-1))` is literally zero because it includes `q=2`. Moreover primes `q|N` should not produce the generic deletion proportion `1/(q-1)` (apart from the exceptional candidate `p=q`). A corrected local heuristic is a product over odd `q∤N`, with the `q|N` local factors treated separately; after proper normalization it reproduces the Goldbach singular series and order `N/(log N)^2`.
- **literature / essentially correct (L138–164):** Bombieri–Vinogradov gives level `D=N^{1/2}/(log N)^B`, equivalently `N^{1/2-o(1)}`. For the one-dimensional linear sieve, `s=log D/log z`; the standard lower-sieve function vanishes for `s<=2`. Thus at `z=N^{1/2}` one is far below the positive lower-sieve range.
- **hard mathematical error / refuted (L174–202):** sieving only to `z=N^{1/4-ε}` does **not** make a survivor `P_2`. If all prime factors exceed `N^{1/4-ε}`, then 3 factors have product only `>N^{3/4-3ε}<N`, and even 4 factors can have product `>N^{1-4ε}<N`; so a survivor may have 3 or 4 prime factors. The elementary inference “positive lower sieve at s>2 => N=p+P_2” is false. Chen's `1+2` theorem requires substantially more (weighted/double sieve and switching ideas), not this one-line cutoff argument.
- **citation problem (L202 / ref [3]):** the cited ScienceDirect paper *On the sum of a prime and a square-free number with divisibility conditions* is not the source of Chen's theorem. Correct classical source: Jing-Run Chen, *On the representation of a larger even integer as the sum of a prime and the product of at most two primes*, Scientia Sinica 16 (1973), 157–176. Bibliographic databases give DOI 10.1360/YA1973-16-2-157 for the English version; some records of the Chinese version carry a different DOI. The theorem is: every sufficiently large even integer is a prime plus an integer with at most two prime factors.
- **heuristic / broadly correct (L204–208):** the parity problem is indeed the structural obstruction to extracting prime-vs-even/odd-number-of-prime-factors information by classical combinatorial sieve alone, but “几乎肯定不会证明” is methodological judgment rather than theorem.

### Lines 212–266: circle method and exceptional set
- **proved_lemma / correct (L214–228):** with `S_N(α)=∑_{n<=N}Λ(n)e(αn)`, Fourier orthogonality gives exactly `r_2(N)=∫_0^1 S_N(α)^2 e(-Nα)dα`.
- **literature / correct with a choice-of-arcs qualifier (L230–250):** for classical major arcs of logarithmic denominator, Bhowmik–Grimmelt §4 obtains uniformly for each `N` the major-arc contribution `N S(N)+O(N exp(-c sqrt(log N)))` (their displayed formula near §4.2). Thus a binary-Goldbach counterexample must have the remaining contribution cancel a positive term of order `N`. Calling this an “极端事件” is heuristic rhetoric, not a probabilistic theorem.
- **literature / correct attribution split (L252–258):** Bhowmik–Grimmelt 2026 provide a new fully explicit major-arc formula; the exponent `0.72` is **Pintz's 2018 theorem**, not a new Bhowmik–Grimmelt exponent. Primary source: János Pintz, *A new explicit formula in the additive theory of primes with applications II. The exceptional set in Goldbach's problem*, arXiv:1804.09084v2, proving `E(X)<X^0.72` for sufficiently large `X`. Bhowmik–Grimmelt survey and explain it and state Pintz's explicit `δ=0.28`.

### Lines 270–403: proposed Cramér-model sufficient condition
- **literature / mostly correct statement of current theorem (L274–296):** Grimmelt–Teräväinen, *The Exceptional Set in Goldbach's Problem with two Chen Primes*, arXiv:2508.16400v2 (29 Jul 2026), Theorem 1.2 / full Theorem 7.9, defines the Cramér model `r_P(n)=∏_{p<P}(1-1/p)^(-1) 1_{p∤n}` (meaning the normalized indicator that no prime `p<P` divides `n`). In the no-exceptional-zero case and under `exp((log N)^{1/2}) <= R^{40} <= P <= N^{1/5}`, it proves the Fourier bound `||Λ-r_P-E||^_∞ << N R^{-1/3}` on `N/2<n<=N`, with an explicit pointwise bound for `E`. URL: https://arxiv.org/abs/2508.16400 ; arXiv DOI 10.48550/arXiv.2508.16400.
- **notation defect (L277–281):** as typeset, the scope of the product and indicator is ambiguous. The intended object is `r_P(n)=W(P)·1_{(n,∏_{p<P}p)=1}`, `W(P)=∏_{p<P}(1-1/p)^(-1)`.
- **open/needs repair (L302):** “中央区间 I” is never defined. This matters. A clean choice for a target even integer `M` is `I_M=(M/3,2M/3]`, which is exactly a dyadic interval `(X/2,X]` with `X=2M/3` and allows both summands to lie in the support while summing to `M`.
- **proved_lemma / correct once supports are fixed (L305–346):** if `f=Λ-r_P` on the same finite interval, then `Λ*Λ-r_P*r_P=f*Λ+r_P*f`. Fourier inversion and Hölder give `|(f*g)(M)| <= ||fhat||_∞ ||ghat||_1`; Cauchy–Schwarz on the unit torus and Parseval give `||ghat||_1<=||ghat||_2=||g||_2`. No hidden constant or sign issue occurs.
- **literature-dependent but correct in the intended parameter range (L350–358):** `||Λ||_2^2=∑Λ(n)^2=O(N log N)`. For the normalized rough-number indicator and `P<=N^{1/5}`, an upper-bound sieve plus Mertens gives `#{n in I:(n,P#)=1}<<N/log P` and `W(P)asymp log P`, hence `||r_P||_2^2<<N log P<<N log N`. The note should state the range/argument; it is not automatic for arbitrary `P`.
- **proved_lemma / correct asymptotic error implication (L308–365):** the hypothesized `||fhat||_∞=o(sqrt(N/log N))` times `O(sqrt(N log N))` gives `o(N)`. Thus the prime convolution equals the model convolution plus `o(N)` **for that localized setup**.
- **overstatement / open gap (L368–379):** for a *power-sized* sifting parameter `P=N^δ`, “basic sieve gives `(r_P*r_P)(N) ~ S(N)N`” is not justified as written. Fundamental-lemma asymptotics with relative error `o(1)` require sufficient separation/large sieve parameter; for fixed power `P`, one generally gets Buchstab/sieve-function effects unless additional work is done. What the sufficient-condition argument actually needs is only a uniform lower bound `(r_P*r_P)(N) >= c N`, not the full asymptotic. This can be imposed as a second hypothesis or proved in a suitable small-δ regime by a lower-bound dimension-2 sieve.
- **proved_lemma / correct (L389):** proper prime powers contribute `o(N)` to the weighted binary convolution: there are `O(N^{1/2})` proper prime powers up to `N`, each pair has weight `O(log^2 N)`, so the total is `O(N^{1/2}log^2 N)=o(N)`.
- **finite-exception flaw / refuted as a statement of full Goldbach (L381–403):** the argument, even after repairing the model lower bound, yields positivity only for **sufficiently large** even `N`. Condition (A) is expressed with a little-`o`, with no effective threshold. Therefore “Goldbach 就会随之成立” is too strong: it gives an asymptotic Goldbach theorem unless one also supplies an effective threshold and verifies every smaller even integer. The existing computation to `4·10^18` closes the finite part only if the analytic threshold is proved to lie below that bound (or the remaining finite interval is independently checked).

### Lines 407–449: comparison with Grimmelt–Teräväinen
- **arithmetic correct (L417–444):** from `R^{40}<=P<=N^{1/5}`, one gets `R<=N^{1/200}`. Maximizing `R` makes `N R^{-1/3}` as small as `N^{599/600}`. Comparing exponents with the crude sufficient threshold `N^{1/2}(log N)^(-1/2)` leaves an exponent gap `599/600-1/2=299/600≈0.4983`, i.e. “close to 1/2”.
- **important theorem-hypothesis omission (L411–438):** Theorem 1.2 does **not** say `||Λ-r_P||^_∞ << N R^{-1/3}`. It says `||Λ-r_P-E||^_∞ << N R^{-1/3}` in the no-exceptional-zero case, with a separate `E`; Theorem 7.9 has a different main model and conductor losses in the exceptional-zero case. Therefore the exponent comparison is only for the Fourier-residual component and is not a direct bound for the `f=Λ-r_P` used in (A).
- **literature / correct with specificity (L447–449):** Grimmelt–Teräväinen Theorem 1.1 is itself an exceptional-set theorem for sums of **two Chen primes** in the class `m≡4 mod 6`: all but `O(N^{1-δ})` such `m<=N` are representable. The introduction states that improving the qualitative form beyond this would force major progress on binary Goldbach or twin primes. The note should say which exceptional-set theorem it means.

## 2026-08-28T20:05:59+08:00 — explicit sieve counterexample; lines 453–554; refined literature checks

### Concrete refutation of L188–202 inference
- **refuted / finite counterexample to the sublemma:** take `N=872060`, `p=127`, `a=N-p=871933=89·97·101`, and `ε=0.01`. Then `p` is prime and `p <= N-sqrt(N)`; `z=N^(1/4-ε)=N^0.24≈26.652`; all three prime factors `89,97,101` exceed `z`. Thus `a∈A_N` survives every prime sieve `<z` (indeed every prime `<=z`) but is a `P_3`, not `P_2`. This is a direct reproducible counterexample to the source note's claimed implication. Tiny local Python arithmetic only; no exhaustive search.

### Lines 453–485: ternary versus binary Goldbach
- **literature / correct (L457–463):** Harald A. Helfgott, *The ternary Goldbach conjecture is true*, arXiv:1312.7748 (submitted 30 Dec 2013), proves every odd integer `n>5` is the sum of three primes. The abstract explicitly says the proof follows the circle method, the large sieve, and exponential sums. URL: https://arxiv.org/abs/1312.7748 ; arXiv DOI: 10.48550/arXiv.1312.7748.
- **heuristic explanation, not a theorem (L465–479):** saying the extra `S(α)` in `S(α)^3` supplies averaging room is directionally right. A standard schematic inequality is `∫_minor |S|^3 <= (sup_minor |S|) ∫|S|^2`; Parseval controls the second factor and a nontrivial pointwise minor-arc estimate supplies the saving. For the binary integral `∫_minor S^2 e(-Nα)`, the same direct argument has no extra `sup` saving. However Helfgott's actual proof is much more delicate, and this observation is not by itself a rigorous impossibility theorem for the binary case.
- **heuristic analogy (L481–485):** the sparse-sumset statement is useful intuition but not a cited theorem with hypotheses. The conclusion that ternary Goldbach cannot be reduced to binary Goldbach merely by improving constants is sound as a methodological warning, not a formal lower bound on all possible circle-method refinements.

### Lines 489–528: falsification discussion
- **literature / correct (L491–515):** an actual binary-Goldbach counterexample has unweighted representation count zero. Hardy–Littlewood predicts an unweighted count of order `S(N) N/(log N)^2` (normalisation can differ by a factor 2 depending ordered/unordered convention), while `S(N)` is uniformly positive on even `N`. The peer-reviewed empirical verification of Oliveira e Silva–Herzog–Pardi proves all even numbers `<=4·10^18` satisfy Goldbach.
- **heuristic only (L520–528):** “fall from a growing expected value to exact zero” is a valid description relative to the Hardy–Littlewood conjectural model, but it is not evidence that can exclude a counterexample. The source explicitly admits this; its research-priority judgment is therefore properly heuristic.

### Lines 532–548: research priorities and attribution precision
- **candidate research direction, not result (L536–539):** replacing the crude coefficient bound `||fhat||∞||ghat||1` by frequency localisation or weighted `L^2` is a legitimate open direction. Nothing in the note proves such an improvement can reach pointwise positivity. In particular, any weighted estimate must retain uniformity in the target `N`; an averaged-in-`N` estimate merely recovers exceptional-set information.
- **literature with wording correction (L541–543):** Bhowmik–Grimmelt §6, equations (6.5)–(6.7), state that Pintz's generalized singular series is small unless `r1 | C(η)N`, `r2 | C(η)N`, and `cond(χ1 overline{χ2})<η^{-3}`. Thus line 542 should not say that the *dangerous zeros themselves* only exist when their conductors divide `CN`; rather, character/zero pairs can give a **large secondary coefficient for this target N** only under those conductor divisibility conditions. This distinction matters. Primary current source: Lasse Grimmelt and Gautami Bhowmik, *The exceptional set of the Goldbach problem*, arXiv:2607.27282v2 (last revised 13 Aug 2026), §6.2, especially (6.6)–(6.7) / Theorem 6.3. URL https://arxiv.org/abs/2607.27282 ; arXiv DOI 10.48550/arXiv.2607.27282.
- **literature + interpretation (L545–546):** Harald Andrés Helfgott and Maksym Radziwiłł, *Expansion, divisibility and parity*, arXiv:2103.06853v2 (13 Apr 2021), proves logarithmically averaged two-point Liouville correlation `O(1/sqrt(log log x))` and unweighted dyadic `λ(n)λ(n+1)=o(N)` at almost all scales, plus related results conditioned on popular `Ω(n)` values. Calling this “breaking the parity barrier” is interpretive but reasonable; it does **not** supply the uniform prime-shift parity information needed for binary Goldbach. URL https://arxiv.org/abs/2103.06853 ; arXiv DOI 10.48550/arXiv.2103.06853.
- **appropriate conclusion (L548):** the note correctly says it has not solved Goldbach. Its recommended Cramér route remains a research programme, not a candidate proof after the audit gaps above.

### Reference audit L550–554
- **[1] good primary current source:** arXiv:2607.27282, Bhowmik/Grimmelt survey + new theorem. Remove tracking query parameter.
- **[2] weak/secondary:** Academus is unnecessary and should be replaced by the underlying arXiv primary source for all mathematical claims.
- **[3] incorrect for the claim it supports:** the 2023/2024 square-free-number paper is not Chen's 1973 theorem. Replace with Jing-Run Chen, *On the representation of a larger even integer as the sum of a prime and the product of at most two primes*, Scientia Sinica 16 (1973), 157–176, DOI 10.1360/YA1973-16-2-157 (bibliographic record). Chen's result is every sufficiently large even integer = prime + integer with at most two prime factors.
- **[4] good primary current source:** arXiv:2508.16400v2, Grimmelt–Teräväinen.
- **[5] good primary source:** arXiv:2103.06853v2, Helfgott–Radziwiłł.

### Deeper check of the proposed Cramér-model reduction
- **current theorem is more nuanced than L285–296/L411–415:** Grimmelt–Teräväinen Theorem 1.2 explicitly assumes no exceptional zero and supplies an arithmetic error `E`; Theorem 7.9 is the full statement. Its equation (7.21) is `||Λ* - r_P - E||^_∞ << N R^{-1/3}`. If an exceptional zero exists, equation (7.23) replaces `r_P` by `r_P(1-n^{β-1}χ(n))` and loses conductor factors. Hence one cannot simply set `f=Λ-r_P` and insert the published theorem.
- **the model-convolution asymptotic needs a parameter statement:** Grimmelt–Teräväinen themselves emphasize that high-precision rough-number convolution asymptotics require `(log m)/(log P)` large enough; their four-pre-sieve Proposition 6.3 has an explicit relative error involving `exp(-log D_1/(10 log P_1))`. This supports the audit conclusion that a bare assertion `(r_P*r_P)(N)~S(N)N` for arbitrary/power-sized `P` is missing hypotheses.
- **a repaired sufficient lemma should separate two inputs:** (F) uniform Fourier closeness at square-root scale for a support localized symmetrically around `M/2`; and (M) a uniform positive lower bound for the corresponding Cramér-model convolution. Then the norm argument is rigorous and transparent. The published current theorem supplies neither (F) at the required strength nor directly the exact (M) for the two-factor localized model under the same parameters.

## 2026-08-28T20:09:45+08:00 — final stress test of the repaired Fourier sufficient condition

### Repaired setup
For each sufficiently large even target `M`, set `I_M=(M/3,2M/3]` and define finite-support sequences
`A_M(n)=Λ(n)1_{I_M}(n)`, `B_M(n)=r_{P(M)}(n)1_{I_M}(n)`, `F_M=A_M-B_M`.
Assume uniformly as `M→∞`:
1. `(F)` `||Fhat_M||_∞ = o(sqrt(M/log M))`.
2. `(N)` `||A_M||_2+||B_M||_2 = O(sqrt(M log M))`.
3. `(M)` `(B_M*B_M)(M) >= cM` for an absolute `c>0`.
Then
`A_M*A_M-B_M*B_M=F_M*A_M+B_M*F_M`, and Fourier inversion + `L∞×L1`, Cauchy–Schwarz, Parseval give an error `o(M)`. Therefore `(A_M*A_M)(M)>=cM-o(M)>0` for all sufficiently large even `M`. Proper prime-power terms total `O(sqrt(M) log^2 M)=o(M)`, so a genuine prime+prime representation exists for every sufficiently large even `M`.
- **proved_lemma:** the implication `(F)+(N)+(M) => binary Goldbach for all sufficiently large even M` is rigorous.
- Condition `(N)` is standard in the intended rough-model range. For `r_P`, since it takes the value `W(P)=∏_{p<P}(1-1/p)^(-1)` on P-rough integers and zero otherwise, `sum r_P^2 = W(P) sum r_P`; Grimmelt–Teräväinen's mean-value estimate near Definition 2.1/eq. after (1.6) plus Mertens gives `O(M log P)=O(M log M)` when `P<=M^{1/5}`.
- Condition `(M)` is the point that the source note silently replaced by the stronger assertion `(r_P*r_P)(M)~S(M)M`. For fixed power-sized `P=M^δ`, a relative `1+o(1)` asymptotic is not automatic: the relevant fundamental-lemma accuracy depends on `log M/log P=1/δ`; with δ fixed the sieve error need not tend to zero with M. Choosing δ sufficiently small can make a positive lower bound plausible/available by sieve, but the source did not supply a theorem for its exact two-factor localized model and parameters.

### Mandatory obstruction stress tests
- **hidden averaging:** repaired `(F)` is a sup in frequency for each target scale and must hold uniformly in every target `M`. An estimate after averaging over `M` is insufficient for pointwise Goldbach and only yields an exceptional-set result.
- **parity:** the norm implication does not itself use a combinatorial sieve and so is not invalidated by the classical parity barrier. But proving `(F)` at this strength for primes is exactly where prime parity/global correlation difficulty can re-enter. The rough model merely absorbs local small-prime congruence structure.
- **uniformity:** all `o/O` constants and the model lower bound must be uniform in even `M`, including dependence of `P(M)` and the dyadic interval. A separate little-o statement with target-dependent constants is not enough.
- **sign:** `B_M>=0`, so `(M)` yields a positive main term. The Fourier error is controlled in absolute value. Current Grimmelt–Teräväinen Theorem 7.9 has an auxiliary `E` and, with an exceptional zero, a modified main model; `E` has no sign suitable for being silently dropped.
- **convergence:** all Fourier sums in the repaired lemma have finite support, so Fourier inversion/Parseval have no convergence issue. The classical singular series for even M has an absolutely convergent correction product away from the p=2 factor, hence its uniform positive lower bound is legitimate.
- **finite exceptions/effectivity:** the repaired lemma proves only all sufficiently large even M. To deduce the full conjecture one needs an effective analytic threshold `M0` and verification below it. The verified range `4·10^18` helps only if `M0<=4·10^18`, or if any remaining finite interval is independently verified.

### Decision
- The original “square-root Fourier approximation is sufficient” insight survives **only in repaired form** with explicit support/uniformity and a positive model-convolution hypothesis, and its conclusion is initially “all sufficiently large even integers,” not the full conjecture.
- It is a useful sufficient-condition lemma, not a candidate breakthrough: current Grimmelt–Teräväinen bounds are exponent-wise far too weak, contain the `E`/exceptional-zero complications, and do not directly establish the needed pointwise two-prime convolution positivity.

## 2026-08-28T20:10:36+08:00 — final artifact hash checkpoint
- Integrity check passed: output directory contains required `TRACE.md` and `RESULT.md`; no other G30 artifact was required.
- `RESULT.md` SHA-256: `176fed851f3923b468c163fae2a7aa1fc68ffec784c66f6953a98d5a3d3863d2`.
- Decision: safe to mark LWS child complete using completion ref `sha256:176fed851f3923b468c163fae2a7aa1fc68ffec784c66f6953a98d5a3d3863d2`; RESULT.md will not be modified after this hash.

## 2026-08-28T20:11:19+08:00 — completion
- LWS `child-complete` succeeded for `goldbach-g30-260828`; durable task status `completed`; completion ref `sha256:176fed851f3923b468c163fae2a7aa1fc68ffec784c66f6953a98d5a3d3863d2`.
- Goal plan finished successfully. Durable session: `s_30a2f806ac9eddd8e0d900d0`; plan status `completed`; Goal mode exited (`false`) after finish.
- `RESULT.md` was not modified after its SHA-256 was computed.

