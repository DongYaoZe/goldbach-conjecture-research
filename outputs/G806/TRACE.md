# G806 TRACE

## 2026-09-01T10:51:08.5301417+08:00 — intake and primary-source localization
- Read tasks/G806.md and 00_RESEARCH_PROTOCOL.md; assignment is hostile source-level audit of Runbo Li's published 2026 lower bound, fixed adversarial even N, with writes confined to outputs/G806.
- Started durable logical session s_071d4f0ff7c26a8bea7b55b1 and Goal plan.
- Located formal publication: Runbo Li, On Chen's theorem, Goldbach's conjecture and almost prime twins II, Mathematical Reports 28(78) (2026), no. 1-2, 39-61, DOI 10.59277/mrar.2026.28.78.1.2.39; cached official journal PDF.
- Identified matching arXiv record as 2405.05727 v4 (2025-05-31), not the unrelated 2602.20917 paper; cached v4 source plus ancillary Mathematica files.
- Read theorem/definitions directly: P_r means at most r prime factors counted with multiplicity; D_{1,2}(N)=#{p<=N prime: N-p=P_2}; C(N)=prod_{p|N,p>2}(p-1)/(p-2) prod_{p>2}(1-1/(p-1)^2); theorem is for sufficiently large even N.
- Read weighted-sieve Lemma 3.1 and proof terminus. Physical coefficient/sign ledger is 3S1+S2-2S3-S4-S5-S6-S7+S8+S9+S10-2S11-S12-S13-S14-S15, plus O(N^(10.49/11.49)); final displayed aggregate is 7.8912, hence 1.9728 after division by 4.
- Cached Lichtman arXiv:2309.08522 primary source. Its prime-AP estimates include uniformity in residue 0<|a|<x^(1+eps), so the Goldbach specialization x=N,a=N is fixed-N compatible rather than a target-average substitute.
- No sibling RESULT/TRACE conclusions have been used as positive evidence.

## 2026-09-01T11:19:41.417248+08:00 — hostile audit completed
- Cross-checked the official 2026 journal PDF against arXiv:2405.05727v4 and preserved v3 source explicitly cited by v4. No corrigendum, erratum, retraction, or withdrawal was located in targeted status checks.
- Verified fixed-target semantics: the theorem is for each sufficiently large even N; P_2 means at most two prime factors counted with multiplicity; D_{1,2} counts the distinguished prime p once; C(N) is the standard Chen/Goldbach singular-series factor.
- Read Wu 2008 Lemma 2.2 from primary TeX. For kappa1=1/11.49 and kappa2=1/6.18, checked kappa1>=1/18, kappa2>kappa1, 3*kappa1+kappa2<1/2, and 3*kappa1-kappa2<1/6. Li's split S_i ledger preserves Wu's physical signs.
- Read Lichtman's arXiv:2309.08522 source. Its large-residue estimate is uniform for 0<|a|<x^(1+eps), and Lichtman's own Goldbach deduction sets x=a. Therefore Li's specialization x=N, a=N is fixed-N compatible, not target averaging.
- Checked Li's r=0 level 19101/32000=0.59690625 against Lichtman's endpoint 153/256=0.59765625; gap is 0.00075.
- Audited switched product-of-primes distribution against Lichtman's sequence-general Type-II and double-divisor propositions. Exact Li wording is not a verbatim numbered Lichtman theorem, but the required form follows by grouping prime-indicator factors and the same one/two-large-factor cases used in Lichtman's prime proof.
- Cross-checked Wu H/h saving-table values embedded in Li's Mathematica notebook and their monotonicity/direction.
- Extracted raw notebook outputs S1..S15 and independently recombined the exact physical sign ledger. Raw final coefficient is 1.9728182870748967. Recombination from paper-rounded conservative constants is 1.9728165. All theorem-critical displayed roundings are in the safe direction.
- Numerical caveat: the reserve above 1.9728 is only about 1.83e-5; ancillary calculations use ordinary Mathematica NIntegrate, with some high-dimensional terms at WorkingPrecision->8, and no interval/error certificate was found. Thus G806 classifies 1.9728 as a verified published literature baseline, not an internally re-proved decimal inequality.
- Wrote self-contained outputs/G806/RESULT.md. Goldbach remains OPEN.

## 2026-09-01T11:20:14.130797+08:00 — protocol validation
- Scope validation: `git diff --check -- outputs/G806/RESULT.md outputs/G806/TRACE.md` returned clean; `git status --porcelain -- outputs/G806` identifies only the owned G806 subtree; recursive resolved-path check found no path escape outside outputs/G806.
- Workspace contains unrelated dirty/untracked sibling outputs and task files; they were treated as informational only and were not modified by G806.
- Secret scan over outputs/G806 returned zero findings.
- Next mechanical steps: rerun final secret scan after this TRACE append, freeze RESULT.md read-only, write RESULT.sha256, verify hash/read-only state, then finish Goal plan and durable session.

## 2026-09-01T11:20:45.475756+08:00 — freeze and hash
- Set outputs/G806/RESULT.md read-only.
- SHA-256 verified: `0d6ed2dfd8fe9c4889eb60778fdb1ea609b0f417217f789bbe5a2a9da00d23cf`.
- Wrote outputs/G806/RESULT.sha256 as `0d6ed2dfd8fe9c4889eb60778fdb1ea609b0f417217f789bbe5a2a9da00d23cf  RESULT.md`.
- Read-only state and hash-file match were rechecked successfully.

## 2026-09-01T11:22:40.066199+08:00 — durable completion
- Goal plan a3f284c535b246feba25d17c07f94179 finished with all five steps completed.
- Durable logical session s_071d4f0ff7c26a8bea7b55b1 marked completed.
- Final downstream classification: `literature_verified_structure / numeric_decimal_not_independently_certified`.
