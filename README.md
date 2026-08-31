# Goldbach conjecture research notebook

This is a private, adversarial research notebook for experiments around the binary Goldbach conjecture. **The conjecture remains open.** Nothing in this repository should be read as a proof claim unless the relevant component is explicitly marked hostile-certified and its dependencies are satisfied.

## Maintained entry points

- `00_RESEARCH_PROTOCOL.md` — fixed-target/adversarial proof discipline.
- `synthesis/PARENT_ROUTE_234_wave20_late_return_correction_and_wave21_launch.md` — current maintained frontier after the 2026-08-31 Wave20 late-return correction / Wave21 launch.
- `tasks/` — child task packets and dispatch prompts.
- `outputs/Gxxx/` — child artifacts (`RESULT.md`, `TRACE.md`, checkers, hashes, source notes).
- `synthesis/` — parent integrations and route maps.
- `audit/` — finite checks and activity/audit utilities.
- `claims/` — structured correction/claim notes.
- `literature/` — local primary-source cache; retained on disk but ignored by Git.

## Repository policy

The repository versions research-facing text, code, ledgers, and result hashes. Large downloaded/rendered primary-source caches under `outputs/` are intentionally kept local and ignored by Git. They are not deleted; provenance is preserved in the corresponding result/trace/source manifests.

Child outputs are append-only in spirit. Do not rewrite a frozen `RESULT.md`; supersede it with a later parent synthesis or a new child result. Blind-audit fences in task packets are part of the research record.

## Current status

Goldbach remains **OPEN**. The maintained frontier isolates hostile-certified component deletions, parent-checked candidates, and live fixed-target theorem deficits; see Route234 for the exact distinction.
