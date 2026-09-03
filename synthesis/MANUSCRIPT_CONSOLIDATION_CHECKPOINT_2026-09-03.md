# Manuscript consolidation checkpoint — 2026-09-03

## Scope

This checkpoint closes the writing/consolidation action requested after Wave38. It changes no mathematical status beyond Routes434--441 and dispatches no new child wave.

## Maintained mathematical status

- Binary Goldbach: **OPEN**.
- Maintained restricted theorem: Route434 / exponent `1.75105467531`.
- Candidate stronger restricted points: G1026 `1.75103497`, G1032 `1.75099`; both remain unpromoted pending independent hostile review.
- Canonical U1/M2/H4/I30/M1 frontiers: Routes436--440.
- Canonical full mathematical frontier: Route441.

## Durable project-wide consolidation files

- `synthesis/PROJECT_THEOREM_CATALOG_2026-09-03.md` — theorem/component/no-go/candidate/open-target catalog.
- `synthesis/PROJECT_RESULT_GENEALOGY_2026-09-03.md` — supersession and repair genealogy.
- `synthesis/PROJECT_OPEN_THEOREM_TARGETS_2026-09-03.md` — compressed successor theorem list.
- `synthesis/PROJECT_ROUTE_INDEX_2026-09-03.csv` — machine-readable route index.

## Manuscripts

- `manuscripts/goldbach_exploration_2026/main.tex` — long exploration/synthesis paper.
- `manuscripts/restricted_goldbach_2026/main.tex` — focused Route434 restricted-Goldbach theorem paper.
- `manuscripts/structural_goldbach_barriers_2026/main.tex` — structural reductions, component theorems, and barrier/no-go paper.
- `manuscripts/README.md` — manuscript set index and status discipline.
- `manuscripts/STATIC_CHECK_REPORT_2026-09-03.md` — source-level static checks.

## Build policy

No local TeX compilation was performed, by explicit instruction. Static checks passed for balanced TeX environments and braces, all local cleveref/ref labels, all explicit bibliography keys, duplicate labels/keys, unresolved TODO/FIXME/TBD/PLACEHOLDER markers, and unexpected control characters.

## Repository closeout policy

The commit for this checkpoint is deliberately scoped to:

- Routes434--441 and the project consolidation/index files;
- `CURRENT_FRONTIER.md` and `README.md` pointer updates;
- `manuscripts/`.

Unrelated active/untracked child outputs, G849 mutations, activity logs, source caches, and stray working files are not part of the manuscript closeout and must remain unstaged.

## Next action

No Wave39 is preregistered or dispatched. Any return to theorem-gate exploration begins only after a separate explicit instruction; the obvious candidates for later independent hostile review are G1026 and G1032.
