# Repository layout and archival policy

## Stable research core

The following are intended to be version-controlled:

- protocols and top-level documentation;
- `tasks/*.md`, prompt wrappers, and batch manifests;
- `outputs/Gxxx/{RESULT.md,TRACE.md,PROVISIONAL.md,SOURCES.md,*.sha256}`;
- child-owned checkers and small machine-readable ledgers needed to reproduce algebra/exponent checks;
- `synthesis/*.md`;
- `audit/` and `claims/` research notes.

## Local cache, retained but not version-controlled

Large downloaded or rendered primary sources under `outputs/` (`sources/`, PDFs, images, archives, compressed source bundles), together with the standalone `literature/` source-cache tree, are retained locally but ignored by Git. This avoids duplicating public literature and keeps Git history focused on the notebook's own reasoning.

Nothing is destructively removed by this policy. If a local source cache is important for reproducibility, its bibliographic identity, URL/arXiv identifier, theorem location, and/or SHA-256 should be recorded in `TRACE.md`, `SOURCES.md`, or the relevant result.

## Frozen artifacts

A child `RESULT.md` that has been frozen/read-only and hashed is treated as immutable evidence. Parent synthesis files may reinterpret, demote, promote, or supersede its mathematical status without rewriting the child artifact.

## Historical snapshots

Parent route files are historical records. A later maintained route may supersede an earlier closeout/frontier without deleting it. At the current checkpoint, Route227 supersedes Route221 as the maintained frontier.

## Active children

Never stage or commit a child output directory while that child is still running. Commit task packets freely; commit the output only after its frozen result is complete.

