# G954 TRACE

Date: 2026-09-01
Logical session: `s_dd3dc780a935bacd48ab8c5c`

## Scope

Task: current-literature raid for the exact G887/G888 I30 quadratic-trace endpoint. Fixed adversarial sufficiently large even target `N` throughout. Writes restricted to `outputs/G954/`. No Lean/lake. No push.

## Chronology

1. Read `tasks/G954.md` and `00_RESEARCH_PROTOCOL.md`; confirmed `outputs/G954` was initially absent.
2. Recovered the exact target from frozen G887/G888. Verified local read-only/hash-valid finals for G837, G838, G886, G887 and G888 rather than relying on conversational summaries.
3. Re-established the exact power ledger: top `Q=P^(1/2+o(1))`, `C=P^(2+o(1))`, `H~C^(1/2)`; G837/G887 already supplies the legal `Q^-1`; remaining target is a fixed `C^-delta` on the full-conductor one-dimensional quadratic trace.
4. Audited Valentin Blomer--Alexandru Pascadi, arXiv:2607.24311, current primary arXiv text. Read Theorem 1.1: arbitrary modulus `c`, bilinear Kloosterman form, explicit bound; introduction states square-root range saving `c^-1/32`. Classified as numerically strong but category-mismatched because G887 retains one common-`k` diagonal.
5. Audited Alexandru Pascadi, arXiv:2511.08445v2. Current record dated 2026-06-21 and notes revisions/minor corrections after referees. Abstract gives `c^-1/12` saving for products of two same-size primes in the square-root bilinear range. Same diagonal/nuclear-norm mismatch remains.
6. Audited Igor Shparlinski--Yixiu Xiao, arXiv:2601.10113v1, current primary HTML. Read the Salié/square-root identity (1.1), Type-I/II setup, and Theorem 2.2. This is prime-modulus and exploits genuine `m,n` variation; it does not give the moving-composite one-dimensional trace.
7. Audited Zihao Liu, arXiv:2505.09637. Its quadratic large-sieve framework averages a character/discriminant family; no pointwise fixed `(C,Delta)` consequence was promoted. G888's physical transversality/coefficient-coherence gate remains necessary.
8. Audited Rena Chu, arXiv:2501.12325. The theorem class is prime-modulus homogeneous-polynomial character sums over multidimensional boxes. Homogenizing `h^2-Delta` and fixing the second coordinate is a thin slice, and the physical conductor is composite; no direct attachment claimed.
9. Audited András Biró, arXiv:2604.11205v1. The current abstract explicitly makes the improved local square mean conditional on a twisted Linnik--Selberg-type conjecture for sums of Salié sums. This is treated as a negative interface datum, not as evidence that spectral methods are impossible.
10. Ran an additional 2026 half-integral-weight/spectral-reciprocity search. No current result surfaced with the exact fixed composite conductor / common-`k` / square-root trace interface. Irrelevant half-integral-weight congruence papers were not promoted.
11. Synthesized two sharp successor targets: (A) direct composite quadratic-polynomial Burgess/autocorrelation theorem with `C^-eta`, `eta>delta`; (B) diagonal-preserving/Schatten-2 version of the new bilinear Kloosterman technology avoiding the `C^(1/4)` rank/nuclear-norm tax.
12. First attempt to write the final in the preceding web turn failed with a local tunnel HTTP 502. Explicitly checked that `outputs/G954` remained absent, so no false completion was recorded.
13. On continuation, resumed/took over durable session `s_dd3dc780a935bacd48ab8c5c`, created `outputs/G954`, and wrote `RESULT.md` in small atomic chunks to avoid the previous transport failure.

## Evidence boundaries

- No sibling G951/G952/G953 unfinished final is used positively.
- All positive project dependencies named in RESULT were independently hash-checked locally.
- External papers are used as literature/interface facts, not silently promoted to the missing I30 theorem.
- No withdrawn source is used positively. Pascadi arXiv:2511.08445 is specifically read at current v2 rather than stale v1.
- No target averaging is used to replace the fixed Goldbach target.
- The physical Möbius/`kappa`/root-number signs are already downstream of inherited positivity; none is recreated or spent again.
- The DFI `q,r` resource is not counted twice: G887's `Q^-1` is treated as already spent before the residual `C^-delta` trace target.

## Final mathematical status

Current literature match for exact G887/G888 trace: **NOT FOUND**.

Closest new theorem: Blomer--Pascadi 2026 all-modulus square-root bilinear Kloosterman saving `c^-1/32`; stronger balanced-semiprime neighboring exponent `c^-1/12` in Pascadi v2. Both fail the one-count common-`k` input category under black-box rank-one transfer.

Sharp successor targets: direct composite polynomial-character trace theorem or diagonal-preserving Schatten-2 Kloosterman operator theorem.

I30: **OPEN**.
Binary Goldbach: **OPEN**.

## Completion validation

Final content scan found no accidental C0 control characters after repairing Python/LaTeX escape artifacts. Scope and secret scans were generated task-locally; RESULT was then frozen read-only and SHA-256 recorded. A final independent verification command is run after this write/freeze step.
