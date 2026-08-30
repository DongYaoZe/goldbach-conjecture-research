# G29 TRACE

## 2026-08-28 — session initialization
- Started new durable logical session `s_77746ac58f058496039ecc87`, active run `r_145009ecf23701a2848063d7`.
- Goal mode plan created.
- Bound LWS child `goldbach-g29-260828` to this session via `python -m lws child-bind-session ...`; command exited 0.
- Scope decision: write only under `outputs/G29`; do not edit shared protocol/task/index/audit/synthesis/other-child outputs.
- Formalization safety decision: do not run `lean`, `lake`, `lake build`, `lake env lean`, or any equivalent local Lean compilation/build command.

## 2026-08-28 — governing instructions read
- Read `00_RESEARCH_PROTOCOL.md` and `tasks/G29.md` in full.
- Objective confirmed: Lean-oriented specification only: core definitions, finite-reduction interfaces, elementary singular-series lemmas, and analytic dependency graph.
- Instruction-resolution decision: the generic protocol mentions shared `audit/ACTIVITY.jsonl`, but G29 has a stricter explicit child write scope (`outputs/G29` only; do not edit audit/shared files). Therefore all child trace material is recorded only in `outputs/G29/TRACE.md`.
- Claim discipline confirmed: no claim of Goldbach proof; analytic infinite steps remain literature/open/candidate interfaces unless fully established.

## 2026-08-28 — current API/literature reconnaissance
- Current mathlib documentation (docs build seen 2026-08-28) confirms `Nat.Prime : ℕ → Prop`, a decidable prime predicate; useful lemmas include `Nat.prime_def`, `Nat.Prime.eq_two_or_odd'`, and `Nat.Prime.even_iff`.
  - https://leanprover-community.github.io/mathlib4_docs/Mathlib/Data/Nat/Prime/Defs.html
  - https://leanprover-community.github.io/mathlib4_docs/Mathlib/Data/Nat/Prime/Basic.html
- Current mathlib parity API has `Even` on naturals and `Nat.even_iff : Even n ↔ n % 2 = 0`, with decidability.
  - https://leanprover-community.github.io/mathlib4_docs/Mathlib/Algebra/Group/Nat/Even.html
- Current mathlib has `Nat.primeFactors : ℕ → Finset ℕ` plus membership/divisibility lemmas; this is suitable for the finite correction product in the singular series.
  - https://leanprover-community.github.io/mathlib4_docs/Mathlib/Data/Nat/PrimeFin.html
- Current mathlib has infinite-product infrastructure `HasProd`, `Multipliable`, `tprod`, order lemmas, and real-log criteria. In particular, `Real.summable_log_one_add_of_summable`, `Real.hasProd_of_hasSum_log`, and `tprod_one_add_ne_zero_of_summable` support a clean proof that the twin-prime constant Euler product is convergent and nonzero/positive once the elementary comparison series is supplied.
  - https://leanprover-community.github.io/mathlib4_docs/Mathlib/Analysis/SpecialFunctions/Log/Summable.html
  - https://leanprover-community.github.io/mathlib4_docs/Mathlib/Topology/Algebra/InfiniteSum/Defs.html
- Current mathlib already formalizes `ArithmeticFunction.vonMangoldt`, Dirichlet L-series infrastructure, and a theorem for primes in arithmetic progressions. This means an eventual analytic formalization need not start from zero, although no binary-Goldbach circle-method theorem is present in the inspected docs.
  - https://leanprover-community.github.io/mathlib4_docs/Mathlib/NumberTheory/LSeries/PrimesInAP.html
  - https://leanprover-community.github.io/mathlib4_docs/Mathlib/NumberTheory/LSeries/Dirichlet.html
- Primary literature metadata recorded for analytic dependency context:
  1. H. A. Helfgott, “Major arcs for Goldbach's problem,” submitted 2013-05-13, revised v4 2014-04-14, arXiv:1305.2897, DOI 10.48550/arXiv.1305.2897. Theorem 1.1 gives an explicit Gaussian-smoothed von Mangoldt/Dirichlet-character major-arc estimate; Theorems 1.2/1.4 give variants. URL: https://arxiv.org/abs/1305.2897
  2. H. A. Helfgott, “Minor arcs for Goldbach's problem,” submitted 2012-05-23, revised v4 2013-12-30, arXiv:1205.5252, DOI 10.48550/arXiv.1205.5252. Its unnumbered “Main Theorem” in §1.1 gives an explicit bound for a smoothed von Mangoldt exponential sum on minor arcs. URL: https://arxiv.org/abs/1205.5252
  3. Tomás Oliveira e Silva, Siegfried Herzog, Silvio Pardi, “Empirical verification of the even Goldbach conjecture and computation of prime gaps up to 4·10^18,” Mathematics of Computation 83 (2014), no. 288, 2033–2060; electronically published 2013-11-18; DOI 10.1090/S0025-5718-2013-02787-1. Their computation verifies every even integer ≤ 4·10^18. Author publication page: https://sweet.ua.pt/tos/bib/4.12.html ; project page: https://sweet.ua.pt/tos/goldbach.html
- Provenance decision: a web result claiming verification to 9·10^18 was not adopted as a trusted finite-reduction fact because I did not find comparably strong independent/primary validation; retain 4·10^18 as the literature-backed verification ceiling in this specification.
- Applicability warning: Helfgott's cited major/minor arc theorems solve the *ternary* problem and cannot be imported as if they establish the binary Goldbach minor-arc inequality. They are only architectural precedents for the dependency graph.

## 2026-08-28 — singular-series derivation and stress test
- No additional shared project source note was opened: the protocol/task plus current upstream mathlib/literature are sufficient for this specification; reading synthesis/other-child outputs would add coupling without being genuinely necessary.
- Chosen local-density definition for a prime `p`:
  - forbidden residue count `ν_p(N) = 1` if `p ∣ N`, otherwise `2` (the residues `0` and `N mod p` coincide exactly when `p ∣ N`);
  - normalized local factor `σ_p(N) = p (p - ν_p(N)) / (p-1)^2` over `ℝ`.
- Derived exact cases:
  - if `p ∣ N`, `σ_p(N)=p/(p-1)`;
  - if `p ∤ N`, `σ_p(N)=p(p-2)/(p-1)^2 = 1 - 1/(p-1)^2`;
  - at `p=2`, `σ_2(N)=2` for even `N`, and `0` for odd `N`.
- Therefore for even `N` and any prime cutoff `z≥2`, the finite Euler product factors exactly as
  `S_z(N) = 2 * C2_z * ∏_{p≤z, p|N, p>2} (p-1)/(p-2)`, where
  `C2_z = ∏_{p≤z, p>2} (1 - 1/(p-1)^2)`.
- Exact rational Python sanity test (not a proof artifact) checked this identity for every `N=4..51` and cutoffs `z∈{2,3,5,11,29}`; all cases passed. Odd `N` gave zero due to the `p=2` factor. Partial `C2_z` values decreased toward ~0.6602 (e.g. z=997: 0.6602457439708004), consistent with the classical constant.
- Infinite-product formalization plan: index all naturals and set non-odd-prime terms to `1`. Let `u(p)=-1/(p-1)^2` on primes `p>2`, else `0`. Prove `Summable |u|` by comparison with `∑_{n≥3}1/(n-1)^2`; then use mathlib's `Real.summable_log_one_add_of_summable` / `Real.hasProd_of_hasSum_log` (or `tprod_one_add_ne_zero_of_summable` plus order lemmas) to obtain convergence and strict positivity of `C2`.
- Elementary correction-floor lemma: for each odd prime divisor `p|N`, `(p-1)/(p-2)>1`, so for even `N`, `goldbachSingularSeries N ≥ 2*C2 > 0`. This is a uniform pointwise floor, not an averaged statement.

## 2026-08-28 — weighted representation bridge and analytic architecture
- Use existing `ArithmeticFunction.vonMangoldt` rather than redefining Λ. Current mathlib provides `vonMangoldt_apply_prime`, `vonMangoldt_ne_zero_iff`, `vonMangoldt_nonneg`, and `vonMangoldt_le_log`.
  - https://leanprover-community.github.io/mathlib4_docs/Mathlib/NumberTheory/ArithmeticFunction/VonMangoldt.html
- Define the exact finite weighted convolution `RΛ(N)=∑_{m=0}^N Λ(m)Λ(N-m)` and the prime-only weighted sum `Rpp(N)` by inserting `Nat.Prime m ∧ Nat.Prime (N-m)`.
- Define exact contamination `Epp(N)=RΛ(N)-Rpp(N)` equivalently as the sum over pairs not both prime. Since Λ is nonnegative, `RΛ=Rpp+Epp` with all terms nonnegative. Hence the elementary bridge target is: `RΛ(N) > Epp(N) -> GoldbachRep N`.
- A coarse elementary bound for `Epp` can be obtained from `Λ(n)≤log n` and counting higher prime powers. A deliberately easy-to-formalize bound is `# {q≤N : IsPrimePow q ∧ ¬Prime q} ≤ sqrt(N) * (1 + log_2 N)` (or a slightly larger integer-safe variant), yielding `Epp(N)=O(sqrt N * log^3 N)`. Exact constants should be chosen only after the analytic threshold is known; no need to optimize in G29.
- Critical blocker/stress test: a ternary-style pointwise minor-arc bound for `|S(α)|` is not by itself a binary Goldbach theorem. In the ternary problem one can combine a supremum bound with an `L^2` norm for a cubic integral; for the binary integral, `∫_minor |S(α)|^2` is naturally of size about `N log N`, so taking absolute values destroys the required `o(N)` saving. The binary dependency graph must therefore expose a *fixed-N oscillatory minor-arc integral/correlation bound* (or an equivalent stronger structural theorem), not merely import Helfgott's pointwise ternary minor-arc estimate.
- Uniformity decision: every analytic interface used to close Goldbach must be pointwise in each even `N` above a threshold. Density-one, mean-square-in-`N`, or exceptional-set estimates cannot be silently substituted.

## 2026-08-28 — final audit checkpoint before LWS completion
- Required files exist: `TRACE.md` and `RESULT.md`; output directory contains no other child-created deliverable.
- RESULT structural audit passed: claim-status labels, core definitions, finite-reduction interfaces, singular-series lemmas, von Mangoldt bridge, dependency graph, literature metadata, and blocker section are present.
- Unresolved blockers summarized: (1) fixed-N binary oscillatory minor-arc bound; (2) explicit pointwise binary major-arc estimate with compatible constants; (3) Lean-kernel certificate implementation for a huge finite verified range; (4) numerical parameter/threshold matching once the two analytic estimates exist.
- No claim of a proof of strong Goldbach is made. Final status remains `open`.
- Forbidden-command compliance: no `lean`, `lake`, `lake build`, `lake env lean`, or equivalent local formalization compilation/build command was executed.
- Durable LSM session status immediately before completion: session `s_77746ac58f058496039ecc87` active, run `r_145009ecf23701a2848063d7` active; Goal plan active with steps s1–s4 completed and s5 (audit/hash/complete) active.
- SHA-256 of final `RESULT.md`: `4e0d7f8cf593908fe7267a72565142bba5854f38e0c1f7562fbf75d9428aa259`. RESULT.md will not be modified after this checkpoint.
- Ready to mark LWS child `goldbach-g29-260828` complete using completion ref `sha256:4e0d7f8cf593908fe7267a72565142bba5854f38e0c1f7562fbf75d9428aa259`.

