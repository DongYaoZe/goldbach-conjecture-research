# G797 RESULT — Bado 2026 provenance / version / source-integrity audit

Cutoff: **2026-09-01**.  
Verdict class: **source/status audit only**.  
Mathematical status: Bado remains a **candidate_breakthrough preprint source**, not verified literature. **Goldbach remains OPEN.**

## 1. Exact object identified

The preprint found by G771 is unambiguously:

> Idriss Olivier Bado, *Restricted almost-prime representations in the binary Goldbach problem*, ResearchGate publication **412685441**, DOI **10.13140/RG.2.2.17384.64003**, author-uploaded **19 Aug 2026**.

ResearchGate's current page labels it **Preprint PDF Available**, says **Public Full-text 1**, and states that the content was uploaded by Idriss Olivier Bado on **2026-08-19**. The document text itself is dated **August 19, 2026**. The DOI resolver lands on the same ResearchGate publication and exposes linkId `6a8576645c2ae2061e8f2192`.

This matches G771's source identity exactly.

## 2. Current publication/status ledger

The strongest machine-readable status evidence is DataCite, which is the DOI registry for this ResearchGate DOI. Its exact-DOI record says:

- resource type: **Preprint**;
- publisher: **Unpublished**;
- DOI state: **findable**;
- `version = null`;
- no `versions` or `versionOf` relations;
- DOI created `2026-08-19T09:25:05Z`, registered and last updated `2026-08-19T09:25:06Z`;
- no content URL/media object registered.

OpenAlex independently indexes the DOI with publication date `2026-08-19` but has only **one location**, the DOI landing page; it reports no PDF URL, `is_accepted=false`, `is_published=false`, and `is_retracted=false`. Crossref has no record for the exact DOI (HTTP 404), as expected for this DataCite/ResearchGate DOI.

**Status conclusion:** at the cutoff this is still an **unpublished author preprint**, not an accepted/published journal article.

## 3. arXiv / journal / revision / correction / withdrawal search

An exact-title arXiv API query performed at `2026-09-01T02:39:38Z` returned **0 results**. Exact-title/DOI/author searches for journal publication, revised versions, corrections, and withdrawal/retraction notices rediscovered the same ResearchGate item but no distinct manifestation. DataCite's version relations are empty and its metadata has not changed since registration day.

Therefore, **no arXiv version, journal publication, registered revision, correction, or withdrawal was located as of 2026-09-01**. This is a high-confidence cutoff statement based on the named registries/searches, not a claim that an unindexed private submission cannot exist.

## 4. Available-copy comparison

Only **one public full-text copy** was located: ResearchGate's author upload. The DOI URL is an alias/redirect to that same copy, not an independent version. DataCite and OpenAlex are metadata records, not full-text copies. Their core identity fields agree with ResearchGate: same author/title/DOI/year/date and preprint/unpublished status.

So there is currently **no second public PDF to diff** for textual changes. If an arXiv/journal/revised PDF later appears, it must be treated as a new version and compared against the frozen G797 ledger before downstream use.

## 5. Hash and source-integrity limitation

G797 attempted to fetch the exact ResearchGate PDF bytes from the author-upload URL corresponding to linkId `6a8576645c2ae2061e8f2192`. ResearchGate returned **HTTP 403** to noninteractive retrieval; a headless browser was also served ResearchGate's temporary-unavailable page. The external web retrieval layer can parse the full text from the landing page but does not expose the underlying PDF bytes.

Accordingly, **no PDF-byte SHA-256 is asserted**. Inventing or hashing a reconstructed PDF would defeat the purpose of a source-integrity audit.

Instead, `outputs/G797/bundle/` freezes raw DataCite/arXiv/OpenAlex/Crossref query responses, the exact ResearchGate identity (publication id + DOI + linkId + dates/status), and protocol/task snapshots. `bundle/MANIFEST.sha256` hashes every preserved evidence file. This gives downstream auditors a stable evidence bundle and makes the one remaining gap explicit: an authenticated/manual retrieval is still required if one wants the exact author-PDF byte hash and future silent-replacement detection.

## 6. What this does — and does not — establish

This audit establishes provenance and current source maturity. It **does not validate the mathematics** of the claimed `(1+1.768)` theorem. Metadata freshness, DOI registration, and author upload are not mathematical peer review. The project should continue to classify Bado's theorem as `candidate_breakthrough` until the custom analytic steps survive independent hostile audits and/or a trustworthy revised/refereed source appears.

## 7. Frozen downstream rule

For future children importing Bado 2026:

- identify it by ResearchGate publication `412685441` and DOI `10.13140/RG.2.2.17384.64003`;
- record the source date `2026-08-19`;
- state that the cutoff-status is **unpublished preprint, one public full text, no registered version chain**;
- do not silently substitute any later copy; compare version/date/hash first;
- do not treat provenance metadata as proof validation;
- if exact PDF bytes are later obtained, append their SHA-256 to this ledger rather than rewriting the original cutoff record.

**Final conclusion:** G771's provenance claim is confirmed and sharpened. The exact Bado source is a single author-uploaded ResearchGate preprint from 19 Aug 2026, DataCite-registered as unpublished, with no located arXiv/journal/revision/correction/withdrawal through 1 Sep 2026. The source bundle is frozen, but the exact ResearchGate PDF-byte hash remains an explicitly documented retrieval gap.
