# G949 TRACE — hostile audit of G887 full-Q I30 factorization

Date: 2026-09-01  
Durable task label: `goldbach-g949-260901`  
Logical session: `s_8b8eeb0611f8424e77fd7034`

## T00 — assignment and fences

Read `tasks/G949.md` and `00_RESEARCH_PROTOCOL.md` before substantive work.

Task: hostile-audit G886/G887, specifically the repaired Gauss/product-character factorization, Hilbert-valued weighted-`q` step, coherent cusp recombination, source-width cancellation, and no double-spending of the DFI phase; promote or repair the claimed full `Q^{-1}` I30 channel restoration.

Hard fences retained:

- one fixed adversarial sufficiently large even target `N`;
- no Goldbach-target averaging;
- no reuse of physical Möbius/`kappa`/root-number signs after inherited positivity;
- no Lean/lake;
- no push;
- writes only under `outputs/G949`.

A durable logical session was started. The first attempt to create a Goal plan returned a transient 502; the session progress record was still updated. On continuation the session was resumed with takeover and a four-step Goal plan was created successfully.

## T01 — G886/G887 read and initial structural audit

Read full frozen/hash-valid `outputs/G886/RESULT.md`, `outputs/G887/RESULT.md`, and `outputs/G887/TRACE.md`, plus both checkers.

Initial surviving claims:

1. G886 repairs the old schematic `Delta_{r,r',d}` notation: on a fixed repaired clean `O x O` cell, Route344/G684 does not put `r,r'` into the orbital slopes; the clean discriminant is cell-dependent `Delta=4AB`.
2. The common DFI residues remain in the scalar DFI/Gauss coefficient.
3. Fixed cusp numerators restrict the ordinary root set; only coherent summation of the whole cusp packet restores the unrestricted quadratic-discriminant character.
4. Source width cancels from the material-frequency denominator but remains present in source normalization and index dilation.
5. G887 factors the common `r` coefficient before the new positive norm and inserts the full downstream common-`k`/discriminant vector into G837's Hilbert-valued weighted-`q` estimate.

These points were provisionally classified as structurally sound.

## T02 — audit of G837, G684, G792

Read frozen/hash-valid:

- `outputs/G837/RESULT.md`;
- `outputs/G684/RESULT.md`;
- `outputs/G792/RESULT.md`.

G837 proves exactly

`|R_q(d;psi)|^2 <= (q,d)/q`

for `d != 0`, the dyadic divisor bound

`sum_{q~Q}|R_q(d;psi_q)|^2 << tau(|d|)`,

and the vector-valued estimate

`E_Q << P^o M sum_{q,a,d,k} ||X_{q,a}(d,k)||^2`.

The proof is Cauchy in the still-coherent `(q,a)` index after the exact `r` transform. It allows arbitrary downstream `q,d,k`-dependent Hilbert vectors. Therefore it really can keep common `k`, both repaired spectra, cusp labels and the later discriminant transform inside the payload.

G837 also contains its own sharpness model: a single principal-character channel `q0|d` has `|R_{q0}(d;1)| asy 1`. Thus the weighted-`q` theorem has no uniform extra negative `P` power relative to its diagonal input Hilbert mass.

This sharpness fact became the central hostile guardrail for G949.

G684 was also rechecked for the repaired one-side formula. Its exact normalized Gauss coefficient is

`A_v(chi;eta r)=bar chi(eta r) tau_v(chi)/phi(v)`.

After this coefficient is extracted, the character-wise generalized-cusp vector contains no `r`. Its source-normalized form still carries exact `sqrt(w_chi)` and index `w_chi k`.

G792 was checked to ensure the common physical base `k` is a genuine one-count object and that the nonseparable DFI pair test keeps the common residue until positivity. No old sign is revived.

## T03 — normalization ancestry and the possible double-credit issue

Read frozen/hash-valid G743/G748 and then G749.

G743/G748 already use the same common-`r` product-character transform, together with physical `d` valuation density and `p^e||q` cell density, to re-certify that Route344's repaired character/cusp/width packet does not force a new positive fixed power into the hostile physical `P^6` ledger.

G749 then gives the exact global qualification:

- the local p-adic normalization is sound;
- if `q` is first split positively, one may pay a `Q` factor;
- therefore future work must retain common `q,r,d` or prove an equivalent weighted-`q` estimate before positive separation;
- if a true full `q` gain `Q` is later available, top scale would still need `P^(2 delta)` from common-`k` geometry.

G837 supplies the missing **weighted-q no-extra-Q interface** requested by G749. The hostile question became whether this proves only that the repaired `P^6` baseline can be retained without a new `Q` debt, or whether it additionally proves `P^6 -> P^6/Q`.

## T04 — decisive Hilbert-space calibration audit

Write the G837 theorem as

`E_Q <= P^o M D_Q`,

where

`D_Q = sum_{q,a,d,k} ||X_{q,a}(d,k)||^2`.

Blind positive q-Cauchy gives instead a majorant of schematic size

`Q M D_Q`.

Therefore G837 improves **that particular blind majorant** by a factor `Q`.

However the hostile physical raw energy `P^6` is an independently certified bound on the already-recombined physical I30 object. The frozen ancestry does not identify it with `Q M D_Q`, nor does it prove

`M D_Q <= P^6/Q`.

Hence the implication

`E_Q <= P^6/Q`

requires an additional calibration theorem. The one-active-principal-`q` sharpness model proves that no such implication can hold for arbitrary Hilbert payloads merely from G837.

This yields the final repair:

- **PASS:** weighted-q coherence removes a blind positive `Q` tax at the product-character layer;
- **NOT PROVED:** an absolute `Q^{-1}` physical saving relative to the hostile `P^6` baseline.

This also resolves the double-spending question. The DFI phase is used once structurally, legally, before positivity. But its exponent credit cannot be counted once to re-certify the repaired `P^6` normalization and then automatically counted again as `P^6/Q` without a new baseline comparison.

## T05 — hostile finite diagnostic

Created only under `outputs/G949`:

- `CHECKER.py`;
- `CHECKER.txt`.

An initial PowerShell command used `&&`, which this shell configuration rejected. It was rerun using PowerShell-compatible sequencing; no mathematical conclusion depended on the failed command.

Final checker output:

```text
PASS one-active-q sharpness: no unconditional absolute Q^-1 follows from G837
PASS distinction: Bessel removes blind q-Cauchy factor but needs baseline calibration
PASS coherent cusp recombination is one-count and restores unrestricted unit roots
PASS repaired width does not inflate the material discriminant conductor
PASS logical guardrail: Q^-1 physical calibration is an additional theorem
G949 HOSTILE CHECKER PASS
```

The checker tests:

1. one active principal `q` can saturate G837 up to constants;
2. G837 can nevertheless improve a blind q-Cauchy majorant by factor `Q`;
3. cusp numerators form a disjoint one-count partition of ordinary units in representative exact CRT models;
4. source width cancels from the material-frequency denominator;
5. `E<=D_Q` and an unrelated raw bound do not logically imply `E<=raw/Q`.

Finite checks are diagnostic only.

## T06 — direct primary Drappeau source audit

Directly read local primary TeX

`outputs/G56/drappeau_src/divtm-siegel.tex`

with SHA-256

`871f1f293d2a72d940e8660804ff000b2a64de87d0098ba2aafcb5eccf69b763`.

Inspected the source around:

- `eq:expr-Saa`;
- `eq:Saa-cond-delta`;
- `eq:Saa-cond-alpha`.

The printed same-cusp lemma states that for cusp `u/w` at level `q`, the source modulus family is

`c = gamma q/(w,q/w)`

and prints the exact congruence restrictions on `delta` and `alpha` used in G684/G887.

Under the repaired substitution

`q = L = S*dchi`, cusp denominator `w_source=S`, `g=(S,dchi)`, `w_chi=dchi/g`,

the source modulus becomes

`c = gamma*S*w_chi`.

For material indices `w_chi*k,w_chi*k`, the common physical `k` therefore sees denominator `gamma*S=c/w_chi`. This directly certifies width cancellation at the material discriminant conductor.

Current web status was checked on 2026-09-01. The arXiv record `1504.05549` is v4, last revised 2016-12-11, with journal reference *Proc. London Math. Soc.* 114 (2017), 684--732 and DOI `10.1112/plms.12022`. The current publisher page identifies the version of record. An exact-title search found no correction/erratum or withdrawal for Drappeau's paper. A broad search did return an IMRN corrigendum to a differently titled paper by different authors; it was recognized as unrelated and not used.

No external theorem is used positively for the new quantitative repair itself.

## T07 — final theorem formulation

The repaired successor target was formulated as follows.

For the actual hostile top I30 repaired Hilbert payload, with all DFI weights, source normalization, character/cusp coefficients, common `k`, and physical masks included, prove a calibration such as

`M D_Q <= Q^{-1+o(1)} P^6`.

Then G837 transfers that calibrated `Q^{-1}` to the coherent q-sum without paying blind q-Cauchy. Separately, prove the still-open full-conductor orbital gain `C^{-eta}`, `eta>delta`, after coherent cusp recombination.

At `Q=P^(1/2)`, `C=P^2`, their product would indeed be sufficient:

`Q^-1 C^-delta = P^(-1/2-2delta)`.

But this remains a sufficient target, not a currently proved product of two gains.

## T08 — RESULT drafting

Wrote self-contained `RESULT.md` under `outputs/G949` with verdict:

- repaired Gauss/product-character factorization: PASS;
- `r`-independent repaired orbital vector: PASS;
- G837 Hilbert-valued theorem: PASS;
- blind q-Cauchy factor avoidable: PASS;
- coherent cusp recombination: PASS;
- material conductor width inflation: NO;
- fictional `r,r' -> Delta` second DFI saving: NO;
- absolute physical `Q^-1` from hostile `P^6`: NOT PROVED / REPAIR;
- full-conductor `C^-delta`: OPEN;
- full `Q^-1 C^-delta` I30 endpoint: OPEN;
- Goldbach: OPEN.

Initial complete RESULT SHA before final protocol freeze:

`52260c100685ea22b766cb418e9358292fe2281f64f958f83fd7b45e96d92040`.

## T09 — completion procedure

Final protocol checks were executed.

1. Scope validation listed only G949-owned files under `outputs/G949`; `git status --short -- outputs/G949` reported only the untracked G949 directory and `git diff --check -- outputs/G949` returned clean.
2. `secret_scan` on `outputs/G949/**/*` returned no findings.
3. The hostile checker was rerun successfully. Its first PowerShell-captured output had UTF-16 encoding, so `CHECKER.txt` was regenerated as UTF-8 without changing the checker or its result. Final `CHECKER.txt` SHA-256 is `77231326d4e57229dccec3c544343a61e0f75e4889cd32dbe3a5e8d75b51382b`.
4. Final `RESULT.md` SHA-256 is

   `52260c100685ea22b766cb418e9358292fe2281f64f958f83fd7b45e96d92040`.

   It was written to `outputs/G949/RESULT.sha256` in standard `hash  path` form.
5. `RESULT.md` was marked read-only and its SHA-256 was recomputed after freezing; the value matched exactly.
6. A final secret/scope check is performed after this TRACE completion edit, then the Goal plan and durable logical session are marked complete.

The task's child-only write fence takes precedence over the general shared `audit/ACTIVITY.jsonl` instruction, so G949 does not modify that shared file; this `TRACE.md` is the complete child trace.
