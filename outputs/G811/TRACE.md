# G811 TRACE — fixed-N parity contrast theorem from branch-labelled weights

Date: 2026-09-01

Task: start from the earliest exact Runbo Li / Li–Liu branch-labelled positive weights; preserve the exact residual Möbius/Liouville contrast `P=(W-M)/2`; try bilinear decomposition, switching, prime–Möbius covariance, and vector sieve; do not replace the signed contrast by an upper bound for the whole positive semiprime mass.

Goldbach is treated as OPEN throughout.

---

## 0. Protocol and task read

Read:

- `00_RESEARCH_PROTOCOL.md`
- `tasks/G811.md`
- `tasks/BATCH_25_G796_G843_MANIFEST.md`

Constraints followed:

- fixed adversarial even `N`;
- all signs and one-count conventions preserved;
- no Lean/lake;
- no push;
- writes restricted to `outputs/G811`;
- current/primary source status checked for every theorem used positively;
- unfinished same-wave siblings not used as proof inputs.

Durable logical session used for the work: `s_7c27025244de5be954a47213`.

---

## 1. Exact predecessor interface

Read completed predecessors:

- `outputs/G760/RESULT.md`
- `outputs/G762/RESULT.md`
- `outputs/G764/RESULT.md`
- `outputs/G767/RESULT.md`
- `outputs/G39/RESULT.md`
- `outputs/G138/RESULT.md`
- `outputs/G140/RESULT.md`
- `outputs/G318/RESULT.md`
- `outputs/G320/RESULT.md`

The decisive exact Li–Liu identity from G762/G767 is:

`W_c=P+S_c`,

`M_c=-P+S_c`,

`P=(W_c-M_c)/2`.

Here `P` is the accepted binary-prime branch and `S_c` is the accepted `rq` semiprime branch with smaller residual prime `r` in `[N^c,N^tau)`.

For the four source cutoffs the aggregate identity is

`mathcal W-mathcal M=8P`.

No estimate for `M_c` or `mathcal M` is supplied by Li–Liu.

G760 was used to locate the point where branch labels are merged into the source's ordinary positive weighted inequality. G39 supplied the analogous Runbo/Wu clean `P/P2` branch coefficients. G318/G320 were used only as completed theorem-interface audits of the fixed-target prime–Möbius endpoint.

---

## 2. Primary Li–Liu source check

Primary local source:

`outputs/G745/sources/li_liu_src/1+1.9v2.tex`

SHA-256:

`819995667a2bd1246bf489b11f398b4694323ea6fdd400c83d51a497c0e33283`.

Directly checked:

1. the pointwise branch-labelled weight in the proposition proof;
2. the Goldbach weighted inequality
   `4D >= 3G1+G2-4G3-G4-G5+G6+G7-2G8-G9-G10-G11-G12+O(...)`;
3. the use of ordinary lower/upper linear sieve functions;
4. the source discussion around the alternative weighted inequality where the authors explain that a needed lower bound for a positive term `S6` could not be obtained by switching;
5. the source treatment where a lower sieve term becomes trivial because `f(s)=0` at/below the parity endpoint.

Current status check on 2026-09-01:

- arXiv `2606.05224` remains live;
- current mirrors identify the August 2026 v2 manuscript;
- no withdrawal/retraction notice found;
- theorem claimed is unconditional Proposition `(1+1.9)`, not binary Goldbach.

No claim in G811 depends on treating this preprint as peer reviewed.

---

## 3. Primary Runbo Li source check

Primary local copies:

- `outputs/G128/runbo_li_chen_2026.pdf`
- `outputs/G128/runbo_li_chen_2026.txt`

SHA-256:

- PDF: `1c0b3b34e42f55f6dde4612def89316bf11c9555eefeac1a27827e12d3292e15`
- extracted text: `0fc4123421bae6cad440e731054b9877a9b8617def50c36f820f90efef18f45f`

Directly checked:

- Theorem 1.1: `D_{1,2}(N)>=1.9728 C(N)N/log^2N`;
- Section 2: maximum stated Goldbach distribution level `19101/32000≈0.5969`;
- Lemma 3.1: the fifteen-term signed Chen lower certificate;
- Section 4: `f(s)=0` for `0<s<=2`;
- equations around the switching of `S11`: a positive sifted count is changed to a switched set and then bounded one-sidedly.

Current status check on 2026-09-01:

- Romanian Academy `Mathematical Reports` 28(78), no. 1–2 (2026) lists the article at pp. 39–61;
- EBSCO marks it peer reviewed;
- DOI `10.59277/mrar.2026.28.78.1.2.39`;
- no withdrawal/retraction notice found.

---

## 4. First attempted route — treat `M_c` as an ordinary Möbius cancellation sum

Starting identity:

`M_c=sum_{n in A} mu(n) w_c(n)`.

Temptation: invoke a “prime–Möbius covariance” theorem and prove `M_c=o(N/log^2N)`.

Failure 1: the closest simpler fixed-target object is

`sum_{m<N} mu(m) Lambda(N-m)`.

G318's completed primary-source audit found no unconditional theorem with the necessary every-fixed-`N` logarithmic saving. Current mixed `mu`–`Lambda` theorems average the shift or another parameter, while the Goldbach target prescribes that shift.

Failure 2: even if such a small-correlation heuristic were available for the full Möbius function, `w_c` is a severe parity-biased truncation onto primes and selected semiprimes. There is no reason for its Möbius mean to be small. The later Hardy–Littlewood calibration confirms that for several source cutoffs the expected main is positive and of full Goldbach scale.

Conclusion: **“prove `M=o` by Möbius randomness” is not the correct default theorem target.**

---

## 5. Residual variable opened exactly

For accepted semiprimes write

`n=rq`,

where `r` is the canonical smaller prime in `[N^c,N^tau)` and `q>epsilon N^(1-tau)`.

Define

`T_1=P`,

and for prime `r>1`,

`T_r=# {q prime : N-rq is prime and all source support restrictions hold}`.

Then exactly

`M_c=-T_1+sum_{r prime, N^c<=r<N^tau} T_r`.

This was the first important structural correction to the initial “Möbius cancellation” picture.

The residual coefficient is

- `-1` at the singleton `r=1`;
- `+1` at every accepted prime `r>1`.

There is no alternating sign among the long `r`-bulk.

Consequences checked:

- Cauchy in `r` discards the atom-vs-bulk sign;
- triangle inequality gives only `P+S_c`;
- a fibrewise dispersion theorem for individual `T_r` does not by itself compare `T_1` with the sum of the other fibres;
- opening `Lambda` or a prime indicator inside each fibre creates extra multiplicative variables but does not change the branch sign geometry.

This became the “residual-atom barrier” in RESULT.

---

## 6. New exact derivation — nested cutoffs form a triangular staircase

Let

`c_1<...<c_k<tau`

and define shell masses

`H_i=sum T_r` for `N^{c_i}<=r<N^{c_{i+1}}`, with `c_{k+1}=tau`.

Then

`S_{c_j}=H_j+...+H_k`,

so

`M_{c_j}=-P+H_j+...+H_k`.

For coefficients `a_j`, define partial sums

`A_i=a_1+...+a_i`.

Direct rearrangement gives

`sum_j a_j M_{c_j} = -A_k P + sum_i A_i H_i`.

Two exact corollaries:

1. `M_c-M_d=S_c-S_d>=0` for `c<d`.
2. The top shell `H_k` has coefficient `A_k`, while `P` has coefficient `-A_k`.

Therefore a finite linear combination of nested contrasts cannot remove every semiprime shell while retaining `P`.

This is stronger than the generic observation that ordinary sieves have a parity problem: it identifies the exact null/locked direction for the Li–Liu cutoff vector.

No numerical or literature input is needed for this derivation.

---

## 7. Attempted vector sieve

Two variants were tested.

### 7.1 Vector combination across the source cutoffs

Using several `M_c` rows cannot isolate `P` because of the exact triangular formula above. Zero-sum coefficient combinations eliminate `P`; nonzero-sum combinations retain the top semiprime shell with the opposite coefficient.

Thus ordinary finite-difference/vector manipulation of the branch-labelled weights does not create a parity separator.

### 7.2 Direct lower sieve after fixing `r`

Fix `r=N^{u+o(1)}` and set `q~X=N^{1-u}`. To force `q` prime, sieve to `z~sqrt(X)`.

If the prime progression theorem for `p=N-rq` reaches moduli at most `N^theta`, then imposing `d|q` puts `p` in modulus `rd`, hence

`D_q<=N^{theta-u+o(1)}`.

Therefore

`s=log D_q/log z <= 2(theta-u)/(1-u)+o(1)`.

For `theta<=1`, `s<=2+o(1)`. The lower linear sieve has `f(s)=0` for `s<=2`. So even level one is only the parity endpoint.

For Runbo's displayed `theta_max=19101/32000≈0.5969`, the situation is much worse; at `u=0` one has at most `s≈1.1938`, and positive `u` consumes more level.

This is an interface theorem for a **direct dimension-one lower sieve fed only by AP distribution**. It is not claimed to exclude every imaginable future vector/spectral method.

---

## 8. Attempted Chen switching

Runbo Li primary paper was inspected around the `S11` switch. The source forms a switched positive set `A'`, applies Buchstab identities, then linear-sieve/distribution estimates in the printed one-sided direction.

Li–Liu v2 was inspected at its discussion of the alternative weight. The source itself notes that a needed lower bound for a positive `S6` term could not be obtained by switching, motivating the more complicated final inequality.

This directly blocks the hoped-for maneuver:

1. attach sign `-` to the prime branch and `+` to the semiprime branch;
2. switch only the semiprime branch;
3. subtract the resulting estimate from a prime count.

The source provides no two-sided switched asymptotic that licenses step 3. Reversing a one-sided bound after multiplying by a negative coefficient is invalid.

Conclusion: existing switching helps reduce positive Chen contamination but does not estimate `M_c`.

---

## 9. Runbo Li branch comparison

G39 was reopened because G811's title includes Runbo Li as well as Li–Liu.

On the clean squarefree complement, Wu/Runbo's two basic Chen weights give:

- a prime coefficient `c(u)`;
- a distinct-semiprime coefficient `c(u) 1_{u+2v>=1}`.

Define the clean branch masses `G_c` and `H_c`. Then one may form the exact clean contrast

`M_R=-G_c+H_c`,

with

`G_c=(G_c+H_c-M_R)/2`.

However the final published fifteen-term Runbo functional is not exactly `G_c+H_c`: higher-factor cells undergo one-sided reductions. G39's exact configuration audit found positive and negative `Omega>=3` coefficients, so they cannot be discarded cellwise.

Thus Runbo's source does not contain a hidden signed `M_R` theorem. The switching/Harman improvements sharpen the positive Chen certificate, not the Möbius twist of its early branch labels.

---

## 10. Heuristic diagnostic — is `M` even supposed to be small?

This calculation is explicitly **heuristic** and is not used in any proved statement.

For `r=N^u`, the standard two-prime Hardy–Littlewood density for

`q` and `N-rq`

suggests

`T_r ~ 2C(N) N / [r log N log(N/r)]`

up to a local factor tending to 1 for large prime `r`.

Summing prime `r` using density `dr/log r` yields

`S_c/P ~ integral_c^tau du/[u(1-u)]`

`= log( tau(1-c)/(c(1-tau)) )`.

A Python diagnostic (not retained as a proof artifact) evaluated the source-limit `tau=9/19`:

- `c=4/53`: ratio inside log `441/40`, `I=2.4001654213329098`;
- `c=1/3`: ratio `9/5`, `I=0.5877866649021190`;
- `c=4/33`: ratio `261/40`, `I=1.8756409532087568`;
- `c=3/11`: ratio `12/5`, `I=0.8754687373538999`.

Sum:

`sum I = 5.739061776797685`.

Therefore

`mathcal M/P ~ 1.7390617767976853`.

Under the standard binary Goldbach heuristic `P~2 C(N)N/log^2N`,

`mathcal M ~ 3.4781235535953705 C(N)N/log^2N`.

This makes the earlier sufficient smallness condition `mathcal M <= (0.00172-eta) C(N)N/log^2N` look not merely unproved but very likely false as a description of the true contrast.

The calculation also locates the sign change for one cutoff:

`I(c,tau)=1` iff

`c=tau/[tau+e(1-tau)]`.

At `tau=9/19`,

`c_*=0.2487368432500716`.

Thus:

- `alpha=4/53` and `beta=4/33` are heuristically positive `M_c` faces;
- `gamma=3/11` and `1/3` are heuristically negative faces;
- `c=1/3` has the clearest predicted negative margin.

Predicted single-face constants in units `C(N)N/log^2N`, if `P~2C(N)N/log^2N`:

- `M_{1/3}`: `-0.8244266701957621`;
- `M_{3/11}`: `-0.2490625252922003`.

Endpoint `epsilon` effects are omitted in this calibration.

---

## 11. Corrected target after the diagnostic

The first plan was to seek a theorem of the form

`M=o(N/log^2N)`.

This was rejected after the exact residual structure and the heuristic main-term calculation.

The exact implication

`M_c<0 => P>0`

is much more natural because `M_c=-P+S_c` and `S_c>=0`.

Hence the best single source face is

`M_{1/3}(N)<0`.

This is a genuinely signed theorem, preserves the branch contrast, and has a standard-model margin. It is still Goldbach-strength in the sense that proving it for every sufficiently large even `N` immediately proves binary Goldbach for those targets.

The task did not ask to disguise this strength; the result records it explicitly.

---

## 12. What was *not* used

- No unfinished Wave34 sibling result was used.
- No finite computation was treated as proof of an asymptotic theorem.
- No positive upper bound for the full semiprime mass was substituted for the signed contrast.
- No source inequality was reversed or sign-twisted outside its printed direction.
- No averaged-over-target theorem was promoted to an every-fixed-`N` statement.
- No Lean/lake and no push.

---

## 13. Final classification

**Proved exact algebraic results:**

- residual-atom representation;
- nested-cutoff triangular formula;
- top-shell locking;
- cutoff differences eliminate `P`;
- `M_c<0 => P>0`;
- direct lower-linear-sieve parity parameter bound under an AP-level input.

**Source-interface negative certificate:**

- present Runbo/Li–Liu switching is one-sided and does not estimate the signed contrast;
- current audited prime–Möbius theorems do not have the every-fixed-target interface;
- ordinary vector/linear sieve fed only by AP distribution dies at `s<=2`.

**Heuristic only:**

- the numerical values of the true `M_c` main terms;
- the prediction that the aggregate `mathcal M` has a positive full-scale main;
- the predicted negative constants for `c=1/3` and `3/11`.

**Research recommendation:**

Do not pursue aggregate `mathcal M=o(...)`. Pursue one exact nonlocal signed residual coefficient vector, preferably the `c=1/3` face, and preserve the coupling between the singleton `r=1` fibre and the full prime `r` bulk until after the signed main term is extracted.

Goldbach remains OPEN.
---

## 14. Continuation closeout — pre-freeze validation

Continuation resumed the durable logical session `s_7c27025244de5be954a47213` and bound it to LWS child `goldbach-g811-260901` successfully.

Pre-freeze task-owned validation:

- ordinary owned-file inventory: `RESULT.md`, `TRACE.md` only;
- scoped `git status --short -- outputs/G811 tasks/G811.md`: only `?? outputs/G811/`;
- scoped `git diff --check -- outputs/G811 tasks/G811.md`: PASS;
- UTF-8 replacement-character scan: zero findings;
- non-whitespace control-byte scan: zero findings;
- trailing-whitespace scan over Markdown files: PASS;
- Local Shell `secret_scan` over `outputs/G811/**/*`: zero findings.

No mathematical change was made during continuation. The RESULT verdict remains the exact nested-cutoff/top-shell locking theorem, the residual lower-sieve parity-endpoint barrier, and the replacement target `M_{1/3}(N)<0`; Goldbach remains OPEN.

## 15. Freeze and durable completion receipt

`RESULT.md` was frozen read-only. Final SHA-256:

`e1c6781ac2bb6e3ce213925d573324dc639f99d29f5eae05ef4b0ecf3990c62b`

`RESULT.sha256` stores the standard line

`e1c6781ac2bb6e3ce213925d573324dc639f99d29f5eae05ef4b0ecf3990c62b  RESULT.md`

and a post-freeze recomputation matched exactly; the Windows read-only property was verified `True`.

LWS `child-complete` then succeeded for `goldbach-g811-260901` with:

- `durable_task_status`: `completed`;
- `completion_ref`: `sha256:e1c6781ac2bb6e3ce213925d573324dc639f99d29f5eae05ef4b0ecf3990c62b`;
- `generation`: `0`;
- `protocol_revision`: `1`;
- `legacy_task_state`: `COMPLETED`.

Goldbach remains OPEN.
