# G894 TRACE — hostile source audit of the `a*=1.7510558` support extension

Date: 2026-09-01  
Durable logical session: `s_f00bf975d38338135fe08f87`  
Task: `tasks/G894.md`  
Allowed write root: `outputs/G894` only.

## 1. Assignment / protocol gate

Read first:

- `00_RESEARCH_PROTOCOL.md`;
- `tasks/G894.md`.

Hard constraints retained:

- one fixed adversarial sufficiently large even target `N`;
- no target averaging substituted for a pointwise theorem;
- preserve physical one-count and sign chronology;
- no sign reuse after an absolute/positive norm;
- positive external theorem claims checked from primary/current sources;
- no Lean/lake;
- no push;
- all G894 writes confined to `outputs/G894`.

A durable Goal session was created with four steps: inspect, hostile analysis, write artifacts, validate/freeze/complete.

## 2. G856 and dependency read

Read frozen/hash-valid:

- `outputs/G856/RESULT.md`, `TRACE.md`, support/numerical checkers;
- `outputs/G851/RESULT.md`, `TRACE.md` for repaired Proposition 4.5^R;
- `outputs/G854/RESULT.md` for the prime-power/deweighting and terminal-survivor cleanup;
- `outputs/G855/RESULT.md` for the scalar fixed-target endgame / normalization / one-count audit.

Recomputed frozen RESULT hashes:

```text
G856 a1db4be693bfca3c0415b50025757d42c9120470f53b9b906a92ada6ba89f8e5
G851 3a12773e7c60147f621f204856dac0af206bc7e659e10b2edef8c54a5d9ea988
G854 2211f8c093f1e4d1f1ca2dee1a93b5b80e9c5a3cb50441aa41d07d5e46984345
G855 57156d42c5f68d70481eac6ead89021f2fedba90b2f261d4d090981b1d57be9a
```

All matched their sidecars and all `RESULT.md` files were read-only.

## 3. Primary source reread

### Lichtman

Rehashed:

`literature/lichtman_2309.08522_source.tar`

SHA-256:

`a9ddb5eb9b402aa9b934dfdf5cf8f347bea64dbd2c82b6dd58299ac144a8425f`.

Directly extracted and reread `primesAPGold2.tex` around:

- Proposition 3.2, lines 516--529;
- divisor-function lemma, lines 647--658;
- separation lemma, lines 666--680;
- SW-maintenance lemma, lines 693--701;
- Proposition 5.2, lines 1176--1194;
- coefficient-tail proof step, lines 1273--1282;
- anatomy function, lines 1346--1359;
- modified Iwaniec weights, lines 1627--1630.

Confirmed:

- Prop. 5.2 has `sup_{0<|a|<x^(1+eps)}`;
- Prop. 3.2 has `sup_{a!=0}`;
- the anatomy function gives the exact three branches used by G851/G856;
- the source itself supplies the coefficient-tail normalization order;
- modified lower/upper linear-sieve weights are well-factorable with the same sieve bounds;
- no primary source condition creates the printed `125/221` cap.

### Maynard

Rehashed:

`outputs/G38/maynard_2006.07088.txt`

SHA-256:

`2e0df5ebe4d469cb8261ab9e167f46faa655ebfa81de7d88d48efb03614b2e48`.

Reread Proposition 5.2 and proof lines approximately 834--871. Confirmed the proof is uniform on independent subintervals for the two large variables and introduces separate smooth functions, supporting the repaired two-log removal by repeating the same smooth-factor/Abel argument.

### Runbo Li

Rehashed:

`outputs/G806/sources/li_2026_published.pdf`

SHA-256:

`bb1acc7e2720360337ffd3e93c56aa4c76289dbe542cc29f72ec8eb6845e8a0e`.

Extracted the published Theorem 1.1 text and rechecked the fixed-target coefficient

`D_{1,2}(N) >= 1.9728 C(N) N/(log N)^2`.

### Bado

The current source-status check performed during G894 found no corrected/withdrawn replacement superseding the August-2026 preprint under audit. It is treated as an audit target, not positive established literature.

## 4. Reconstructing the support wall

G851's repaired transfer is legal on compact subranges of

`21/50 < rho < 1/2`,

`max(1/9,1-2rho) < s < 19/96`.

With `L=1-rho`, the source theorem gives

`1/2 < L < 29/50`,

`sigma(L)=max(1/9,2L-1) < s < 19/96`.

Therefore the current transfer theorem itself imposes the strict maximal wall

`L<29/50`.

For a fixed global coefficient parameter `a`, `L_max=1/a`; hence full-support use requires

`a>50/29`.

The exact endpoint `a=50/29` is not imported.

## 5. Hostile support inequality audit

Rechecked G856's displayed inequalities with exact rational arithmetic.

1. Favorable corridor:
   `19/96-(2*29/50-1)=91/2400>0`.
2. High-branch anatomy margin:
   `19/32-29/50=11/800>0`.
3. Every anatomy branch exceeds `3s` for `s<19/96`.
4. `u0=L/s-1<=4`; at the wall the second-case upper bound is `21/8`.
5. `u1=vartheta(s)/s-1<=4`; exact branch diagnostics are `757/325` and `103/50` at `s=25/128`.

### New hostile finding: an omitted inherited condition

Proposition 5.3 also inherits the local setup condition

`sigma(L)<L/3`.

G856 did not include this in its claim that every elementary inequality had been checked.

Audit:

- `1/9<L/3` for all `L>=1/2`;
- `2L-1<L/3` iff `L<3/5`;
- since `29/50<3/5`, the full transfer support passes;
- formal margin at the wall is `1/30`.

Thus this is a proof-writing omission, not an analytic obstruction.

`outputs/G894/CHECKER.py` records these exact rational checks and printed `G894_EXACT_SUPPORT_AUDIT=PASS`.

## 6. Second hostile finding: open-endpoint/compact parameter hierarchy

G856's phrase "Proposition 5.3 extends verbatim" is too strong.

G851's Proposition 4.5^R is a compact-subrange theorem. For each fixed `a>50/29`, define a positive margin such as

`delta_a=(29/50-1/a)/2`.

One must then choose all small source parameters (source epsilon, Heath--Brown threshold, level shrinkage, moving-cutoff packet width, separation losses) after that fixed margin. A paragraph of explicit numerical choices written for `a=221/125` cannot literally be copied to the open endpoint.

This costs no principal exponent and does not change `Delta(L)`. It changes theorem bookkeeping only.

Therefore:

- same local coefficient formula: PASS;
- literal verbatim proof wording: REPAIR.

## 7. Sign, one-count, and normalization

Rechecked against G851/G854/G855.

- physical semiprime orientation remains `r<=q`;
- Buchstab remains initial term minus nonnegative exposed-prime layers;
- a stronger lower bound for a subtracted layer gives the same negative coefficient correction;
- moving-cutoff freezing retains its positive error;
- internal HB/Mobius signs are retained only until the discrepancy box is put behind an absolute-value theorem and are not resurrected afterward;
- extending the allowed `L` range does not add a new sign or a new physical representation;
- upper and lower comparisons remain in the common `C(N) N/log^2 N` normalization.

No sign or normalization defect was found.

## 8. Numerical certificate recheck

Created/retained:

- `CHECKER.py`;
- `checker.txt`;
- `interval_recheck.txt`.

First attempted to rerun `outputs/G856/verify_full_interval.py` with the default project Python. It failed before computation with

`ModuleNotFoundError: No module named 'sympy'`.

This is an environment dependency mismatch, not a failed certificate.

Located the Anaconda Python used by the G856 computation:

`D:\Program Files\anaconda\python.exe`.

Reran the full interval script successfully. PowerShell `Tee-Object` persisted `interval_recheck.txt` as UTF-16; an initial terminal-certificate check that incorrectly assumed UTF-8 failed at the decoding/content-match layer only. After detecting the BOM and rereading as UTF-16, all three terminal certificates were found exactly.

The successful interval rerun reproduced:

- positive sign at `a=1.7510558011`;
- negative sign at `a=1.7510558012`;
- certified root `1.7510558011<a_*<1.7510558012`;
- positive coefficient margin at `a=1.752`;
- positive coefficient margin at `a=1.768`.

The exact support margin at the lower root endpoint is

`7806182319/875527900550 ~= 0.00891597208278`.

Thus the optimized root lies comfortably inside the strict transfer support.

## 9. Final mathematical verdict

The G856 support extension survives, but its prose must be repaired.

Correct statement:

- maximal legal source support is `1/2<=L<29/50`;
- endpoint `29/50` is not included;
- G856's displayed support inequalities all pass;
- the omitted inherited `sigma(L)<L/3` condition also passes with fixed margin;
- for each fixed `a>50/29`, reselect compact endpoint/source parameters;
- the local correction `Delta(L)` and global coefficient `K(a)` remain unchanged;
- root certificate `1.7510558011<a_*<1.7510558012` remains valid;
- sign chronology, one-count, and coefficient normalization pass.

Verdict: **REPAIR, not FAIL**.

Binary Goldbach remains OPEN.

## 10. Closeout status

Final acceptance before freeze completed as follows.

- `CHECKER.py` rerun: `G894_EXACT_SUPPORT_AUDIT=PASS`.
- Persisted interval rerun terminal certificates: PASS after reading the PowerShell `Tee-Object` file with its actual UTF-16 encoding.
- Temporary task-owned `_probe.txt`: removed.
- Scoped file gate: only G894-owned artifacts are present under `outputs/G894`.
- `git status --short -- outputs/G894`: only `?? outputs/G894/`.
- `git diff --check -- outputs/G894`: clean.
- Secret scan over `outputs/G894/**/*`: zero findings.

The remaining closeout sequence is to freeze `RESULT.md` read-only, write/recheck `RESULT.sha256` plus the directory hash manifest, and then mark the durable Goal plan/session complete. Those registry operations occur after this final trace text is fixed.
