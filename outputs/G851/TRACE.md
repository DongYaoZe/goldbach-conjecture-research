# G851 TRACE — hostile duplicate of repaired Bado Proposition 4.5

Date: 2026-09-01  
Durable logical session: `s_df053b4d9e22f815103815f8`  
Task: `tasks/G851.md`  
Allowed write root: `outputs/G851` only.

## 1. Start / protocol gate

Read first:

- `00_RESEARCH_PROTOCOL.md`
- `tasks/G851.md`
- `CURRENT_FRONTIER.md`
- maintained frontier `synthesis/PARENT_ROUTE_405_wave34_partial_46of48_maintained_frontier.md`

The task requested a hostile duplicate of the repaired Bado Proposition 4.5, preferably auditing G850. At the initial and final dependency checks, `outputs/G850` did not exist. Therefore the packet's explicit fallback applied: independently reconstruct the same repairs from primary sources.

A durable Goal session and five-step plan were created: read, derive, write, validate, complete.

No Lean/lake and no push commands were used.

## 2. Dependency chronology

The frozen repair ledger G798--G804 and G808--G809 was read to collect candidate failure modes. Their RESULT hashes were independently recomputed before use.

Final relevant chronology:

- G824 was initially listed by the maintained frontier as unfinished; by G851's later dependency gate its `RESULT.md` was read-only and `RESULT.sha256` matched. It is unrelated to Bado and was not used.
- G830 had a `RESULT.md` and a blind-freeze artifact but still lacked `RESULT.sha256`; under G851's packet it remained excluded from positive evidence.
- G850 remained absent, so no repaired sibling proof was available to imitate.

This chronology is recorded because the G851 packet explicitly forbids positive use of unfinished G824/G830 at dispatch time unless they later become frozen/hash-valid before the dependency gate.

## 3. Repair ledger read

The following frozen results were read in full or in the sections needed for the repair map:

- G798: distribution-transfer hostile audit; fixed-residue interface, anatomy exponents, cutoff/copimality/tail/prime-power repairs.
- G799: independent Lichtman interface audit; exact source quantifiers, lower Type-II endpoint, coupled inequalities, neutral-unit issue.
- G800: double Heath–Brown polytope; lower Type-II endpoint, two-log gap, wrong truncation lemma.
- G801: one-count and sign chronology; positive freezing error and terminal support issues.
- G802: singular-series normalization and prime-power generic-kernel defect.
- G803: exact numerical endpoint audit (not used to prove Proposition 4.5 itself).
- G804: end-to-end repair gate.
- G808: adversarial failure search; same local defects independently found.
- G809: modern-source theorem interface audit.

The sibling ledger was treated as hostile/provisional guidance only. Positive theorem claims were re-read from primary Lichtman/Maynard source text.

## 4. Primary-source reconstruction

### Lichtman source

Local archive:

`literature/lichtman_2309.08522_source.tar`

SHA-256 recomputed:

`a9ddb5eb9b402aa9b934dfdf5cf8f347bea64dbd2c82b6dd58299ac144a8425f`.

Used `tar -xOf ... primesAPGold2.tex` and inspected the exact TeX around:

- Proposition 3.2 lines 516--529;
- Heath–Brown display lines 552--556;
- divisor-function lemma lines 647--658;
- separation lemma lines 666--680;
- Siegel–Walfisz-maintenance lemma lines 693--701;
- Proposition 5.2 lines 1176--1194;
- proof tail deletion lines 1273--1279;
- anatomy function / well-factorable support lines 1346 onward;
- modified Iwaniec weights lines 1627--1630.

Important primary-source confirmations:

1. Proposition 5.2 has `sup_{0<|a|<x^(1+eps)}`; growing fixed `a=N` is legal for local scale `x=N^(1+o(1))`.
2. Proposition 3.2 has `sup_{a!=0}`.
3. Lemma 4.3 only preserves Siegel–Walfisz after divisor truncation; it is not the tail estimate.
4. The proof of Proposition 5.2 explicitly uses the divisor-function lemma first to discard the tail, then normalizes to 1-bounded sequences.
5. Separation of coupled monomial inequalities is uniform in the residue.
6. Modified linear-sieve weights are well-factorable and keep the sieve bounds.
7. The anatomy function specializes exactly to the three-branch `vartheta(s)` used by Bado.

The TeX Heath–Brown display uses `(-1)^j`, which is globally reversed relative to the standard exact identity. G851 does not use that displayed sign; it uses the algebraically correct exact identity and records the source typo.

### Maynard source

Primary text copy:

`outputs/G38/maynard_2006.07088.txt`

SHA-256 recomputed:

`2e0df5ebe4d469cb8261ab9e167f46faa655ebfa81de7d88d48efb03614b2e48`.

Inspected Proposition 5.2 statement around text lines 364--381 and its proof around 834--871.

New G851 closure of the two-log gap:

- the proof first separates both large rough variables into arbitrary intervals;
- after fundamental-lemma manipulations it has two independent smooth factors;
- Maynard explicitly notes that one `log n1` only changes a smooth factor;
- applying the same modification to both smooth factors, or applying two-variable Abel summation to the arbitrary-interval estimate, gives a two-log corollary with only `log^2 x` cost.

This directly closes G800's double-Heath–Brown log interface without assuming an unstated distribution theorem.

## 5. Current-status checks

A targeted 2026-09-01 web status check was made for the modern sources.

- Lichtman arXiv:2309.08522 still exposes the 2023 manuscript; no correction/withdrawal/replacement affecting the used interfaces surfaced.
- Maynard arXiv:2006.07088 has the published AMS manifestation, Memoirs of the AMS 306 (2025), no. 1543; no correction/withdrawal affecting Proposition 5.2 surfaced.
- Bado's August-2026 item remains ResearchGate-indexed as a preprint/full-text item; no journal/corrigendum/withdrawal replacement surfaced in the targeted check.

The status search is provenance only. Mathematical statements used positively were checked from primary text, not search snippets.

## 6. Mathematical reconstruction

Fixed one adversarial sufficiently large even `N`. Set the local scale `x~rq` with `N/(log N)^K << x << N`.

Paper-used parameter domain:

`21/50 < rho < 1/2`,

`max(1/9,1-2rho) < s < 19/96`,

with fixed compact endpoint margins.

Define

`vartheta(s)=min((1+s)/2,(32-34s)/39,57/64-3s/2)`.

Choose source epsilon `e`, Heath–Brown threshold `eta=4e`, and

`vartheta_*(s)=vartheta(s)-20e`.

### Type-II split

For an isolated medium factor `U=x^nu`,

`4e <= nu <= 1/3-4e`,

choose

`Q1=x^(nu-2e)`,

`Q2=x^s`,

`Q3=x^(vartheta_*(s)-s-nu+2e)`.

Symbolic checks:

- `log_x Q1 >= 2e`.
- On `s<=19/96`, `vartheta(s)-s>=19/48`; hence `log_x Q3 >= 1/16-14e`.
- Lichtman condition 1 has margin `e`.
- condition 2 exponent is at most `1-36e`, versus required `1-8e`.
- after reserving `N^theta<=x^(theta+e)`, condition 3 exponent is at most `2-37e`, versus required `2-15e`.
- condition 4 has reserve `(23+36theta)e=(247/8)e` over required `2-15e`, for `theta=7/32`.

Thus the lower-Type-II endpoint gap is completely removed.

### Unit atoms

A new hostile bookkeeping issue was isolated: well-factorable factors may equal `1`, while Lichtman's `q~Q` convention does not place `1` in a `Q=1` dyadic interval. G851 repairs this by splitting `d_i=1` atoms before dyadic subdivision and suppressing that factor in the source proof. This can only relax inequalities.

### No-medium fallback

With threshold `eta=4e`, absence of a medium factor implies exactly one large factor from each prime expansion and at most ten small factors. Therefore

`M<=x^(40e)`.

The two large variables exceed `x^(1/3-4e)>x^(3e)`.

Total modulus exponent is at most `153/256-20e`. Lichtman Proposition 3.2 allows exponent

`(1-40e)(2/3-3e)`.

The exact margin is

`53/768 - (29/3)e + 120e^2`,

positive for small fixed `e`.

Because all prime factors of `d` lie below `Y<ell`, `ell=P^+(ell d)` and `(ell,d)->ell d` is injective. No restoration multiplicity appears.

## 7. Repair details hostilely checked

### Physical coprimality

Do not delete `(ell d,N)>1` after forming the discrepancy. Instead define `d|P_N(Y)` and expose only `ell not|N`. Then `(ell d,N)=1` physically and every source modulus factor inherits the support.

### Moving cutoff

Exact identity:

`S(A_ell,Y)-S(A_ell,ell)=E_{ell,Y}>=0`.

Since the layer is globally negative,

`-S(A_ell,ell)=-S(A_ell,Y)+E_{ell,Y}`.

The positive error is retained.

Elementary bound after dropping remaining sifting:

`#A_{ell p} << x/(ell p)+1`.

For short multiplicative packets of relative length `eta_B=(log N)^(-B)`, total freezing error over a dyadic `ell` range is

`O(eta_B x + eta_B Y^2)`.

Since `Y<=x^(19/96+o(1))`, the `Y^2` term is power-saving; choose `B` after final `A`.

No enhanced distribution input is used to justify freezing.

### Divisor tails

Use Lichtman divisor-function lemma / proof lines 1273--1275 to discard large divisor coefficients, normalize, then use Lemma 4.3 only for SW preservation.

### Double logs

Use arbitrary-subinterval source proof plus two-dimensional Abel summation / two smooth factors. Cost only fixed `log^2 x`.

### Coupled inequalities

Use Lichtman separation lemma before the distribution theorem. Cost is polylogarithmic and absorbed by increasing final `A`.

### Prime powers

Reject the generic bounded-kernel lemma. For the actual AP discrepancy, fixed-pair modulus sums are bounded by the divisor count of `uv-N` plus a polylog `sum 1/phi`. Proper prime powers therefore contribute

`(R^(1/2)Q + RQ^(1/2)) N^o(1)`.

The worst relative power saving on the paper-used range is at least `x^(-21/100+o(1))`.

## 8. Sign and one-count audit

The physical chronology retained in the repaired proof:

- one physical `r<=q` orientation;
- exact Buchstab initial-minus-layers identity;
- exposed `ell` is a first eligible prime and physically one-counted;
- freezing creates a positive error in the globally negative layer;
- lower-sieve signed coefficients remain signed through exact factorization;
- Heath–Brown/Möbius signs are kept until an error box is put behind an absolute discrepancy norm;
- after that absolute value the signs are never resurrected;
- `d=d1d3` and source dyadic factorizations are coefficient decompositions, not new physical counts.

No sign resurrection or double count was found in Proposition 4.5^R.

## 9. Finite diagnostics

Created `outputs/G851/CHECKER.py` using exact rational arithmetic plus a dense parameter grid. It checks the anatomy branch identities, Type-II source inequalities, Q1/Q3 positivity, no-medium fallback margin, and prime-power saving.

Command:

`python CHECKER.py | Tee-Object -FilePath checker.txt`

Output:

`G851 EXACT/EXPONENT DIAGNOSTICS PASS`

with:

- `theta 7/32`
- balance point `25/128`
- `vartheta_max 153/256`
- `min_vartheta_minus_s 19/48`
- representative `e=1/1000`, `C=20`, `eta=1/250`
- `D1_min_exponent 1/500`
- `D3_floor_exponent 97/2000`
- condition-2 margin `7/250`
- condition-3 margin `11/500`
- condition-4 margin `247/8000`
- fallback margin `47571/800000`
- prime-power fixed saving at least `21/100`
- `150851` grid cells checked.

Finite checking is diagnostic only; RESULT.md contains the symbolic proof.

## 10. Mathematical verdict before file freeze

Hostile result:

- printed Bado Proposition 4.5: **not certified verbatim**;
- independently reconstructed repaired Proposition 4.5^R: **PASS**;
- same paper-used exponent range survives;
- one additional local bookkeeping repair was added: unit atoms of well-factorable factors;
- no new fatal cell or source mismatch found;
- Goldbach remains OPEN.

## 11. Validation executed

Artifacts present before freeze:

- `RESULT.md`
- `TRACE.md`
- `SOURCE_AUDIT.md`
- `CHECKER.py`
- `checker.txt`

Text consistency checks passed for: fixed adversarial `N`, Goldbach OPEN status, G850 fallback chronology, Proposition 5.2/3.2 source interfaces, unit-atom repair, two-log repair, positive freezing-error sign, and no target averaging.

`CHECKER.py` compiled successfully (`PY_COMPILE_PASS`). The exact/grid diagnostic was rerun after writing RESULT and again returned `G851 EXACT/EXPONENT DIAGNOSTICS PASS` with the same margins and `150851` Type-II grid cells.

A first combined compile+grid validation with a 20-second tool allowance hit the execution timeout before producing output; it was rerun with a larger allowance and passed. This was a checker-runtime timeout, not a mathematical failure.

Scope validation from the repository root returned only

`?? outputs/G851/`

for this child. No write outside the assigned output directory was made by G851.

Python validation generated `__pycache__`; it was deleted before closeout.

Secret scan over `outputs/G851/**` returned zero findings.

## 12. Freeze / completion

`RESULT.md` was frozen read-only after the final content check. Final SHA-256:

`3a12773e7c60147f621f204856dac0af206bc7e659e10b2edef8c54a5d9ea988`

`RESULT.sha256` was written and independently re-read/recomputed; `HASH_MATCH=True`. The filesystem mode reported read-only (`0o100444`). Durable completion is performed only after the final output-tree/scope check below.
