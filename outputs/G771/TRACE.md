# G771 TRACE

Task: 2026 literature raid for parity-sensitive refinements of `(1+1.9)` / Chen-type binary Goldbach.  
Cutoff enforced: 2026-09-01.  
Durable logical session label: `goldbach-g771-260901`.  
Write scope: `outputs/G771` only.

## Protocol intake

1. Read `00_RESEARCH_PROTOCOL.md`.
2. Read `tasks/G771.md`.
3. Did not read sibling `RESULT.md` / `TRACE.md` files during the independent raid.
4. Enforced one adversarial sufficiently large fixed even `N`; results for average targets or a residue fixed independently of scale were not promoted.
5. Enforced sign rule: a signed Möbius / kappa / lower-sieve term cannot be reused after an absolute-value or positive-norm estimate has erased that sign.
6. No Lean/lake. No push. No destructive workspace operations.

## Search/research trail

### A. Li–Liu `(1+1.9)` benchmark

Primary source checked:
- Jiamin Li, Jianya Liu, *Theorem (1+1.9) on the Goldbach Conjecture*, arXiv:2606.05224 v2 (2026-08-08), https://arxiv.org/abs/2606.05224 .

Recorded:
- Proposition `(1+a)` is quantified for every sufficiently large even `N`.
- Unconditional main theorem gives `(1+1.9)`.
- Quantitative lower bound `D_{1,1.9}(N)>0.0004 C(N)N/log^2 N`.
- Remarked parameter refinement `1.9 -> 1.894` using more intricate parameters and Wu double sieve.
- Section 8 signed decomposition was inspected. The positive `S6` term requires a lower bound while switching gives upper bounds; this was classified as a genuine sign/parity bottleneck rather than merely an optimization issue.

### B. Runbo Li 2026 quantitative Chen theorem

Primary publication checked:
- Runbo Li, *On Chen's theorem, Goldbach's conjecture and almost prime twins II*, *Mathematical Reports* 28(78), nos. 1–2 (2026), 39–61, DOI 10.59277/mrar.2026.28.78.1.2.39.
- Official issue: https://imar.ro/journals/Mathematical_Reports/php/2026/Mrc26_1_2.php
- Official PDF: https://imar.ro/journals/Mathematical_Reports/Pdfs/2026/1_2/3.pdf

Recorded:
- Theorem is fixed-target: for every sufficiently large even `N`,
  `D_{1,2}(N) >= 1.9728 C(N)N/log^2 N`.
- Proof uses modified upper/lower linear-sieve weights, signed weighted terms, switching/double-sieve structure.
- The conclusion counts both prime complements and semiprime complements, so it cannot alone distinguish the Goldbach-prime mass from the `P2` mass.

### C. Bado August-2026 preprint — critical hit

Primary author-uploaded preprint page/full text was inspected via ResearchGate:
- Idriss Olivier Bado, *Restricted almost-prime representations in the binary Goldbach problem*, uploaded 2026-08-19, DOI 10.13140/RG.2.2.17384.64003.

Status checks:
- Source labels it `Preprint`, full text available, Aug 2026.
- Targeted searches found no arXiv record, journal publication, correction notice, or withdrawal notice through the 2026-09-01 cutoff.
- Therefore no peer-review/verification status was assumed.

Mathematical trail:
- Extracted claimed theorem: Proposition `(1+1.768)` for every sufficiently large even `N`.
- Extracted bad-semiprime count `B_a(N)` and elementary bridge `B_a(N)<D_{1,2}(N) => Proposition (1+a)`.
- This bridge was checked for one-count correctness: prime complements correspond to `r=1` and are automatically good; only bad semiprime representations are removed.
- Extracted baseline coefficient `K_0(a)=4(2-a-log(a-1))`.
- Diagnostic arithmetic: `K_0(1.77) ≈ 1.9654590565 < 1.9728`; `K_0(1.768) ≈ 1.9838621833 > 1.9728`, so the extra anatomy/Buchstab saving is actually necessary at the advertised rational exponent.
- Extracted final rational comparison claimed by the paper: for `a=221/125=1.768`, corrected `K(a)<1233/625=1.9728`.
- Extracted numerical optimized threshold `~1.7510558`; source explicitly does not promote that numerical optimization to the theorem.

Sign audit:
- Traced the bad-count upper-bound architecture as an upper-sieve term minus positive lower-sieve Buchstab layers plus controlled discrepancies.
- Physical modified lower-sieve weights retain their lower-bound sign role.
- Absolute values are applied to remainder/discrepancy bounds, not used to recreate a main-term sign after norming.
- No immediate sign-erasure/reuse violation was found.

Verification limitation recorded:
- G771 did not independently reproduce all of Bado's custom analytic estimates, Heath-Brown factor splits, endpoints, singular-series normalization, coefficient summation, or rational rectangle enclosures.
- Consequently the result is classified `candidate_breakthrough`, not verified literature.

### D. Lichtman source-theorem transfer cross-check

Primary source checked:
- Jared Duker Lichtman, *Primes in arithmetic progressions to large moduli, and Goldbach beyond the square-root barrier*, arXiv:2309.08522, https://arxiv.org/abs/2309.08522 .

Specific theorem interfaces checked against Bado's use:
- Proposition 3.2: discrepancy estimate has a supremum over nonzero residue `a`, so a growing residue equal to the Goldbach target `N` is allowed at the statement level.
- Proposition 5.2: well-factorable convolution estimate is uniform for `0<|a|<x^(1+epsilon)`, likewise compatible with `a=N` on the ambient Goldbach scale.
- Large-residue distribution exponent with Kim–Sarnak input is `153/256 ≈ 0.59765625`.
- Bado's transfer uses a double Heath-Brown decomposition to place the prime-prime product into the factorization regimes of these convolution estimates. Targeted checking found no immediate quantifier mismatch.

### E. Pascadi quantifier adversary

Primary source checked:
- Alexandru Pascadi, *On the exponents of distribution of primes and smooth numbers*, arXiv:2505.00653 v2, https://arxiv.org/abs/2505.00653 .

Recorded:
- Strong `5/8` triply well-factorable and `3/5` upper-bound linear-sieve regimes; later signed modified-sieve weights are relevant structurally.
- Relevant theorem fixes a nonzero residue `a`, with implied constants allowed to depend on `a`.
- This does **not** permit direct substitution `a=N` when `N` grows with the analytic scale.
- Classified direct use for adversarial Goldbach target as `no-go`; conceptual/factorization inspiration only.

### F. Other screened material

- Jie Wu, *Chen's double sieve, Goldbach's conjecture and the twin prime problem*, *Acta Arith.* 131 (2008), arXiv:0709.3764. Retained as the historical double-sieve ingredient behind Li–Liu's remarked `1.894` tuning.
- Runbo Li, *On Chen's theorem, Goldbach's conjecture and almost prime twins III* (2025 preprint). Short-interval `p+P_r` lower bounds; not a global fixed-target bad-semiprime upper count.
- Runbo Li, *Primes in arithmetic progressions to large moduli, and refinements of Harman's sieve*, arXiv:2602.20917 (2026). Strong majorant/minorant distribution technology, but no directly audited theorem was found that itself supplies the required one-count bad-semiprime upper bound.

## Adversarial conclusions

1. A stronger total Chen count alone does not cross parity; the key object is a separately upper-bounded bad semiprime subset.
2. Bado's August 2026 preprint is the only hit in this raid that exactly matches that subtraction architecture and fixed-`N` quantifier while claiming a substantial exponent improvement.
3. The preprint is too new/unverified to import as established mathematics. Highest-value next action is independent blind/hostile reproduction of its transfer proposition and coefficient inequality.
4. Pascadi's stronger-looking exponents cannot be naively transplanted to fixed-target Goldbach because of the residue quantifier.
5. Goldbach remains OPEN.

## Output operations

- Wrote self-contained `RESULT.md` under `outputs/G771`.
- Wrote this `TRACE.md` under `outputs/G771`.
- Final scope validation, secret scan, RESULT freeze, SHA-256, and durable completion are performed after these content files are finalized; their exact outputs are recorded by the completion commands and hash file.
