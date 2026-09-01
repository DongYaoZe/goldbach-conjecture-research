# G851 SOURCE AUDIT

Cutoff: 2026-09-01.

This file records only sources used positively in G851's repaired Proposition 4.5^R. Frozen sibling outputs were used as a hostile defect ledger, not as substitutes for external theorem statements.

## 1. Jared Duker Lichtman

Title: *Primes in arithmetic progressions to large moduli, and Goldbach beyond the square-root barrier*  
Primary record: arXiv:2309.08522  
Primary local source archive: `literature/lichtman_2309.08522_source.tar`  
SHA-256: `a9ddb5eb9b402aa9b934dfdf5cf8f347bea64dbd2c82b6dd58299ac144a8425f`  
Main file: `primesAPGold2.tex`.

### Interfaces re-read directly

- TeX 447--454: Siegel–Walfisz definition.
- TeX 516--529: Proposition 3.2, divisor function in progressions; `sup_{a!=0}`, two large rough variables, `Q <= (x/M)^(2/3-3 eps)`, one-log extension.
- TeX 647--658: divisor-function/Shiu bound used for tail deletion.
- TeX 666--680: separation of coupled inequalities, explicitly uniform in the residue.
- TeX 693--701: divisor-value truncation preserves Siegel–Walfisz; it does not prove tail negligibility.
- TeX 1176--1194: Proposition 5.2; exact four factor inequalities, 1-bounded coefficient hypotheses, rough/SW short coefficient, support `(q_i,a)=1`, and `sup_{0<|a|<x^(1+eps)}`.
- TeX 1273--1279: actual tail-removal + normalization order in the proof before Proposition 5.2 is applied.
- TeX 1346--1375: well-factorable support and anatomy function.
- TeX 1627--1630: modified Iwaniec upper/lower linear-sieve weights retain sieve bounds and are well-factorable.

### Source-text sign note

TeX 552--556 displays the Heath–Brown coefficient with sign `(-1)^j`. The standard exact identity has the opposite global sign `(-1)^(j-1)`; the `k=1` specialization immediately detects the displayed reversal. G851 does not import the reversed display. The repaired proof uses the algebraically correct exact Heath–Brown identity and retains its Möbius signs until the discrepancy norm firewall.

### Current-status check

The arXiv primary record was checked again on 2026-09-01. The searchable primary record still exposes the 2023 manuscript; the targeted search did not surface a correction, withdrawal, or replacement version affecting the interfaces above. G851 therefore uses the exact archived source text and records the display-sign issue explicitly rather than silently treating it as corrected.

## 2. James Maynard

Title: *Primes in Arithmetic Progressions to Large Moduli II: Well-Factorable Estimates*  
Primary arXiv: 2006.07088  
Published: *Memoirs of the American Mathematical Society* 306 (2025), no. 1543.  
Primary text copy used: `outputs/G38/maynard_2006.07088.txt`  
SHA-256: `2e0df5ebe4d469cb8261ab9e167f46faa655ebfa81de7d88d48efb03614b2e48`.

### Interfaces re-read directly

- text 364--381: Proposition 5.2 statement, divisor function in arithmetic progressions, including the one-log extension.
- text 834--871: proof of Proposition 5.2. The proof first truncates the divisor-bounded coefficient, separates the two large variables into arbitrary intervals, converts both large rough variables into smooth factors, and notes that a logarithmic factor only adjusts the smooth factor.

### G851 two-log corollary

The proof architecture is symmetric in the two separated large variables after the fundamental-lemma step. Multiplying both by logarithms changes both smooth functions by fixed logarithmic derivative envelopes. Equivalently, the uniform arbitrary-interval estimate permits two-dimensional Abel summation. Therefore the same discrepancy estimate holds with `(log n1)(log n2)` at a fixed `log^2 x` cost.

This corollary is used only to close the two-log bookkeeping created by applying Heath–Brown separately to the two prime variables. No exponent is changed.

### Current-status check

The AMS primary publication record was checked on 2026-09-01 and confirms Memoirs volume 306 (2025), no. 1543. No correction or withdrawal affecting the quoted proposition was surfaced.

## 3. Idriss Olivier Bado

Title: *Restricted almost-prime representations in the binary Goldbach problem*  
Status at cutoff: August-2026 author preprint, ResearchGate-indexed as full-text available.

G851 does not use the preprint itself as an established theorem. It is the object being repaired/audited. A targeted 2026-09-01 status check did not surface a journal publication, corrigendum, or withdrawal replacing the August preprint.

Because `outputs/G850` was absent at the final dependency gate, G851 used the packet's fallback: independently reconstruct the repaired Proposition 4.5 from the frozen defect ledger and verify every positive modern theorem interface from the primary Lichtman/Maynard texts.

## 4. Frozen hostile-ledger inputs

These project results were used to identify candidate defects and test cells. Their mathematical claims were not substituted for primary external theorems.

- G798 RESULT SHA-256 `e4cba68cab215c864cf55637cce992abc1ff921121762d80f58bf4ed299442fd`
- G799 `008309f922ac73f2e2647e9f5f3be5e824c7e72f182e231238e28ec71a458b03`
- G800 `3b6bccab19a9b760ac8be755f33f4c6b63b65a90f7cbef859dd0751da2d81ac5`
- G801 `38352019420c6c5837286a8692ed228de181c33de5bbaf64e1865f80e622b289`
- G802 `e6535774dd57ab973894e5416cbdd3306cd30704e1e1c1e45c8aafb47220d7c1`
- G803 `1888019c85b1d582687239af7a9aaf6effe1367ab404ffbdcf9739a5d76511f8`
- G804 `59bfff1075c1686ff2ffa1ea9428495abe86aa7fe8f1d47cdd7428d43e90b446`
- G808 `50badacfbd3087acf7d1dfa2c612b591abfee07ca4ad923e6d5c920f2236e5a1`
- G809 `a37edfbcaaa8c73b6dece1c38d9db98e714a126bafef46a3943c9c241d271b98`

## 5. Excluded unfinished / unnecessary dependencies

At G851's final dependency gate:

- G824 had become frozen/hash-valid, but it belongs to M2 and is unused here.
- G830 still lacked `RESULT.sha256`; it was excluded from positive evidence.
- G850 did not exist; therefore the fallback reconstruction was mandatory.

## 6. Source-use classification

G851's final repaired proposition is best classified as:

`proved_lemma` **from explicitly stated literature inputs**, with the Lichtman preprint interfaces read directly and the Maynard divisor theorem backed by its published 2025 manifestation.

It is not a claim that Bado's printed Proposition 4.5 is source-correct verbatim, and it is not a proof of binary Goldbach.
