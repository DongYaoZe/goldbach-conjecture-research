# G996 TRACE — 2026 restricted-Parseval source raid

Date: 2026-09-01
Durable child: `goldbach-g996-260901`
Logical session: `s_8da92285851ac13cb005a886`

## T1 — protocol/task/session

Read directly:

- `00_RESEARCH_PROTOCOL.md`;
- `tasks/G996.md`;
- `tasks/G996_PROMPT.txt`.

Task is not STRICT BLIND. Started a new Local Shell MCP Goal session and bound it before substantive analysis:

`goldbach-g996-260901 session=s_8da92285851ac13cb005a886`.

No Lean/lake. No push. All writes restricted to `outputs/G996`.

## T2 — theorem-facing project interfaces

Read G933 and G925 first because the task asks for literal attachment to them.

G933 is frozen/hash-valid and supplies the exact restricted-Parseval discrepancy:

`M_d = n_2 E_d + D_d`, with `D_d=sum_{k!=0} C_d(k) muhat_d(k)`.

Recorded sufficient energy theorem:

`sum_{k!=0}|C_d(k)|^2 << d E_d^2 /(n_2 log(P)^4)`.

G925 was explicitly checked for evidence status. At G996 audit time its RESULT was writable and had no `RESULT.sha256`; therefore its polylog-`v` collar and signed modulus-family theorem target are treated only as **provisional theorem-facing evidence**, never as certified input.

Read frozen G935/G936 and current G932 to avoid repeating already-closed source interfaces:

- G935: exact same-character joint spectrum, with desired `1/(tu)` intersection tail from square-root scale;
- G936: 2025–2026 Kloosterman/PBK raid; no exact black-box theorem, full-Fourier restoration wall;
- G932: thin-shift one-`k`-per-three-primes reduction and fixed-power relative precision barrier.

## T3 — source search discipline

External search was restricted to primary/current literature and current arXiv/publisher records. A source was promoted positively only after reading its current primary theorem statement.

Task-owned PDF copies were archived under `outputs/G996/sources`, then converted locally to text with `pdftotext -layout` for searchable theorem verification.

Current record/version checks were performed on 2026-09-01. No correction/withdrawal notice affecting the theorem statements used here was found in the records inspected. This is a dated audit statement, not a guarantee against later revisions.

## T4 — Tao 2603.27990: direct new attachment

Primary current copy: `tao_2603.27990v2.pdf`.

Read Section 5 directly. Exact relevant source facts:

- normalized prime character sum `s_Z(chi)` over `Z<=p<2Z`;
- exceptional threshold `|s_Z(chi)| >= Z^-0.008`;
- Lemma 5.1: cubefree `q1<=Z^3.09`, exceptional primitive characters of period `q1 q2,j`, with cubefree `q2,j <= (Z^3.09/q1)^(1/2)` and coprime to `q1`, satisfy `sum_j |s_Z(chi_j)|^2 << 1`;
- general tail: for `Z^-0.008<=lambda<=1`, all but `O(lambda^-2)` have `|s_Z|<=lambda`.

Literal M2 range check:

`P=d^beta`, `4/7<beta<7/12`, so `d=P^(1/beta)` and `1/beta<7/4<3.09`.

For a level-`d` character induced by primitive conductor `f|d`, squarefree `d` makes `f` cubefree. Apply Tao conductor-by-conductor with `q1=f`, `q2=1`. The physical prime packet is on units modulo `d`, so induced and primitive values agree there. Summing over `f|d` costs only `tau(d)=d^o(1)`.

New positive consequence:

`sum_exceptional |s_P(chi)|^2 << d^o(1)`.

## T5 — Tao fourth-moment audit

Let `M~P/log P`, `S_chi=M s_P(chi)`.

Unexceptional:

`max |S|^2 <= M^2 P^-0.016`.

Character Parseval at `P<d` gives average second moment `<<M d^o(1)`, hence

`phi(d)^-1 sum_unexc |S|^4 << M^3 P^-0.016 d^o(1)`.

Relative to target `P^2 L^-B`, the power excess is `P^0.984` up to logs.

Exceptional:

`sum_exc |S|^4 <= M^4 sum_exc |s|^2 << M^4 d^o(1)`.

After division by `phi(d)=d^(1-o(1))`, relative power excess is

`P^(2-1/beta)`.

Exact endpoint calculation:

- beta=4/7 -> exponent `1/4`;
- beta=7/12 -> exponent `2/7`.

Thus few exceptional characters are not enough: one almost-maximal character can already be fixed-power too large for the diagonal fourth moment.

Tao threshold in G935 normalized energy:

`X=|S|^2/M >= M P^-0.016 ~ P^0.984/L`.

G935 material spectrum starts at `X~1`. This is the decisive threshold mismatch.

## T6 — DKMS 2604.02960

Primary current copy: `dkms_2604.02960v1.pdf`.

Read Theorem 2.7 directly. It assumes prime modulus and a character set `A` with small multiplicative doubling `|A*A|<=K|A|`, and bounds the **first mean** of arbitrary bounded-coefficient character sums.

For the whole character group, `K=1`, `A~q`, `N=P`, the main scale is square-root first moment `P^(1/2) q^o(1)`.

This is not an upper fourth moment. Restricting the theorem to the G935 large spectrum would require an independent theorem that the large-spectrum set has small multiplicative doubling. No such theorem was found and it cannot be inferred by reversing Theorem 2.7.

Verdict: no literal attachment.

## T7 — MSSX 2604.23661 v3

Primary current copy: `mssx_2604.23661v3.pdf`.

Read Theorems 1.1–1.2 directly:

- unconditional second moment of Legendre-symbol interval sums averaged over prime moduli in `[Q,2Q]`;
- higher moments under GRH;
- almost-all-prime-modulus consequences.

Wrong family/quantifier for M2: quadratic characters only, prime-modulus average, not every fixed squarefree hard `d` and all characters.

No target/modulus averaging was imported.

## T8 — Harper 2607.01184 v1

Primary copy: `harper_2607.01184v1.pdf`.

Theorem 1 is a lower bound for low moments with prime modulus, `0<=q<=1`, stated for `x<=r^0.499`. M2 has beta>4/7>0.499. Even ignoring the length mismatch, lower low moments cannot upper-bound the required fourth moment.

The source mentions a companion paper for a longer unweighted range. G996 did not promote an announced companion as an available theorem without a primary current source matching the needed upper fourth moment.

## T9 — BBR 2603.05609 v1

Primary copy: `bbr_2603.05609v1.pdf`.

Inspected the paper's prime-sum/zero-free machinery as a possible nonexceptional character input. It is conditional on a quantitative zero-free region and uses a specific smooth/logarithmic prime weight. It does not supply an unconditional every-character dyadic-prime fourth moment, and does not eliminate the exceptional-character contribution highlighted by Tao/G996.

Comparison-only for the final M2 target.

## T10 — MRS 2608.21346 v1

Primary copy: `mrs_2608.21346v1.pdf`.

This very recent paper studies complete products of shifted Kloosterman sums modulo odd high prime powers `q=p^n`, using p-adic stationary phase/alignment.

It is genuinely relevant to the matrix-Kloosterman search, but the physical hard level is rough squarefree. It neither estimates G933's incomplete inverse-prime sampling matrix nor constructs G925's varying-squarefree-level signed `mu(D)` covariance.

No positive attachment.

## T11 — MQW and Blomer–Pascadi recheck

Archived current copies:

- `mqw_2511.07550v1.pdf`;
- `bp_2607.24311v1.pdf`.

MQW Theorem 1.1 was re-read directly: uniform all-modulus bilinear normalized Kloosterman theorem with the three printed relative factors. At `M=N=P=d^beta`, its bottleneck local saving is

`delta_MQW=21 beta/50 - 1/5`, endpoint `1/25` to `9/200`.

Frozen G936's exact full-vector restoration remains binding: positive block reconstruction costs `d/P`, leaving exponent gaps

`68/175` to `223/600`.

Blomer–Pascadi remains locally strong for arbitrary modulus, but no prime-Fourier compression theorem was found to remove the full-vector cost, and fixed-level positivity does not exploit cross-level `mu(D)`.

## T12 — exact diagnostic

Wrote `outputs/G996/checker.py` with exact `Fraction` arithmetic.

It verifies:

- M2 conductor exponent is below Tao's `3.09` ceiling;
- Tao unexceptional fixed-power excess `123/125`;
- Tao exceptional fixed-power excess endpoints `1/4`, `2/7`;
- M2 `H` exponents `1/7`, `1/6`;
- MQW local savings `1/25`, `9/200`;
- MQW restored deficits `68/175`, `223/600`.

`checker.out` ends with `G996 exponent ledger: PASS`.

## T13 — source hashes

Task-owned primary PDF SHA-256 values:

- `BE9065BCCED23DCEB9323BAC0A650AA618E9AAAC78B2D61C161FC5FDCD1AFE38  bbr_2603.05609v1.pdf`
- `D2E5B377F427390E55B8B24917BC9712C220F037BFEC295CCAE882D1A6C76F5A  bp_2607.24311v1.pdf`
- `74DB3806546D7BCEA7AF433E58BB74059B190C8AD48E569EC1CA4415683393E1  dkms_2604.02960v1.pdf`
- `F0D4A379A8EBDB0C692E3B696FB5FA824588EB16631EB2B4BAA570FD86D440E6  harper_2607.01184v1.pdf`
- `F53A2EF9040B1C6573A2290B372A0FE9C4FEFDA61882281CA6CE4EE90FC163C6  mqw_2511.07550v1.pdf`
- `5D8003D66695ABA838891043DE386F886340468BADC81CE5462D9902354EE9B8  mrs_2608.21346v1.pdf`
- `04D391B7E89EE30314E270877C965B36C9BAF6FB55EA3BB329821CA21E5F6BC8  mssx_2604.23661v3.pdf`
- `A6A0267A338E5B8C98E485852F304E639C9F17372079EA1EEFA5228E24EDF016  tao_2603.27990v2.pdf`

Extracted text files are task-owned convenience copies; the PDFs are the primary archival objects.

## T14 — final theorem classification before freeze

- Tao extreme-spectrum conductor-range attachment: **PRIMARY-SOURCE POSITIVE / PROVED ATTACHMENT**.
- Tao extreme-spectrum theorem closes G935 fourth moment: **NO / fixed-power mismatch**.
- DKMS small-doubling mean value closes joint spectrum: **NO / missing doubling theorem + wrong moment**.
- MSSX v3 closes fixed-d character moment: **NO / modulus average + quadratic-only**.
- Harper low moments: **NO / wrong direction and range**.
- BBR zero-free prime sum: **NO unconditional closure / exceptional modes remain**.
- MRS prime-power matrix Kloosterman: **NO squarefree varying-level attachment**.
- MQW/BP local Kloosterman power survives exact positive full-vector restoration: **NO**.
- fixed-d prime fourth moment Target A: **OPEN**.
- signed rough-level Target B: **OPEN; G925 premise provisional at audit time**.
- prime-Fourier compression Target C: **OPEN**.
- M2: **OPEN**.
- binary Goldbach: **OPEN**.

## T15 — final validation and durable completion

Final mechanical checks succeeded:

- exact exponent checker: **PASS**;
- UTF-8/NUL/replacement-character guard on G996-authored text: **PASS**;
- RESULT/TRACE trailing-whitespace guard: **PASS**;
- scoped `git status --short -- outputs/G996`: only `?? outputs/G996/`;
- Local Shell MCP secret scan over `outputs/G996`: **no findings**;
- no Lean/lake command was run;
- no push was performed.

`RESULT.md` was frozen read-only. Final SHA-256:

`5C1C2D9BC9FBE0362B4267D75498B6065612EE4EFF742F65C3484CEAABECE626`.

`RESULT.sha256` contains the matching digest.

LWS durable completion succeeded:

- child: `goldbach-g996-260901`;
- `durable_task_status`: `completed`;
- completion ref: `outputs/G996/RESULT.md#sha256=5C1C2D9BC9FBE0362B4267D75498B6065612EE4EFF742F65C3484CEAABECE626`;
- generation `0`;
- protocol revision `1`;
- legacy state `COMPLETED`.

The mathematical content of `RESULT.md` was not changed after the final hash was frozen.
