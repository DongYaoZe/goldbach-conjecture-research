# G1071 TRACE

Date: 2026-09-02
Task: `tasks/G1071.md`
Logical session: `s_044f9e5401aacbf03035b342`
Write scope: `outputs/G1071` only.
No Lean/lake. No push. No target averaging.

## 0. Task and protocol gate

Read `tasks/G1071.md` directly. Objective: attack G1014's minimal joint physical I30 restriction-relative-trace theorem. The task explicitly forbids multiplying separately unearned q and `D_eff` savings. It requires one fixed adversarial even target, exact one-count/sign chronology, primary/current source checks for positive external theorems, and a sharp obstruction/minimal successor if closure fails.

G1071 is not marked STRICT BLIND. Repository inputs were therefore read under the normal provenance rules.

Protocol hash at the dependency gate:

`67fac6d6ac80dd8ba8158a0b240474d182701bcbe4b7fbc4e40ee5d4687e7ad3  00_RESEARCH_PROTOCOL.md`

Task hash:

`ea663c31ac04ec7745c1174832fb06655418c1ac3859bd28cfe5b47beb649cef  tasks/G1071.md`

A new durable Local Shell logical session was started on continuation:

`session_id = s_044f9e5401aacbf03035b342`

The LWS `child-status` probes for `goldbach-g1071-260901`, `goldbach-g1071-260902`, and `G1071` returned empty arrays, so there was no pre-existing LWS durable-child record discoverable under those natural ids. Completion therefore uses the Local Shell durable logical session and records the LWS child-record limitation explicitly rather than inventing a parent/child assignment.

## 1. Frozen/project inputs independently inspected

Pinned hashes:

```text
f3d0aabe1e5dc1c2349daa76c489a8667439581ff82da50e98022b32b6662aff  outputs/G1069/RESULT.md
5c32300450796858ce3d7a63f600dea305cb5f7db7109fbe9bc2068c2229d811  outputs/G1014/RESULT.md
1d9ded5be9bbb74e7431df810c94beb5f1f1270322832b86657d86cbb2f8f04a  outputs/G1013/RESULT.md
9bd48bee632b1ad35bacb2fc77de6b00a7dde1f70c4ca0aa31d72db88d27d305  outputs/G950/RESULT.md
f271ae18cd0928ec260b183caea1485100677542ba6c7ea9cb8ff39501a66875  outputs/G1008/RESULT.md
52260c100685ea22b766cb418e9358292fe2281f64f958f83fd7b45e96d92040  outputs/G949/RESULT.md
ed5bbd9017c45e8f923481d44a94f1885e3f33bc3bc5cabf0d817ae6077607d1  outputs/G837/RESULT.md
86d98e99cc8f8620eb24fc1501af0fcd9c21a8b9b408f8788747c6621ea2d35c  outputs/G748/RESULT.md
01ac68604d66a586a18c5d0d99f553868e6923794412924848a25b0625b22493  outputs/G649/RESULT.md
d2cb54b4c7013a52e715e34109a476b578a5fa22143bf10fd2dad2e2805636be  outputs/G616/sources/assing_blomer_li_2005.13915.tex
```

Read-only status at the dependency gate:

- frozen/read-only: G1069, G1013, G1008, G949, G837, G748, G649;
- readable but not read-only at that instant: G1014, G950;
- G1014 was used as the theorem target/context; its load-bearing q-normalization claims were checked against frozen G1069/G1008/G949;
- G950's moving-weight claim was used only through the hostile frozen audit G1013.

## 2. Certified starting ledger

Reconfirmed:

- physical hostile top-cell energy `E_phys << P^(6+o(1))`;
- sufficient target `P^(11/2-2delta+o(1))`;
- top scale `Q=P^(1/2+o(1))`, `C=P^(2+o(1))`, `H=P^(1+o(1))`;
- exact common-r transform `R_q(d;psi)=q^-1 sum_r^* conjugate(psi(r)) e_q(-rd)`;
- complete-period Parseval `sum_d |R_q|^2=phi(q)/q`;
- dyadic q-family positive mass is constant-scale, not `Q^-1`;
- coefficient-uniform q improvement by an extra `Q^-1` is blocked by a one-active principal-q atomic channel;
- separate fixed-d transverse support is critical and gives no fixed power.

Thus G1014's requested new input really must see q/defect and moving conductor/orbit jointly before positivity.

## 3. New line A — physical DFI top-q reproducing lemma

Primary source inspected locally:

`outputs/G616/sources/assing_blomer_li_2005.13915.tex`, Lemma `lem4`.

The printed formula is

`delta_{n=0} = sum_{q << T^(1/2)} (1/q) sum_{r mod q}^* e_q(rn) Delta_q(n)`

with `Delta_q^(j)(n) <<_j T^-1/2 |n|^-j` on `|n| << T`.

For I30, set `T~P` and physical `n=F=0`. The residue phase is 1, giving exactly

`1 = sum_{q << P^(1/2)} phi(q)/q Delta_q(0)`.

For arbitrary fixed `B>0`, put `Q0=P^(1/2)(log P)^(-B)`. Using only `phi(q)/q<=1` and `|Delta_q(0)|<<P^-1/2`, the contribution from `q<=Q0` is `O((log P)^(-B))`.

Therefore the complementary range `P^(1/2)(log P)^(-B)<q<<P^(1/2)` contributes `1+O((log P)^(-B))` as a signed scalar identity. It contains only `O_B(log log P)` dyadic blocks, so at least one top block has absolute scalar contribution `>>_B 1/log log P`.

Interpretation recorded carefully:

- exact: top q is necessary at power scale for the scalar DFI reproducing identity on `F=0`;
- forbidden overclaim: this is not a positive-energy lower bound for the actual I30 payload;
- consequence: simply retaining `F=0` does not create an automatic `Q^-1`; any such saving must arise from arithmetic covariance/restriction of the attached I30 payload.

This is the main new exact G1071 obstruction beyond G1008.

## 4. New line B — low-rank h scalarization

Read frozen G1013 hostile audit of G950.

For every fixed `epsilon,A>0`, after legal recombination chronology the actual smooth physical h-profiles lie to power accuracy in one common subspace `V` with

`dim V << P^epsilon`, `||b_z^perp||_2 << P^-A`.

Choose an orthonormal basis `e_j`. Then any linear h-pairing is a sum of at most `P^epsilon` fixed basis tests. Cauchy in the basis index costs at most the basis dimension. Choosing epsilon below any fixed saving margin makes this harmless.

Guardrail retained from G1013: cusp numerators/character arithmetic may create h-dependent root selectors. Those are not part of the smooth vector and must stay inside the coherent discriminant kernel. Only the Archimedean smooth profile is scalarized.

Consequence: the new G1071 theorem may be reduced to a pure arithmetic actual-image q/conductor/discriminant/orbit restriction theorem for fixed smooth h basis tests.

## 5. Atomic actual-image necessity

Replayed the frozen G949/G1069 principal-channel obstruction.

For principal product character, `R_q(d;1)=c_q(d)/q`. If nonzero `d` is divisible by q, then `R_q(d;1)=phi(q)/q`, constant at power scale. Since the physical d range is length `P^(1+o(1))` and top q is only `P^(1/2+o(1))`, such d values are available in the abstract Hilbert input space.

Therefore no coefficient-uniform q-Hilbert theorem can insert `Q^-1` in front of the complete diagonal norm. A successful theorem must be restricted to the actual coefficient image `Pi_I30`.

This does not assert that the physical I30 image contains the extremizer.

## 6. Minimal successor theorem derived

Introduced an abstract physical coefficient space and the actual image map `Pi_I30`, preserving all physical one-count, q/common-r, cusp, common-k, conductor/discriminant/orbit data exactly once.

Let `R` be the coherent joint relative-trace/restriction operator before ambient defect/conductor positivity.

Weakest sufficient one-piece theorem:

`|| R Pi_I30 v ||_2^2 << P^(-1/2-2delta-eta+o(1)) ||v||_phys^2`

for some fixed `eta>0`.

At top scale this can be displayed as `Q^-1 P^-rho`, `rho>2delta`, but the RESULT emphasizes that the unfactored `P^-1/2-2delta-eta` form is logically cleaner because it does not assume two separately earned gains.

With the smooth h basis reduction, a fixed-basis arithmetic theorem with margin eta suffices after choosing epsilon<eta/3.

No proof of this theorem was obtained. I30 remains OPEN.

## 7. Current source audit, 2026-09-02

Web/current primary-record checks were performed for theorem-interface freshness.

Positive source:

- Assing--Blomer--Li, *Uniform Titchmarsh divisor problems*, arXiv:2005.13915. Current arXiv record exists; frozen G1008 records publication in *Advances in Mathematics* 393 (2021), Paper 108076. Targeted current search surfaced no separate correction/withdrawal record. G1071 uses only the locally cached primary TeX Lemma `lem4`.

Nearby sources inspected only as interface comparisons, not used positively:

- Hu--Petrow--Young, *A generalized PGL(2) Petersson/Bruggeman/Kuznetsov formula for analytic applications*, arXiv:2411.05672; current record describes specified non-archimedean local components and an optimal large sieve in that framework.
- Pascadi, *Non-abelian amplification and bilinear forms with Kloosterman sums*, arXiv:2511.08445; current record treats composite-modulus Kloosterman Type-II sums. Current metadata reports v2 revisions/minor corrections after referee comments, not withdrawal.
- Blomer--Pascadi, *Bilinear forms with Kloosterman sums via quadratic characters*, arXiv:2607.24311, submitted 2026-07-27; current abstract gives a `c^-1/32` saving in the critical square-root-length range for all moduli.
- Liu, *Explicit quadratic large sieve inequality*, arXiv:2505.09637; current record gives an explicit Heath-Brown quadratic large sieve.

No inspected current source states the simultaneous actual-I30 q/one-count/moving-conductor restriction theorem required here.

## 8. Artifact creation

Created:

- `outputs/G1071/RESULT.md`
- `outputs/G1071/CHECKER.py`
- `outputs/G1071/TRACE.md`

Initial RESULT creation SHA reported by Local Shell before final completion edits/checks:

`d0e804f9f1ca3614d40a1eaa91c139aa6ae623b6334d2290f175768558cbf3e5`

This is not the final acceptance hash; final hash is written only after all checks.

## 9. Diagnostic checker history

First run of `python outputs/G1071/CHECKER.py`:

- top exponent identity: PASS;
- DFI small-q exponent ledger: PASS;
- dyadic top-window count: PASS;
- closure exponent: PASS;
- finite basis Cauchy: PASS;
- principal atomic example: FAILED only because the diagnostic asserted the arbitrary illustrative threshold `phi(q)/q >= 0.4`; `q=12` has `phi(12)/12=1/3`.

This was a checker-threshold mistake, not a proof failure. The script was corrected to test the exact identity

`R_q(d;1)=phi(q)/q`

for nonzero d divisible by q, with positivity only.

Second run output:

```text
PASS top scale: P^6 * Q^-1 = P^(11/2) when Q=P^(1/2)
PASS DFI small-q ledger: P^-1/2 * P^1/2 cancels, leaving L^-B
PASS top logarithmic window has O_B(log L) dyadic blocks
PASS joint restriction saving P^(-1/2-2delta-eta) beats the I30 target
PASS basis scalarization obeys finite-dimensional Cauchy
PASS principal atomic channel: nonzero d divisible by q gives R_q(d;1)=phi(q)/q
G1071 CHECKER PASS
```

Diagnostics are illustrative only; exact arguments are in RESULT Sections 2--6.

## 10. Completion gates

Final deterministic checker: **PASS**.

UTF-8/replacement-character/trailing-whitespace scan after normalization: **PASS**.

Secret scan restricted to `outputs/G1071`: **PASS; zero findings**.

Own-scope Git status before freeze:

```text
?? outputs/G1071/
```

All task-driven workspace writes were confined to this permitted directory.

A read-only search of `D:\\Documents\\tools\\localshell-web-supervisor\\.cws\\registry.sqlite3` found no row containing `G1071`; earlier `child-status` probes likewise returned empty arrays. Therefore no LWS child record was available to bind/mark complete without inventing a durable assignment. The Local Shell durable logical session is the available completion authority for this run.

Final RESULT acceptance hash:

```text
45f81f25f08436d05270a6c022df150fd6f4b45c139c60c4263fbdc116a5819e  RESULT.md
```

`outputs/G1071/RESULT.sha256` was written with exactly that digest. `RESULT.md` was then set read-only and re-hashed; the frozen bytes and sidecar digest matched exactly.

No Lean/lake. No push. No target averaging. Goldbach remains OPEN.
