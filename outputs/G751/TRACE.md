# TRACE — G751

## Task
Independent primary-source audit of Li–Liu 2026 Theorem $(1+1.9)$, with exact theorem/counting support, weights/cutoffs, fixed-$N$ quantifiers, unconditional hypotheses, and derivation of the $9/19$–$10/19$ semiprime corridor. No Goldbach inference.

## 2026-09-01 actions

1. Read `tasks/G751.md` and `00_RESEARCH_PROTOCOL.md` before research. `outputs/G751` did not previously exist.
2. Checked the live arXiv record for `2606.05224`. Current record is v2, submitted 2026-08-08; v1 was 2026-06-01. Current PDF is 66 pages.
3. Read the current arXiv v2 PDF directly, including the first theorem page, the unconditional Goldbach weighted-sieve section, Proposition 4.3, the proof setup of Theorem 1.1, and the final numerical inequality.
4. Independently fetched the arXiv v1 and v2 source bundles from `https://export.arxiv.org/e-print/2606.05224v1` and `...v2` into `outputs/G751/primary/`.
5. Computed source-bundle SHA-256 hashes:
   - v1: `6007234D9881C65338C4AB703985C05ECD2A2CD79DD200E56A1BAF8CE71020DF`
   - v2: `F183FD810DDDB5FD1AC94040B769F1D906AB16B78D7F16A68E28B7E3ACD03353`
6. Extracted both source bundles under `primary/v1` and `primary/v2` and inspected the TeX directly.
7. Source-level v1→v2 diff: v2 substantively changes constants/proof details in the twin-prime and conditional $1+1.4$ results. The unconditional Theorem 1.1 statement `0.0004`, its counting definition, the $a=1.9$ parameter block, and final `0.00172` numerical line are unchanged.
8. Audited exact v2 definitions:
   - Proposition $(1+a)$: `N=p+rq`, `r<=q^(a-1)`, `r` is 1 or prime, `p,q` prime.
   - `D_{1,a}(N)=|{p<=N : N-p=rq, r<=q^(a-1)}|` with the same primality conditions.
   - This is an unweighted one-count over `p`.
9. Audited Theorem 1.1: for every sufficiently large even `N`, `D_{1,1.9}(N) > 0.0004 C(N) N/log^2 N`; unconditional and pointwise in `N`.
10. Audited proof-only support/weights:
    - `0<epsilon<1e-10`;
    - `A={N-p:p<(1-epsilon)N}`;
    - exact indicator weight from Proposition 4.1;
    - for Theorem 1.1 `alpha=4/53`, `beta=4/33`, `gamma=3/11`, `tau=9/19-epsilon`;
    - displayed `N>exp(exp(10 epsilon^-3))` proof-side requirement;
    - Proposition 4.3 coefficient pattern and G1–G12 exponent cutoffs;
    - final `4 D >= 0.00172 C(N)N/log^2 N`.
11. Derived the semiprime corridor algebraically. If `m=rq` and `r<=q^(9/10)`, then `r^19<=m^9`, hence `r<=m^(9/19)` and `q=m/r>=m^(10/19)`. Conversely these are equivalent for `m=rq`.
12. Adversarial conclusion: the lower bound is for the union of the `r=1` prime branch and the proper semiprime branch. The paper provides no positive lower bound for the `r=1` subcount, so binary Goldbach cannot be inferred.
13. Noted a minor local TeX typo in Proposition 4.1 proof (`D_{1,a}(n)` where fixed-target notation requires `D_{1,a}(N)`); surrounding definitions and theorem are unambiguous.

## Evidence anchors in preserved v2 TeX

- Proposition $(1+a)$ and Theorem 1.1: around lines 262–281.
- Exact `D_{1,a}(N)` definition and Goldbach proof set `A`: around lines 841–850.
- Basic weight and its case analysis: around lines 854–899.
- Proposition 4.3 / G1–G12 block: around lines 1026–1068.
- Theorem 1.1 proof parameter block: line 1764.
- Final `0.00172` inequality: around lines 2323–2329.

## Classification

- Li–Liu Theorem 1.1: `literature` (primary-source audited, current arXiv v2).
- Corridor equivalence: `proved_lemma` (elementary algebra shown in RESULT.md).
- Any deduction that some counted solution has `r=1`: `open` / not supplied by the theorem.
- Goldbach conjecture: OPEN.

## Pre-freeze completion audit

- UTF-8 byte-level check: PASS; no replacement characters or actual mojibake in RESULT/TRACE. The earlier PowerShell display corruption was console-code-page rendering only.
- LaTeX escape audit: PASS after correcting one over-escaped inline `\date{\today}` code literal; remaining doubled backslashes are intentional equation line breaks.
- Owned tree audit: every G751-created artifact is under `outputs/G751/**`.
- Scoped `git status --porcelain=v1 -- outputs/G751`: only `?? outputs/G751/`.
- Scoped `git diff --check -- outputs/G751`: PASS / no whitespace errors.
- Local secret scan over `outputs/G751/**`: PASS, zero findings.
- Required-content assertions found the exact `0.0004` theorem bound, `r<=q^(9/10)`, both corridor exponents `9/19` and `10/19`, and the explicit `Goldbach remains OPEN` classification.
- No Lean/lake, push, reset/rebase/clean, or shared synthesis/protocol edit was performed by G751.
- Next operation is immutable freeze of `RESULT.md`, write `RESULT.sha256`, immediate hash/read-only recheck, then durable completion.

## Freeze / integrity audit

- `RESULT.md` frozen read-only: PASS.
- Final RESULT SHA-256: `9b5c76959981a671b02edb8ecba5bad6060b68c89dc8035342e4f4bc0620aa52`; recorded in `RESULT.sha256`.
- Immediate RESULT hash recomputation: exact match.
- Preserved arXiv v1/v2 bundle hashes rechecked after freeze: exact matches to `SOURCE_HASHES.txt`.
- Post-hash secret scan over `outputs/G751/**`: PASS, zero findings.
- Final scoped `git status` remains only `?? outputs/G751/`; final scoped `git diff --check`: PASS.
- RESULT is immutable from this point onward.

## Durable completion

- Bound Local Shell logical session `s_8314d02b1b88c049d7ea1be7` to durable child `goldbach-g751-260901`.
- The first bind attempt included an unsupported `--json` flag and was rejected before mutation; the supported bind command then succeeded.
- `lws child-complete goldbach-g751-260901 --completion-ref sha256:9b5c76959981a671b02edb8ecba5bad6060b68c89dc8035342e4f4bc0620aa52 --json` succeeded.
- Registry returned `durable_task_status = completed`, `legacy_task_state = COMPLETED`, completion ref equal to the frozen RESULT SHA-256.
