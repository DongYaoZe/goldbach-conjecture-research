# TRACE — G796 strict-blind baseline reconstruction

## Assignment

Task: `tasks/G796.md`.

Objective: independently reconstruct the baseline fixed-target upper coefficient for a balanced/"a-bad" semiprime subset, starting only from Runbo Li's published fixed-N `D_{1,2}` lower bound and primary Lichtman distribution / switching machinery; test whether `K0(a)=4(2-a-log(a-1))` emerges; freeze before any comparison with G771 / Route385 / Bado.

## Blindness log

Before the coefficient formula was derived and before RESULT drafting:

- did not open `outputs/G771`;
- did not open or search `Route385`;
- did not open or search the Bado preprint;
- did not intentionally consult any source identified as a derivative/synthesis of those items.

After the formula and one-count calculation had already been obtained, a generic web query whose purpose was to locate a Lichtman proposition returned a search-result snippet from another contemporary Goldbach manuscript.  That item was not opened, its lineage was not investigated, and none of its content was used.  Since ancestry is unknown, this is logged conservatively as an **accidental unclassified search-snippet exposure**.  No named prohibited source was opened and no comparison was performed.

## Protocol read

Read `00_RESEARCH_PROTOCOL.md` before writing outputs.  Observed: fixed adversarial N; literature provenance; no Lean/lake; no push; child writes only under `outputs/G796`; finite computations diagnostic only; Goldbach remains OPEN without complete audited proof.

## Source discovery and correction

Initially inspected `literature/runbo_li_2602.20917v6.tar`.  It is a different Runbo Li paper on primes in arithmetic progressions to large moduli, not the required fixed-N Chen/Goldbach paper.  It was rejected as the baseline `D_{1,2}` source.

Located the stored primary text/PDF of Runbo Li's fixed-target paper at:

- `outputs/G128/runbo_li_chen_2026.txt`
- `outputs/G128/runbo_li_chen_2026.pdf`

This was used only as a local copy of the primary paper; no G128 conclusion was imported.

## Runbo Li facts extracted

From the paper:

- title: *On Chen's theorem, Goldbach's conjecture and almost prime twins II*;
- `D_{1,2}(N)=|{p: p<=N, N-p=P2}|`;
- Theorem 1.1: `D_{1,2}(N) >= 1.9728 C(N)N/(log N)^2`;
- the proof's weighted sieve identity contains a separate factor `4 D_{1,2}(N)`, which was explicitly kept distinct from the eventual bad-semiprime sieve coefficient.

Current-status web check on 2026-09-01 found the journal version:

- Math. Reports 28(78) (2026), 1–2, 39–61;
- DOI `10.59277/mrar.2026.28.78.1.2.39`.

The journal first page was visually checked.  It confirms the title, publication details, definition of `D_{1,2}`, and the `1.9728` theorem.

## Lichtman primary source read

Local source archive:

`literature/lichtman_2309.08522_source.tar`, main file `primesAPGold2.tex`.

Exact loci recorded from the TeX:

- lines 271–284: Theorem `theorem:Factorable`, including the large-residue branch `|a|<x^(1+eps)` with level `(5-theta)/8-eps`;
- lines 1627–1630: Iwaniec modified weights `tilde lambda^±` have the same sieve bounds and are well-factorable;
- lines 1633–1643: Proposition `prop:lvlalpha1`, distribution estimate for those modified weights;
- lines 1648–1652: Section 7 states the actual sieve package: weighted sieve + Buchstab + positivity + Chen–Iwaniec switching + linear sieve, with remainders controlled by the preceding distribution proposition;
- lines 147–150: `Pi_a(x)=2 S_a x/(log x)^2`, with `S_a` identical to Runbo's `C(N)` at target `a=N`;
- lines 1878–1884: final global Goldbach upper bound `G(a) <= 3.39064 Pi_a(a)` from the optimized package.

Current arXiv check: `2309.08522` remains v1 (2023).  No withdrawal/correction was found.

Also checked current status of Lichtman's earlier primary linear-sieve paper:

- *A modification of the linear sieve, and the count of twin primes*, arXiv:2109.02851v2, revised 2024;
- published in Algebra & Number Theory 19 (2025), 1–38.

## Independent definition

For `1<a<2`, set

`beta = 1 - 1/a = (a-1)/a`.

For fixed even N define `B_a(N)` to count prime p for which

`N-p = q r`, q and r prime, `N^beta <= q <= r`.

The smaller prime factor q is canonical.  This ensures one physical semiprime = one q-cell off the square diagonal.

## Cell derivation

Write `q=N^t`, `beta <= t <= 1/2`, `X=N/q=N^(1-t)`.

Using the baseline (non-recursively-optimized) modified-linear-sieve / well-factorable / Chen–Iwaniec switching envelope on an averaged prime-q cell gives

`B_cell <= (4+o(1)) C(N) N sum_{q in cell} [1/(q log^2(N/q))]`.

The local q-singular correction `(q-1)/(q-2)=1+O(1/q)` has total lower-order effect because q>=N^beta.

Prime harmonic measure on a logarithmic cell is

`sum 1/q = dt/t + o(dt)`.

Since `log(N/q)=(1-t)log N`, the normalized density is

`4 dt / [t(1-t)^2]`.

No signed term survives into this positive cell integral.

## Analytic evaluation

`1/[t(1-t)^2] = 1/t + 1/(1-t) + 1/(1-t)^2`.

Antiderivative:

`log t - log(1-t) + 1/(1-t)`.

At `t=1/2`: value 2.

At `t=beta=(a-1)/a`:

- `beta/(1-beta)=a-1`;
- `1/(1-beta)=a`;
- value `log(a-1)+a`.

Therefore

`K0(a)=4[2-a-log(a-1)]`.

## One-count audit

1. q is chosen as min(q,r); nonsquare semiprimes appear once.
2. Half-open t-cells are disjoint.
3. q=r contributes O(sqrt(N)/log N)=o(N/log^2 N).
4. q|N forces prime p=q and is negligible.
5. The factor 4 is the baseline upper-sieve constant; it is not factor-order multiplicity and not Li's unrelated `4D_{1,2}` ledger multiplier.

## Diagnostic numeric check

A high-precision root solve (diagnostic only, not used to establish the formula) gives the unique solution of

`4(2-a-log(a-1)) = 1.9728`

as

`a = 1.769201854423471563027137715...`.

Also `K0(1.8)=1.692574205256839...`.

## Scope / claim boundary

The result upper-bounds only the explicitly defined balanced semiprime subset.  No theorem controlling the complementary semiprime population was established.  Therefore no Goldbach proof follows and none is claimed.

The RESULT was written before any prohibited comparison source was opened.  It is to be frozen read-only after validation and hashing.

## Freeze / completion validation

- `RESULT.md` SHA-256: `33b96003b023326fba3c3c0e47064c0f1fa5bd44cb62923cc0ca9605e77d6200`.
- `RESULT.sha256` written and re-read; recomputed hash matched (`HASH_OK`).
- `RESULT.md` set read-only before completion.
- First project secret scan over `outputs/G796/*`: zero findings.
- Scope check: G796 owns exactly `RESULT.md`, `TRACE.md`, `RESULT.sha256`; no tracked repository file was modified by this task. Other untracked sibling outputs observed in `git status` were concurrent/existing work and were not touched.
- No prohibited comparison was performed after freeze.
