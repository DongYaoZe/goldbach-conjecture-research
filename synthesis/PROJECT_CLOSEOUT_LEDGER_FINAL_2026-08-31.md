# Goldbach project closeout ledger — 2026-08-31

Administrative companion to `PARENT_ROUTE_221_project_closeout.md`. “Completed as superseded/deferred” means a durable workflow was intentionally retired by parent closeout; it does **not** mean the old mathematical task acquired a RESULT.

## A. Existing-artifact durable completions performed by this closeout

Directly completed from already-existing RESULT hashes during this parent run:

- G02, G10, G69, G103, G134, G182;
- G504 and G512;
- G505 after its RESULT landed.

Other newly landed wave19 children (G502, G503, G506, G507, G509, G513, G515, G517, G520, G521) were already durable-completed by their own worker by the time the parent attempted the same exact RESULT-based transition; the parent did not overwrite their existing completion refs.

## B. Historical tasks administratively completed as superseded

Using an explicit `superseded:file:synthesis/PROJECT_CLOSEOUT_LEDGER_2026-08-31.md#sha256=...` completion reference, the parent successfully retired:

`G40, G66, G68, G155, G292, G306, G307, G340, G373, G376, G411, G434`.

They have no fabricated child RESULT; Route221 is the reason for retirement.

## C. Historical superseded tasks still protected by unresolved LWS spawn fences

The parent attempted the same supersession transition but deliberately preserved exactly-once fences for:

`G64, G101, G102, G109, G110, G111, G113, G115, G124, G149, G163, G179, G192, G193, G194`.

Their registry rows may remain open/admin-stale even though Route221 no longer depends on them.

## D. Mathematical artifacts present but durable completion fenced

- G232 — RESULT exists; unresolved spawn `spawn_f16c1df7a4c34d79`, `RECONCILE_REQUIRED`; SHA-256 `E1B9C7132716C1384A533B4C1BF85257AA8B45346AC0750E92A381250C13326E`.
- G237 — RESULT exists; unresolved spawn `spawn_1a89a3df2dfc40d2`, `ARMED`; SHA-256 `64AAE901F2E9EDA1540CA703CEED4536499730158751521E02879B436C35D77E`.
- G254 — RESULT exists; unresolved spawn `spawn_174432bafa874f19`, `ARMED`; SHA-256 `26A1F024495EA98AC31BD74F0B5663AA4BD5D526B4E13D1047AFA1F5DFFAE635`.

Classification: **MATHEMATICALLY DELIVERED / ADMINISTRATIVELY FENCED**.

## E. Wave19 freeze

Delivered before Route221 freeze:

`G502, G503, G504, G505, G506, G507, G509, G512, G513, G515, G517, G520, G521`.

Not delivered at freeze and reclassified as deferred future research:

`G508, G510, G511, G514, G516, G518, G519`.

These missing rows target already-explicit U1/M1/M2/H4 theorem deficits. Route221 does not represent them as proved.

## F. Closeout invariant

The maintained project state is Route221. Historical superseded rows are archival; future work should restart only from an explicitly named live U1/M1/M2/H4/I30 theorem interface or from a newly hostile-certified candidate.

**Goldbach remains OPEN.**
