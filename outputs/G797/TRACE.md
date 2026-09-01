# G797 TRACE

Task: Bado 2026 provenance, status, version, and source-integrity audit.
Write scope: `outputs/G797` only.
Cutoff: 2026-09-01.

## Intake

1. Read `tasks/G797.md` and `00_RESEARCH_PROTOCOL.md`.
2. Read frozen `outputs/G771/RESULT.md` and `TRACE.md` only to identify the precise source G771 had located; treated G771's mathematical assessment as prior project evidence, not as a substitute for this provenance audit.
3. Enforced the task's fixed-target/sign cautions conceptually, but this child does not validate the mathematics of Bado from metadata.
4. No Lean/lake; no push; no writes outside `outputs/G797`.

## Exact source location

- Opened ResearchGate publication `412685441`, exact title *Restricted almost-prime representations in the binary Goldbach problem*.
- Confirmed DOI `10.13140/RG.2.2.17384.64003`.
- ResearchGate says `Preprint PDF Available`, `Public Full-text 1`, author-uploaded on 2026-08-19; document internal date is August 19, 2026.
- DOI resolver redirects to the same ResearchGate object and exposes full-text linkId `6a8576645c2ae2061e8f2192`.

## Registry / version checks

- Queried DataCite exact DOI; preserved raw JSON. It says `Preprint`, publisher `Unpublished`, `version=null`, no version relationships, state `findable`, created/registered/updated 2026-08-19.
- Queried DataCite media endpoint; empty media list.
- Queried Crossref exact DOI: 404. Queried Crossref by title; no exact Bado item was found.
- Queried arXiv API by exact title; zero results at 2026-09-01T02:39:38Z.
- Queried OpenAlex by DOI; one DataCite DOI location, no PDF URL, `is_accepted=false`, `is_published=false`, `is_retracted=false`.
- Ran targeted web queries for exact title/DOI plus arXiv, journal, revision, correction, and withdrawal terms. No distinct manifestation or notice was found.

## Copy/integrity check

- Located only one public full-text manifestation: the ResearchGate author upload. DOI is only an alias to it. DataCite/OpenAlex are metadata mirrors.
- Attempted direct byte retrieval of the exposed ResearchGate PDF into `outputs/G797/bundle`; ResearchGate rejected noninteractive retrieval with HTTP 403. Headless Chromium also received ResearchGate's temporary-unavailable page.
- Therefore no PDF-byte hash is claimed. This limitation is explicitly preserved.
- Froze raw machine-readable registry/query evidence and a canonical identity record. Generated `bundle/MANIFEST.sha256`.

## Conclusion

At the cutoff the exact source is a single ResearchGate author-uploaded preprint dated 2026-08-19, registered in DataCite as an unpublished preprint, with no recorded version chain and no located arXiv/journal/correction/withdrawal manifestation. This is a provenance/status conclusion only. Goldbach remains OPEN.

## Final freeze / validation / durable completion

- `bundle/MANIFEST.sha256` was generated over every preserved bundle evidence file except the manifest itself.
- UTF-8/control-character validation passed for all text evidence and task-owned Markdown files.
- `git diff --check -- outputs/G797`: clean.
- `git status --short -- outputs/G797`: only `?? outputs/G797/` in the task scope.
- Local Shell secret scan over `outputs/G797/**/*`: no findings.
- Pre-existing durable task `goldbach-g797-260901` was discovered in QUEUED state and bound to logical session `s_15db014c9c6fbe278ca3292b`; no duplicate task was created.
- Final `RESULT.md` SHA-256: `b2bd37cf77b1855996f64328327e76a855b60fe47346530608209ee567b5b250`.
- `RESULT.sha256` records that exact digest; post-freeze rehash matches and `RESULT.md` is Windows read-only.
- Official LWS completion returned durable status `completed`, generation 0, protocol revision 1, legacy state `COMPLETED`, with completion ref `sha256:b2bd37cf77b1855996f64328327e76a855b60fe47346530608209ee567b5b250`.
- The exact author-PDF byte hash remains deliberately **unasserted** because ResearchGate rejected direct byte retrieval with HTTP 403. No reconstructed or metadata-derived surrogate was mislabeled as a PDF hash.
