# G521 TRACE

Date: 2026-08-31
Durable child: `goldbach-g521-260830`
Logical session: `s_126d53096493ea977ad0e49a`

## Protocol / scope

- Fresh durable Goal session created and bound to G521.
- Read `tasks/G521.md` and `00_RESEARCH_PROTOCOL.md` first.
- G521 has no sibling-blindness fence.
- Only `outputs/G521` is writable by this child.
- No Lean/lake; no push.

## Source trail

1. Read Route213/214/215 and G501 to reconstruct the hostile-certified `alpha=8/15` mesoscopic wall and exact transformed Type-II packet.
2. Read Irving primary source (`outputs/G451/sources/irving2013.txt`), especially Lemmas 3.1 and 3.2. Derived balanced higher-moment exponents `A_k=7/4+1/(4k)`, `B_k=2-1/(4k)`; optimum `k=2` gives `15/8`.
3. Audited prior project no-go/live-map material around modern trace/Kloosterman inputs and second-high/cofactor proposals.
4. Located cached `literature/dong_robles_zeindler_2601.00292v1_source`; it is a gzip-compressed tar source blob. Decompressed and parsed it entirely in memory, without writing extracted source files.
5. Read DRZ's exact main bilinear theorem from `arxiv_v1.tex` and checked its arbitrary-coefficient/coprimality interface.
6. Derived exact reciprocity `e_C(A \bar n)=e(A/(Cn))e_n(-A\bar C)` and compressed Vaughan `n=lm`. This gives a legal DRZ attachment with variables `(C,n)`.
7. Restored the exact L2 ledger: sparse physical `C` family has norm `P^(1/2+o(1))`; compressed divisor-bounded product coefficient has norm `P^(1/2+o(1))`; source factor gives total `P^(23/12+o(1))`.
8. Compared `23/12` to `15/8`; deficit is exactly `1/24`, so DRZ does not improve the wall.
9. Quantified the pointwise fixed-modulus alternative: `P^(1-delta)` per modulus times `P` moduli is `P^(2-delta)`; beating `15/8` requires `delta>1/8`.
10. Reconfirmed that short/cofactor-only gains and finite-depth second-high anatomy are subpower on `S=N^o(1)` and cannot meet a fixed-alpha `P^-kappa` target.

## Durable-session note

The original active run handle became stale during the proof-level source audit. The same logical session `s_126d53096493ea977ad0e49a` was resumed with takeover, producing active run `r_3e7f40bba32629daee2fb587`. No second logical child/session was created and the durable child binding remained unchanged.

## Mathematical checkpoint

Final verdict before freeze: no unconditional fixed-alpha extension beyond `8/15`; strongest new result is the legal-but-insufficient DRZ attachment plus exact aggregate theorem target `P^(15/8-kappa)`.

## Pre-freeze checker

- Corrected one typography-only coefficient product (`b_lc_m` -> `b_l c_m`).
- `python outputs/G521/checker.py`: PASS.
- Mathematical formulas/verdict unchanged.

## Freeze checkpoint

- RESULT.md set read-only.
- SHA-256: `069914db8204c55883113265a0e22e8ec4c9384377eaa7f71e59698619386099`.
- Sidecar: RESULT.sha256.

## Final scope validation

- Owned files exactly: RESULT.md, RESULT.sha256, TRACE.md, checker.py.
- No subdirectories.
- Frozen RESULT hash matches sidecar.
- Windows read-only attribute verified.
- Checker PASS.
- Scoped git status: only `?? outputs/G521/`.
- Scope validation: PASS.
