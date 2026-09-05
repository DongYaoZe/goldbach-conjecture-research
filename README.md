# Goldbach conjecture research notebook

This is a private, adversarial research notebook for experiments around the binary Goldbach conjecture. **The conjecture remains open.** Nothing in this repository should be read as a proof claim unless the relevant component is explicitly marked hostile-certified and its dependencies are satisfied.

## Maintained entry points

- `00_RESEARCH_PROTOCOL.md` -- fixed-target/adversarial proof discipline.
- `synthesis/PARENT_ROUTE_442_postpeak_independent_certificate_and_shrink_repair.md` -- current continuation: independent post-peak coefficient certificate and explicit shrink repair.
- `synthesis/PARENT_ROUTE_441_wave38_maintained_frontier_and_manuscript_checkpoint.md` -- detailed inherited Wave38 frontier.
- `tasks/` -- child task packets and dispatch prompts.
- `outputs/Gxxx/` -- child artifacts (`RESULT.md`, `TRACE.md`, checkers, hashes, source notes).
- `synthesis/` -- parent integrations, route maps, theorem catalog, result genealogy, and open-theorem targets.
- `manuscripts/` -- arXiv-style writing-phase drafts and static validation report.

## Repository policy

The repository versions research-facing text, code, ledgers, and result hashes. Large downloaded/rendered primary-source caches under `outputs/` are intentionally kept local and ignored by Git. They are not deleted; provenance is preserved in the corresponding result/trace/source manifests.

Child outputs are append-only in spirit. Do not rewrite a frozen `RESULT.md`; supersede it with a later parent synthesis or a new child result. Blind-audit fences in task packets are part of the research record.

## Current status

Goldbach remains **OPEN**. Route434 is the maintained literature-dependent restricted theorem at exponent `1.75105467531`; the stronger `1.75103497` and `1.75099` results remain candidates pending independent hostile review. Route442 is the current continuation; Route441 retains the detailed full frontier. Route442 proves the real-coefficient point `1.750984` with explicit shrink payment, while its full restricted representation remains candidate/conditional; the older tiny-margin shrink bookkeeping is flagged for a separate review. The project-wide theorem catalog is `synthesis/PROJECT_THEOREM_CATALOG_2026-09-03.md`, and the writing-phase entry point is `manuscripts/README.md`.
