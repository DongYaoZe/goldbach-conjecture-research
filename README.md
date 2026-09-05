# Goldbach conjecture research notebook

This is a private, adversarial research notebook for experiments around the binary Goldbach conjecture. **The conjecture remains open.** Nothing in this repository should be read as a proof claim unless the relevant component is explicitly marked hostile-certified and its dependencies are satisfied.

## Maintained entry points

- `00_RESEARCH_PROTOCOL.md` -- fixed-target/adversarial proof discipline.
- `synthesis/PARENT_ROUTE_445_tapered_moment_and_full_prime_weight_ledger.md` -- current continuation: completed taper moment and full prime-weight ledger.
- `synthesis/PARENT_ROUTE_444_U1_buffered_Vaughan_and_projected_additive_uniformity.md` -- buffered physical U1 reduction and actual unit-projected coefficient.
- `synthesis/PARENT_ROUTE_443_source_transfer_and_robust_shrink_repair.md` -- complete declared-input source assembly and robust old-point scalar repair.
- `synthesis/PARENT_ROUTE_442_postpeak_independent_certificate_and_shrink_repair.md` -- independent post-peak coefficient certificate and explicit shrink repair.
- `synthesis/PARENT_ROUTE_441_wave38_maintained_frontier_and_manuscript_checkpoint.md` -- detailed inherited Wave38 frontier.
- `tasks/` -- child task packets and dispatch prompts.
- `outputs/Gxxx/` -- child artifacts (`RESULT.md`, `TRACE.md`, checkers, hashes, source notes).
- `synthesis/` -- parent integrations, route maps, theorem catalog, result genealogy, and open-theorem targets.
- `manuscripts/` -- arXiv-style writing-phase drafts and static validation report.

## Repository policy

The repository versions research-facing text, code, ledgers, and result hashes. Large downloaded/rendered primary-source caches under `outputs/` are intentionally kept local and ignored by Git. They are not deleted; provenance is preserved in the corresponding result/trace/source manifests.

Child outputs are append-only in spirit. Do not rewrite a frozen `RESULT.md`; supersede it with a later parent synthesis or a new child result. Blind-audit fences in task packets are part of the research record.

## Current status

Goldbach remains **OPEN**. Route443 assembles the two-Buchstab source insertion under explicit inputs and repairs the old a=1.75105467531 coefficient with margin >1.638481e-6. Route442's stronger a=1.750984 point has margin >4.0278e-6 and an assembled insertion argument; the new parent assembly awaits independent adversarial review.

Route444 gives the buffered asymmetric Vaughan reduction and unit-projected additive uniformity. Route445 completes the tapered-cutoff investigation: the long complementary second moment is M/D+O((M+Z1^2)/D^2), but its logarithmic gain is consumed by the prime weight. The lowest short-coefficient interval is treated exactly; its signed ratio energy and the full reciprocal covariance remain open. The active Goal continuation and new fine-step records U016--U026 are in `outputs/PARENT_2026-09-05_U1TAPER/NEXT.md` and `TRACE.md`.

Route441 retains the detailed full frontier. The project-wide theorem catalog is `synthesis/PROJECT_THEOREM_CATALOG_2026-09-03.md`, and the writing-phase entry point is `manuscripts/README.md`.
