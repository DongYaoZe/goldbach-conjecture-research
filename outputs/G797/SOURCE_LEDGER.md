# G797 SOURCE LEDGER — Bado 2026

Cutoff: 2026-09-01 (status checks performed around 02:35–02:45 UTC).

## Canonical identity

- **Author:** Idriss Olivier Bado.
- **Title:** *Restricted almost-prime representations in the binary Goldbach problem*.
- **ResearchGate publication id:** `412685441`.
- **DOI:** `10.13140/RG.2.2.17384.64003`.
- **Canonical ResearchGate page:** `https://www.researchgate.net/publication/412685441_Restricted_almost-prime_representations_in_the_binary_Goldbach_problem`.
- **DOI resolver:** `https://doi.org/10.13140/RG.2.2.17384.64003`.
- **ResearchGate full-text linkId exposed by DOI redirect:** `6a8576645c2ae2061e8f2192`.
- **Date:** ResearchGate says all author content on this record was uploaded **2026-08-19**; the document itself is dated **August 19, 2026**.

## Status / version evidence

### ResearchGate
The canonical page currently labels the item **Preprint PDF Available** and displays the generic warning that preprints/early-stage research may not have been peer reviewed. It says **Public Full-text 1** and identifies the content as uploaded by the author on 2026-08-19. No separate revision label, correction notice, or withdrawal notice is displayed on the record.

### DataCite (primary DOI registry for this DOI)
Raw response preserved as `bundle/datacite_doi.json`. It records:
- `resourceType = Preprint`, `resourceTypeGeneral = Text`;
- `publisher = Unpublished`;
- `version = null`;
- empty `versions` and `versionOf` relationships;
- `state = findable`;
- created `2026-08-19T09:25:05Z`, registered/updated `2026-08-19T09:25:06Z`;
- no `contentUrl`; media endpoint returns an empty data list.

The exact DOI returns 404 from Crossref, which is consistent with this being a DataCite/ResearchGate DOI rather than a Crossref-registered journal object.

### arXiv
Raw exact-title Atom query is preserved as `bundle/arxiv_title.xml`. At `2026-09-01T02:39:38Z` it reports `opensearch:totalResults = 0`. Therefore no exact-title arXiv record was located at the cutoff.

### OpenAlex
Raw DOI-level record preserved as `bundle/openalex_doi.json`. OpenAlex identifies a single DOI location (`locations_count=1`) and reports `is_accepted=false`, `is_published=false`, `pdf_url=null`, `is_retracted=false`, and `indexed_in=[datacite]`. It supplies no alternate journal/repository location.

### Targeted web/status search
Exact-title, DOI, author+title, and correction/revision/withdrawal/journal queries were run. They rediscovered the same ResearchGate record (including through Runbo Li's ResearchGate citation graph) but no arXiv version, journal publication, correction, retraction/withdrawal, or distinct public copy. This is evidence at the stated cutoff, not a logically exhaustive proof of nonexistence on the entire web.

## Copy comparison

Only one public full-text manifestation was located: the author-uploaded ResearchGate record. The DOI resolver redirects to that same object, not to a second copy. DataCite and OpenAlex are metadata/index records, not alternative full-text versions. Their identity fields agree on author, title, DOI, year/date, and preprint/unpublished status.

Hence there are **no two independent full-text copies to byte-compare** in the located source set. A later hostile audit should treat any future arXiv/journal/revised PDF as a new manifestation and compare it against this identity ledger before importing mathematical claims.

## Hash / integrity policy

A direct byte fetch of the ResearchGate PDF from the exposed author-upload link was attempted with a browser user agent and referer-style URL but ResearchGate returned HTTP 403; the web retrieval layer also refuses direct PDF fetch while still parsing the full text from the landing page. Consequently **G797 does not invent a PDF hash**.

Instead this bundle freezes and hashes:
1. the DOI-registry response (`datacite_doi.json`),
2. the DataCite media response (`datacite_media.json`),
3. the exact-title arXiv zero-result query (`arxiv_title.xml`),
4. Crossref title-search response (`crossref_title.json`),
5. OpenAlex title/DOI responses (`openalex_title.json`, `openalex_doi.json`),
6. `researchgate_identity.txt`, containing the canonical publication id/DOI/linkId/date/status,
7. the assignment and protocol snapshots.

Their SHA-256 hashes are recorded in `bundle/MANIFEST.sha256`. These hashes detect drift in the preserved evidence, but **they are not a substitute for the missing author-PDF byte hash**. If an authenticated/manual retrieval later obtains the PDF, its exact SHA-256 should be appended to the ledger without overwriting this record.

## Downstream hostile-audit rule

Treat the Bado result as a **fresh author preprint / candidate_breakthrough source**, not as peer-reviewed literature. Metadata confirms provenance and current status only; it does not validate any theorem. Any positive use still requires independent mathematical verification of the relevant statements and their cited primary inputs.
