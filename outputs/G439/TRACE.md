# G439 TRACE — Route119 closure integrator after G427/G437/G438

Date: 2026-08-30  
Durable child: `goldbach-g439-260830`  
Logical session: `s_9aa05763789f63e58572c2b9`  
Session run: `r_2c9e90d613a8c8521524d61c`

## 0. Scope / discipline

- Read `tasks/G439.md` and `00_RESEARCH_PROTOCOL.md` first.
- Bound fresh logical session to `goldbach-g439-260830` and ran in Goal mode.
- Project writes confined to `outputs/G439`.
- No Lean/lake command and no push.
- G439 is an integrator, not an independent duplicate.
- Task rule: promote only frozen results from G427/G437/G438; unfinished children must not be promoted.

## 1. Initial dependency gate

At the first G439 checkpoint (about 19:09 local):

- G427 had `RESULT.md` and `TRACE.md`, but RESULT was not read-only and no `RESULT.sha256` freeze record existed. Its conclusion was therefore not eligible for promotion.
- G437 and G438 task packets had just been created and no output directories existed.
- Only the hostile-certified baseline Route115/G239 and Route119 was integrated at that point.
- `TRACE.md` was created as a waiting checkpoint; no G439 `RESULT.md` was written.

A G427 TRACE was inspected during status diagnosis, but because G427 was not frozen none of its mathematical claims was promoted into G439. The final G439 result is supported by the independently frozen G437/G438 results instead.

## 2. Certified baseline read

Read directly:

- `synthesis/PARENT_ROUTE_115_Baker_Route106_boundary_sector_candidate.md`;
- `outputs/G239/RESULT.md`;
- `synthesis/PARENT_ROUTE_119_Baker_exterior_exact_gap.md`.

Baseline strict geometry:

\[
17/33<S\le T<9/17.
\]

Route115 deletes
\[
T+11S/12<1.
\]
Route119 is the complementary strict region
\[
T+11S/12\ge1.
\]

The corrected Route115 zero mode is retained separately:
\[
Z_0(N)=N\mathfrak S(N)I_N+o(N/L^2),\qquad I_N=O(L^{-2}),
\]
so `Z_0=o(N/L)`. No reciprocal theorem is used for `h=0`.

## 3. Frozen dependency recheck

On continuation, filesystem audit found:

### G437

- `PROVISIONAL.md`: read-only;
- `RESULT.md`: read-only;
- RESULT SHA-256 from recomputation and TRACE:
  `e1f7ccb567ee56849902212285566860f5b67c52ff28dce29493dcad3f310d00`.

G437 classification: **PASS**. Its blind provisional was frozen before unblinding against G427/Route181. It independently reconstructs the entire Route119 fixed-cofactor hybrid and finds worst exponent `135/136`.

### G438

- `PROVISIONAL.md`: read-only;
- `RESULT.md`: read-only;
- RESULT SHA-256 from recomputation and TRACE:
  `67c8913305b2c24f68a5499eea8fef0fd10a7c8a575aa10e3d788f10badeaa61`.

G438 classification: **NARROW THEOREM-INTERFACE PASS**. It independently verifies exact fixed-cofactor reciprocity, Type-II coefficient independence, modulus-subset enlargement, Lemma 3.2 legality, untransformed Lemma 3.4 Type I, Vaughan/coprimality issues, and full `c=N^{o(1)}` loss ledger.

### G427

Still not frozen. At the initial integration gate RESULT was writable and no checksum file existed. At the final pre-freeze gate a `RESULT.sha256` file had appeared, but `RESULT.md` was still writable rather than frozen read-only. G427 therefore remains excluded from promoted premises.

## 4. Independent Irving primary-source audit

Located local primary PDF:

`outputs/G419/sources/irving_1301.6372.pdf`

SHA-256:

`e33ce581863d13081bde2f7da03b3e798c237dca9c553c7710b917c96f8eb810`.

Rendered and visually inspected under `outputs/G439/sources/`:

- `irving_p2.png` — Theorem 1.1 and Theorem 1.3 statement;
- `irving_p6.png` — Lemma 3.2 statement;
- `irving_p10.png` — Lemma 3.4 plus Vaughan architecture;
- `irving_p13.png` — Type-II/Type-I optimizer in proof of Theorem 1.3.

Verified source statements used by the integration:

### Theorem 1.1, p.2

\[
\sum_{q\sim Q}\max_{(a,q)=1}|S_q(a;x)|
\ll_ε
(Q^{5/4}x^{5/8}+Qx^{9/10}+Q^{7/6}x^{13/18})Q^ε,
\]
for `Q^(2/3)<=x<=Q^(3/2)`.

### Lemma 3.2, p.6

For fixed integer `a>0` and arbitrary coefficient arrays,
\[
\sum_{q\sim Q}|W_{a,q}|
\ll_ε
(1+a/(LMQ))^{1/2}
(QLM^{1/2}+Q^{1/2}L^{5/4}M^{3/2})(aQ)^ε.
\]

### Lemma 3.4, p.10

For Type I `beta_m=1`,
\[
\sum_{q\sim Q}\max_{(a,q)=1}|W_{a,q}|
\ll_ε(LM+Q^{3/2}L)Q^ε.
\]

Page 10 also explicitly records prime-power disposal, partial summation, Vaughan `U=V<=x^(1/3)`, divisor-bounded coefficients, Type-I/II ranges, and Fourier removal of the Type-II product restriction.

Page 13 gives the optimizer
\[
U=\min(x^{1/3},Q^{-1/3}x^{2/3})
\]
in the fixed-numerator theorem. Frozen G437 tracks the exact cofactor-aware replacement `Q->cQ`, giving the harmless `c^(2/3)` factor.

## 5. Direct Irving map rederived

Put `Q=N^T`, `x=N^S` at fixed-power scale. The source range is legal because
\[
S/T>289/297>2/3,
\qquad S/T\le1.
\]

Exponents:
\[
D_1=5T/4+5S/8,
\quad
D_2=T+9S/10,
\quad
D_3=7T/6+13S/18.
\]

Exact rational comparison shows `D2` dominates throughout the Route119 rectangle. Hence direct Irving deletes
\[
T+9S/10<1.
\]
The new direct strip inside Route119 is
\[
1-11S/12\le T<1-9S/10.
\]
The diagonal frontier is `10/19` rather than Baker's `12/23`.

## 6. Frozen hybrid map rederived/integrated

Frozen G437/G438 certify Type-II transfer
\[
e_q(A\overline{cp})=e_{cq}(A\bar p)e_c(-A\bar q\bar p).
\]

After `q mod c` splitting and multiplicative character expansion, Type-II arrays are fixed with respect to `C=cq`; the physical modulus subset can be enlarged to all `C~cQ`; Lemma 3.2 uses literal fixed numerator A. Type I remains on original q and Lemma 3.4 absorbs `A bar c mod q` through the max.

The material-frequency conductor reduces to
\[
A/(LMcQ)\asymp |h|/H,
\]
so it is uniformly harmless.

Hybrid fixed-power exponents:
\[
J_1=T/2+11S/8,
\qquad
J_2=7T/6+2S/3.
\]

On the entire formal closed rectangle `17/33<=S<=T<=9/17`, exact comparison gives `J1>=J2` and
\[
J_1\le135/136,
\qquad
J_2\le33/34.
\]
Thus the complete strict Route119 nonzero family is power-saving with worst margin `1/136`.

## 7. Equality-surface audit

### Baker equality

On `T+11S/12=1`,
\[
D_2=1-S/60<1.
\]
So direct Irving deletes Baker's equality surface; Baker's own epsilon loss is irrelevant after promotion to Irving.

### Direct Irving equality

On `T+9S/10=1`, direct Theorem 1.1 has no little-o by itself. Inside the formal closed rectangle the segment has endpoints
\[
(80/153,9/17),\qquad(10/19,10/19).
\]
Hybrid exact values:

- `J1=301/306` at the top-edge endpoint;
- `J1=75/76` at the diagonal endpoint;
- `J2<=887/918` across the segment.

So this equality surface is also closed.

### Hybrid equality

No `J1=1` or `J2=1` surface intersects the formal closed rectangle, since the top-corner maxima are already `135/136` and `33/34`.

## 8. Boundary-collar audit

The parent packet normalization is certified only for strict
\[
17/33<t_i<9/17.
\]
Therefore G439 refuses to turn formal exponent continuity into a theorem at `S=17/33` or `T=9/17`.

The analytic hybrid itself has ample margin:

- lower/top formal point `(S,T)=(17/33,9/17)`:
  `J1=397/408`, `J2=3235/3366`;
- top/top formal point `(9/17,9/17)`:
  `J1=135/136`, `J2=33/34`.

Therefore the weakest missing input for the **closed envelope** is an endpoint packet-normalization/transfer lemma, not a stronger reciprocal theorem.

If a later parent route proves that equality cells are assigned to adjacent regimes by an already-certified partition convention, this collar issue may disappear as bookkeeping. G439 does not assume such a convention without a cited certified statement.

## 9. Exact checker

Created `outputs/G439/checker.py` and preserved `checker.txt`.

A first exact-Fraction grid was unnecessarily large and the shell pipe timed out; no mathematical assertion failed. The checker was reduced to 5,151 exact rational grid cells and rerun successfully.

Preserved output:

```
PASS
closed rectangle rational cells checked: 5151
strict Route119 sample cells: 2926
direct Irving subpolygon sample cells: 2441
post-direct hybrid sample cells: 485
top hybrid exponents: 135/136 33/34
low-top hybrid exponents: 397/408 3235/3366
direct equality hybrid endpoint J1: 301/306 75/76
```

The checker verifies theorem-term dominance, strict Route119 coverage, equality surfaces and collar exponent margins using exact rational arithmetic.

## 10. Integrated classification before freeze

- Route115/G239 zero mode: hostile-certified `o(N/L)`.
- Baker strict region: closed.
- Baker equality: closed by direct Irving.
- Direct Irving extension: closed.
- Direct Irving equality: closed by hybrid.
- Critical fixed-cofactor Irving interface: independently frozen PASS (G437/G438).
- Post-direct strict Route119 residual: closed with worst exponent `135/136`.
- **Strict Route119 domain: FULLY CLOSED.**
- Nominal endpoint collars `S=17/33` / `T=9/17`: not promoted because parent packet normalization is strict; analytic Irving hybrid is already strong enough conditional on such a transfer.
- G427: unfinished, no claim promoted.
- Goldbach: OPEN.

## 11. Freeze / completion audit

- Froze `outputs/G439/RESULT.md` read-only after final edits.
- SHA-256: `cb8e46d1d0aeeece31543107b4b7dcc41b0c91c12c60352a2546a4093950bddd`; recorded in `outputs/G439/RESULT.sha256`.
- Immediate recomputation matched the recorded digest.
- Exact rational checker rerun after freeze: PASS.
- Owned G439 tree contains only `RESULT.md`, `RESULT.sha256`, `TRACE.md`, `checker.py`, `checker.txt`, and four Irving primary-page renders under `sources/`.
- Scoped git status shows only untracked `outputs/G439/*` entries for this child.
- Global tracked diffs in `00_RESEARCH_PROTOCOL.md` and `audit/ACTIVITY.jsonl` are concurrent/pre-existing and were not written by G439.
- No Lean/lake, push, reset/rebase/clean, or shared-synthesis edit was performed.
- G427 remained excluded because its RESULT was still writable at G439's final dependency gate.
- RESULT is frozen; no subsequent RESULT edit is permitted before durable-child completion.
