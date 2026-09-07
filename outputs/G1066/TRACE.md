# G1066 TRACE

Date: 2026-09-02
Durable child: `goldbach-g1066-260902`
Logical session: `s_7b4508328e3084302b63563d`

## T00 — task/protocol gate

Read before substantive work:

- `tasks/G1066.md`, SHA-256 `457e24f071db707ae8e7def97122be278042d9b5fb85a070cc1fa6a9bbe1f375`;
- `00_RESEARCH_PROTOCOL.md`, SHA-256 `67fac6d6ac80dd8ba8158a0b240474d182701bcbe4b7fbc4e40ee5d4687e7ad3`.

Retained constraints:

- one fixed sufficiently large adversarial even target `N`;
- no target averaging;
- preserve physical one-count and Möbius/kappa/root-number/Buchstab chronology;
- no reuse of a sign after positivity;
- distinguish exact algebra, frozen input, literature, conditional theorem targets and diagnostics;
- positive external theorem use requires primary/current-source audit;
- no Lean/lake;
- no push/reset/rebase/clean;
- write only under `outputs/G1066`;
- self-contained `RESULT.md` + `TRACE.md`;
- freeze/hash/scope/secret/durable-complete at closeout;
- Goldbach remains OPEN absent a complete independently audited proof.

G1066 is not STRICT BLIND.

## T01 — durable session / dispatch repair

Started logical session

`s_7b4508328e3084302b63563d`

and a five-step Goal plan: bind, evidence, math, write, verify.

Initial command

`python -m lws child-bind-session goldbach-g1066-260902 ...`

reported `unknown child dispatch`.  The task packet existed but no LWS durable dispatch had been created.  To preserve the requested durable protocol, created

`goldbach-g1066-260902`

under parent `goldbach-main-260828`, using `tasks/G1066.md` as the persisted prompt, and then successfully bound the logical session.

No browser mutation was needed.

## T02 — immediate frozen parent gate

Checked frozen G1002:

`b0e077da2f0157534d8fb9f8f43df40fa5ba8be606f2bc74acf0a630fb45b258`.

Its sidecar matched and `RESULT.md` was read-only.

G1002 leaves the low-complexity core

`h<H=exp(D(loglog N)^2)`, `D_H(z)<=T_A=(log N)^{O_A(1)}`

and the exact global switch `z=e y`.  The switch removes target-factor Möbius/exceptional-character signs and leaves the parallel-line geometry

`B y+d M=C/e`

with quotient arithmetic direction `lambda(y) chi_*(y)`.

G1002 explicitly does not prove that the physical weighted quotient sum has a zero main; it proposes an exceptional-main-plus-error successor theorem.

## T03 — supporting frozen interfaces

Read and hash-checked the positive dependencies:

- G941 `655e484fbc3ca19ff9abfa167bf18f672222ebb185edca574ea06416aa9fe07d`;
- G832 `bd3ff57002e324ba5996bb39f5dbd2d2d78475cc158e1f1be5a8f4469662feb6`;
- G755 `19a64f8a4b280e4c168f80b3e8eec3574c65cbf27ecbc9f989133d2c4bcd338e`;
- G709 `7086b9e2bc5c38fb68b00c8d40ae2f58b770992286651f97e664b2c2989465f6`.

All were frozen/read-only with matching sidecars.

Key inherited facts used:

- G832/G755: exact physical primitive/shared support and whole-cell gate `(B/d,q_*)=1`; literal zero-extension semantics; no free primitive singleton Walsh zero.
- G941: high-complexity deletion and possible irreducible `D_H(z)=1` sectors.
- G709: synchronized global exceptional label, real/simple exceptional zero, projector residue
  `rho_proj^*(tau)=-L'(beta_*-2 i tau,chi_*)/L'(beta_*,chi_*)`, and exact deletion of nonprincipal mask twists from the matched projector+moving-label double pole.

No unfinished sibling is used positively.  At the time of the early sibling check G1063–G1065 had no RESULT and were ignored.

## T04 — current primary-source audit

Directly checked the current published Wiley full-text record for

Oleksiy Klurman, Alexander P. Mangerel, Joni Teräväinen, *Multiplicative functions in short arithmetic progressions*, Proc. London Math. Soc. 127 (2023), 366–446, DOI `10.1112/plms.12546`.

The current text still states in its Landau–Page use that the possible exceptional zero is real and simple and belongs to a unique real character.  A targeted current search on 2026-09-02 surfaced no correction/erratum changing that input.

Preserved local primary KMT source:

`outputs/G940/sources/kmt_mainthms.tex`

SHA-256

`48ae4146428eb2b6bcb2c9334fc1744dde4eb3635893857683980bcb011debd6`.

G1066 introduces no external theorem for the missing weighted contour shift.

## T05 — rebuild the exact first-residue core

Use `d=(B,C)` and `R(z)=C-Bz`.

From G1002 the exact low-complexity coefficient is

`1_phys(z) 1_{D_H(z)<=T_A} lambda(z)`

times the physical `e`-sum

`sigma(r_de) mu(de)(de)^(1-beta_*) chi_*(-Bz/(de)) 1_mask B_{H,e}(z)`.

Insert this into the frozen G709 first-projector short main

`(q_*/phi(q_*)) int rho_proj^*(tau) sum_z R(z)^(beta_*-i tau-1) C_core(z) d tau/(2 pi)`.

No positivity is taken.

## T06 — exact dephasing with all remaining signs retained

For each physical state write `z=e y`.  Frozen support gives `e|C`, `(d,e)=1`, and squarefree `e`.

Exact identities:

`lambda(e)=mu(e)`,

`lambda(e y) mu(d e)=mu(d) lambda(y)`,

`R(e y)=e(C/e-B y)`,

`-B e y/(d e)=-B y/d`.

Therefore the complete density factor becomes

`mu(d)d^(1-beta_*) e^(-i tau) (C/e-B y)^(beta_*-i tau-1) lambda(y) chi_*(-B y/d)`.

On a populated cell `(B/d,q_*)=1`; the character-unit condition forces `(y,q_*)=1`, so

`chi_*(-B y/d)=chi_*(-B/d) chi_*(y)`.

Every unspent root/coherence/localizer factor is kept in a zero-extended physical weight `W_e(y,tau)`.  This produces the exact pair-reindexed normal form in RESULT (1066.21).

One-count check: `(z,e)<->(e,y)` is bijective because `z=e y` and `y=z/e`; no representation multiplicity is inserted.

## T07 — quotient Euler product

For `Re s>1`, the quotient coefficient is

`a(y)=lambda(y)chi_*(y)`.

At `p` not dividing the conductor,

`sum_{k>=0} (-chi_*(p)p^-s)^k = 1/(1+chi_*(p)p^-s)`.

Because `chi_*(p)^2=1`,

`1/(1+chi x)=(1-chi x)/(1-x^2)`.

At conductor primes the Dirichlet-character zero convention gives local factor one on both sides.  Hence

`D_*(s)=L(2s,chi_*^2)/L(s,chi_*)`.

This is exact for the unrestricted quotient sequence.

## T08 — explicit nonzero residue

The synchronized exceptional zero is simple:

`L(s,chi_*)=L'(beta_*,chi_*)(s-beta_*)+O((s-beta_*)^2)`

with `L'(beta_*,chi_*)!=0`.

Since `beta_*>1/2`, `2 beta_*>1`, and for real primitive `chi_*`,

`L(2 beta_*,chi_*^2)=zeta(2 beta_*) product_{p|q_*}(1-p^(-2 beta_*))>0`.

Therefore

`Res_{s=beta_*} D_*(s)=L(2 beta_*,chi_*^2)/L'(beta_*,chi_*) != 0`.

This is a rigorous bare exceptional main coefficient, not merely a heuristic pole analogy.

## T09 — recombine with the projector residue

Multiply the quotient residue by frozen G709

`rho_proj^*(tau)=-L'(beta_*-2 i tau,chi_*)/L'(beta_*,chi_*)`.

The matched scalar becomes

`-L(2 beta_*,chi_*^2)L'(beta_*-2 i tau,chi_*)/L'(beta_*,chi_*)^2`.

At `tau=0` it equals

`-L(2 beta_*,chi_*^2)/L'(beta_*,chi_*) !=0`.

Thus target dephasing has not annihilated the synchronized exceptional residue; it has recovered the same double-residue denominator order in quotient coordinates.

G709's pole table additionally forbids a genuinely nonprincipal mask twist from supplying another matched double pole.  Hence there is no forced opposite matched Laurent coefficient from that sector.

## T10 — important guardrail: no fake physical asymptotic

The literal physical weight after dephasing contains:

- arithmetic support/base admissibility;
- `D_H(ey)<=T_A`;
- coherent root sign;
- primitive mask;
- truncated shared-state aggregate;
- all factor/product/ratio/short-v/frequency/one-count localizers.

Therefore it is **not legal** to substitute the unrestricted Euler product directly into the full physical sum.

G1066 instead defines the missing theorem interface:

on an exact subpacket where discrete masks have been fixed/expanded and the remaining `y` weight is Mellin-ready, a legal contour shift through `beta_*` must contribute

`[L(2 beta_*,chi_*^2)/L'(beta_*,chi_*)] * Ghat_e,tau(beta_*)`.

The full matched main template is RESULT (1066.32).  Producing it with an arbitrary-log remainder on the entire zero-extended low-complexity core remains OPEN.

## T11 — exact physical cancellation criterion

Define the weighted exceptional projection

`P_phys(tau)=sum_e e^(-i tau) Ghat_e,tau(beta_*)`.

After residue extraction, physical recombination could kill the main only by a new identity of the form

`int L'(beta_*-2i tau,chi_*) P_phys(tau) d tau/(2pi)=0`.

Current exact algebra does not imply this:

- target `mu(e)chi(e)` signs are spent;
- the Mellin phase can be singleton and is 1 for `e=1`;
- `C/e` changes the line intercept and physical transform;
- shared-state arithmetic scalar is constant but localizers vary;
- primitive singleton Walsh factors are nonzero;
- `D_H(z)=1` is allowed, so no universal pairing proof can cover the irreducible state geometry;
- nonprincipal mask twists are absent from the matched double-pole ledger.

This is the sharp noncancellation obstruction.  It does **not** assert that the numerical physical moment can never vanish for a particular packet; it proves that cancellation is not a consequence of the current physical recombination algebra and therefore needs genuinely new analytic information.

## T12 — diagnostic

Created

`outputs/G1066/check_g1066.py`

SHA-256

`c2a124ab8f8565b27eb9e051feb663079122a68258233ba7ebdaafc3d7e7009e`.

Persisted output

`outputs/G1066/check_g1066.txt`

SHA-256

`84b8c49930327b9bbc45ccccac12ed118d8d87168edf62e1a15cca756f6441f8`.

Output:

```text
target dephasing sign checks: 500
Euler local-factor identities: PASS
simple-pole x projector double-residue bookkeeping: PASS
tau=0 nonzero scalar check: PASS
(e,y)<->(e,z) pair-bijection checks: PASS
singleton recombination obstruction checks: PASS
G1066 DIAGNOSTIC PASS
```

Diagnostic computation is not used as a proof of an infinite Goldbach statement.

## T13 — final mathematical status before acceptance

Proved/established:

1. exact first-projector low-complexity dephased physical normal form;
2. exact quotient Euler product;
3. explicit nonzero quotient exceptional residue;
4. exact multiplication with the projector residue, recovering matched double-residue scale;
5. no nonprincipal matched mask partner from frozen G709;
6. exact statement of the physical projection identity that would be needed for cancellation;
7. universal algebraic state-pairing cancellation is unavailable, with singleton sectors as the sharp mechanism obstruction.

Open:

- a source-legal weighted localized contour theorem for the literal low-complexity physical coefficient;
- arbitrary-log control or exact zero of the resulting physical exceptional projection;
- whole low-complexity short-v core;
- H4;
- binary Goldbach.

## T14 — freeze / pre-completion acceptance

Finalized `RESULT.md` SHA-256:

`6e23874fb9151496bc3f2602f32f2f170482668e9fdbeb7751db3b9a627dfba0`.

Wrote `RESULT.sha256` with the frozen hash and set `RESULT.md` read-only.

Immediate verification:

- diagnostic rerun: PASS;
- dependency freeze gate: G1002/G941/G832/G755/G709 all hash-valid and read-only;
- trailing-whitespace scan: clean after removing header hard-break spaces;
- `git diff --check -- outputs/G1066`: clean;
- scoped `git status --short -- outputs/G1066`: only the task-owned new directory;
- pre-freeze secret scan: no findings;
- frozen hash matches sidecar;
- `RESULT.md` read-only: true.

## T15 — durable completion

Marked durable LWS child complete with

`completion_ref=sha256:6e23874fb9151496bc3f2602f32f2f170482668e9fdbeb7751db3b9a627dfba0`.

LWS returned:

- `durable_task_status=completed`;
- `legacy_task_state=COMPLETED`.

Final mathematical status: explicit nonzero quotient exceptional residue and matched double-residue recombination established; universal physical recombination cancellation is not an algebraic identity; the required weighted localized main+arbitrary-log-error theorem remains open.  H4 and binary Goldbach remain open.
