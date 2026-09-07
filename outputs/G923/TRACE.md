# G923 TRACE

Date: 2026-09-01
Durable child: `goldbach-g923-260901`
Logical session: `s_26e0fef8e8af0b48cc247f11`

## Task

Investigate U1 equality beyond `beta=4/7` using a decomposition or reciprocal/spectral theorem that does not rely on the old giant-prime Irving Type-I endpoint. Fixed adversarial target only; preserve one-count and sign chronology; if no theorem closes, return the sharp obstruction and a precise successor theorem target.

## Protocol

Read `00_RESEARCH_PROTOCOL.md` and `tasks/G923.md`. No STRICT BLIND fence applies. No Lean/lake. No push. Output scope is only `outputs/G923`.

## Frozen project inputs read

- G721 RESULT ? original prescribed-J=7 giant-prime Vaughan bridge and `4/7` Type-I wall.
- G773 RESULT ? source-level post-`4/7` theorem audit.
- G774 RESULT ? exact second-opening/terminal-prime atom audit.
- G815 RESULT ? equality-specific hard-modulus coefficient separation.
- G817 RESULT ? endpoint log ledger.
- G912 RESULT ? frozen unrestricted squarefree `Omega(r)=7` strict-interior promotion.

All six RESULTS were read-only and had sidecar hashes when checked. Their current SHA-256 values are recorded in RESULT.md.

## Primary sources inspected

### Irving

Local cached TeX:
`outputs/G483/sources/irving-src/kloost_paper2.tex`
SHA-256 `23b836b587bc53733baa04a97f37615cf9c96ad5095e58e7e00642f9ca2f4c8e`.

Read directly:
- theorem 1 and theorem 2 statements;
- arbitrary-k Type-II Lemma `typeiimax`;
- fixed-numerator Type-II Lemma `typeiinomax`;
- Type-I lemma;
- Vaughan proof section and cutoff chronology.

Current arXiv record checked 2026-09-01: arXiv:1301.6372, v2 dated 2013-01-29, no withdrawal marker.

### Bettin--Chandee

Local primary gzip source:
`literature/bettin_chandee_1502.00769_source`
SHA-256 `2755e3fdbf4f5e12e5ec1763fb3fcfff2bfc5d5874657e8a105fce8bc49cbb22`.

Read theorem `thm:boundTri` directly, including the conductor factor and both bracket terms.

### Wright I

Local primary archive:
`literature/wright_2604.25177_source`
SHA-256 `dc6d5309d2a5cfc87e6f5fd02d1a39855683fb15e330928e46b39e053917a3e2`.

Read the fixed-denominator-factor theorem `BCimprovement` directly. Current arXiv record checked 2026-09-01: arXiv:2604.25177 is v2, revised 2026-08-07, no withdrawal marker.

### Shen I / II

Cached TeX:
- `outputs/G304/sources/arxiv_2607.07710/20260701.tex`, SHA-256 `303a0f02bf77bab5aa6384884108aaedeb138865e39afdd2daa2d2b731a12acd`;
- `outputs/G304/sources/arxiv_2607.06575/20260702.tex`, SHA-256 `77619f3f447cabc32cecbbb4cb59d02fa2b557220a1130c4b641bc6c7ef3726c`.

Read Shen I squarefree-good-factorization incomplete-Kloosterman lemma and its prime-variable Bourgain lemma; read Shen II prime-modulus bilinear and average-modulus statements. Current Shen-I arXiv record checked 2026-09-01: v1, submitted 2026-07-02, no withdrawal marker.

### Blomer--Pascadi

Cached primary text:
`outputs/G423/sources/blomer_pascadi2026.txt`
SHA-256 `e0c290269a606476528f78a48886102a6353b35cb7c4dda1ec1bea28efe253df`.

Read Theorem 1.1 and the stated arbitrary-modulus complete-Kloosterman scope. Current arXiv record checked 2026-09-01: arXiv:2607.24311 v1, submitted 2026-07-27, no withdrawal marker.

## Derivation chronology

1. Reconstructed the terminal one-copy packet from G721/G912.
2. Set `q=rp`; checked `nu-lambda=5/2-4 beta>0`, so the unique giant prime remains recoverable and the deterministic pair-to-product map preserves one-count.
3. Applied additive reciprocity before positivity:
   `e_n(-Nh inv(q)) = e_q(Nh inv(n)) e(-Nh/(nq))`.
4. Observed that the physical packet already contains `e(+Nh/(nq))`. These factors cancel exactly. This is the main new algebraic observation.
5. Tested the resulting pure prime-reciprocal packet directly against Irving theorem 2 and theorem 1. Both packaged theorems stop below the maintained U1 strip.
6. Replayed Irving's Vaughan proof from the arbitrary-k lemma. Type I forces `u<1/4`; Type II forces `u>2k(beta-1/2)`. Best `k=2` gives `u>4 beta-2`; compatibility is exactly `beta<9/16`. At `beta=4/7` the gap is `1/28`.
7. Rechecked G774's finite second-opening tautology: no finite exact convolution decomposition simply erases the terminal prime atom.
8. Mapped the exact reciprocal packet directly to Bettin--Chandee with `(A,M,N1,theta)=(H,P,Q0,N)`. The conductor ratio is exactly 1. After the physical `H^-1` normalization the two powers are `1/2+19 beta/20` and `7/16+beta`, both >1 at `4/7`.
9. Checked Wright fixed-factor theorem: the residual would be the fixed denominator factor, but the physical residual is a full one-count family and the printed theorem has no average over it. No positive attachment claimed.
10. Checked Shen I: the physical giant prime is `q^(3-4 beta)`, between `q^(2/3)` and `q^(5/7)`, violating the small-prime-factor hypothesis. Prime-variable Shen/Bourgain interfaces use prime modulus, unlike physical composite `q=rp`.
11. Checked Blomer--Pascadi: complete Kloosterman geometry is promising, but no theorem was found that coherently completes the prime reciprocal sum while preserving the varying physical q coefficient and one-count state.
12. Recorded pointwise Korolev--Changa comparison from G790/G794: recovering the q-family after a pointwise `q^-c` saving needs `c>2 beta-1`, already `c>1/7` at `4/7`, far beyond the audited exponent.
13. Formulated the direct successor theorem target (923.53).

## Important correction made during continuation

An earlier conversational interim summary said that after reciprocity ?Type I is safe throughout the post-4/7 strip? and that the new wall was only Type II. That was incomplete. The full Vaughan cutoff has to satisfy both:

- Type I: `u<1/4`;
- Type II: `u>4 beta-2` (best `k=2`).

Thus the exact compatibility condition is `beta<9/16`. RESULT.md contains the corrected statement; the earlier interim wording is not used.

## Diagnostics

`CHECKER.py` uses only `fractions.Fraction` and checks the rational thresholds/margins stated in RESULT.md. It is a finite algebra diagnostic only.

## Pending completion ledger

At this point RESULT.md, TRACE.md and CHECKER.py have been written. Remaining protocol actions are:

- run CHECKER.py and save CHECKER.txt;
- normalize UTF-8/LF and text hygiene;
- `git diff --check` / scope status;
- secret scan;
- hash RESULT.md and create RESULT.sha256;
- set RESULT.md read-only and verify hash;
- append freeze/completion receipt to TRACE.md;
- durable-complete `goldbach-g923-260901`;
- finish logical plan/session.

## Validation and freeze

Final validation completed after the mathematical content was fixed:

- `CHECKER.py`: PASS;
- UTF-8/LF text normalization: PASS;
- trailing-whitespace/control-character hygiene: PASS;
- `git diff --check -- outputs/G923 tasks/G923.md`: PASS;
- task-owned scope status: only `?? outputs/G923/`;
- secret scan on `outputs/G923/**/*`: 0 findings;
- RESULT frozen read-only: PASS.

Final `RESULT.md` SHA-256:

`d5b5ff1449fe52bb05923e7fad16c39d256efef2b47e15a462b9afdb758b6d69`

Sidecar `RESULT.sha256` was written in the standard project format and the hash was recomputed after setting the read-only attribute; it matched exactly.

Durable child completion is the only remaining action after this trace entry.

## Durable completion receipt

`lws child-bind-session goldbach-g923-260901 --session-id s_26e0fef8e8af0b48cc247f11` succeeded.

`lws child-complete goldbach-g923-260901 --completion-ref sha256:d5b5ff1449fe52bb05923e7fad16c39d256efef2b47e15a462b9afdb758b6d69 --json` returned:

- `durable_task_status=completed`;
- `legacy_task_state=COMPLETED`;
- `generation=0`;
- `protocol_revision=1`;
- completion reference exactly equal to the frozen RESULT SHA-256.

G923 is therefore durable-complete. Goldbach remains OPEN.

