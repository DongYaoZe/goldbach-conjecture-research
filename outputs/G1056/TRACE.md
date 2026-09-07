# G1056 TRACE — centered inverse-prime matrix/trace attack for Route429 R

Date: 2026-09-01 (+08:00)  
Durable child: `goldbach-g1056-260901`  
Logical session: `s_50abe14137f8c183cf946040`

## T00 — task and protocol gate

Read `00_RESEARCH_PROTOCOL.md` and `tasks/G1056.md` before substantive work.  Constraints retained throughout:

- one fixed adversarial sufficiently large even target `N`; no target averaging;
- exact physical one-count chronology retained;
- no reuse of Möbius/kappa/root-number/prime signs after positivity;
- distinguish frozen project input, exact algebra, literature interface, candidate reasoning and diagnostics;
- no Lean/lake, no push;
- writes only under `outputs/G1056`;
- Goldbach remains open unless a complete independently audited proof exists.

The task is not STRICT BLIND.  Nevertheless, immediately adjacent unfinished siblings were provenance-checked before use.  At that check `outputs/G1049` through `outputs/G1055` had no `RESULT.md`, so none of their mathematics was read or used.

The Local Shell logical session was started and then bound to the durable child by

`python -m lws child-bind-session goldbach-g1056-260901 --session-id s_50abe14137f8c183cf946040`.

## T01 — maintained frontier and frozen inputs

Read the maintained M2 frontier:

- `synthesis/PARENT_ROUTE_429_M2_two_branch_wave37_frontier.md`;
- `synthesis/PARENT_ROUTE_433_wave37_maintained_frontier.md`.

Route429 has exactly two live analytic branches.  G1056 is branch R: restricted inverse-prime sampling/matrix cancellation before complete Parseval.

Positive load-bearing inputs were checked read-only and sidecar-hash-valid before use:

- G933, SHA-256 `4c47a5b181067e17e8de53cbebbed2c3b3e620b4e98ed84adf952902cf725af4`;
- G990, SHA-256 `417ef684151c9eb79cdf1c854a100b9fc5302c8c400addde834297899d297c40`;
- G994, SHA-256 `783e936ae429ceeb8bb10c8819b1532579c010d58e9c1391612f436864212a46`.

G933 gives the exact restricted-Parseval split.  G990 gives the exact partial-Fourier matrix and Kloosterman completion.  G994 shows that the uncentered matrix needs a diagonal-scale sixth singular moment and that ordinary additive energy is one moment too weak.

G996 and G844 were also read for current-literature/interface diagnostics only; they are not needed to prove the new finite-dimensional lemmas.

## T02 — exact hard-level matrix

On one hard G867/G933 level define

`K_d(s,u)=e_d(us)`,

with rows

`S_d={p_2^{-1} mod d}`

and injective columns

`U_d={C_d h p_1^{-1} mod d}`.

Frozen scales are

`n=|S_d| ~ P/log P`,

`m=|U_d| ~ H P/log P = Hn`,

`P=d^(beta+o(1))`, `H=d^(2beta-1+o(1))`, `4/7<beta<7/12`.

Set

`R=K K*`, `A=K* K`, and `G=A-nI_m`.

The exact G933 discrepancy for the physical factorable column vector is `c*Gc`.  Since `n/(d/log^2 P)=d^(beta-1+o(1)) log P ->0`, it suffices to prove `||G||_op << d/log^2 P`; the exact density main is power-smaller.

## T03 — new centered moment ladder

Exact finite-dimensional algebra:

1. `tr R=nm`.
2. Since `R` has at most `n` nonzero eigenvalues, power mean gives `tr R^2 >= nm^2`.
3. Expanding `(A-nI)^2` and using `tr A=nm` and `tr A^2=tr R^2` gives
   `tr G^2=tr R^2-n^2m >= nm(m-n)`.
4. G is Hermitian.  Power mean on its `m` eigenvalues gives
   `tr G^4 >= (tr G^2)^2/m >= n^2 m (m-n)^2 ~ n^2m^3`.

This identifies `n^2m^3` as the unavoidable natural centered fourth-trace scale.

If

`tr G^4 << n^2m^3 L^C`, `L=log P`,

then

`||G||_op <= (tr G^4)^(1/4) << n^(1/2)m^(3/4)L^(C/4)`.

The power exponent relative to `d` is `(11 beta-7)/4`, equal to `-5/28` at beta=4/7 and `-7/48` at beta=7/12.  Hence every fixed polylogarithmic loss is swallowed by a fixed conductor power.

More generally, for

`tr G^4 << n^2m^3 d^theta L^C`,

the exact sufficient condition is

`theta < 7-11 beta`.

The endpoint ceilings are `5/7` and `7/12`.

This is a materially sharper theorem coordinate than the uncentered G994 sixth-moment target.

## T04 — exact four-cycle and Kloosterman completion

G990 gives

`G(u,v)=0` if `u=v`, and `G(u,v)=muhat_d(u-v)` otherwise, with

`muhat_d(k)=sum_{p_2} e_d(k p_2^{-1})` for nonzero k.

Therefore direct matrix multiplication gives the exact centered four-cycle

`tr G^4 = sum_{u1,u2,u3,u4 in U; adjacent cyclic ui distinct} prod_i muhat_d(ui-u_{i+1})`.

Every edge is nonzero because centering has already removed the diagonal edge algebraically.

For every nonzero k, G990's exact finite completion is

`muhat_d(k)=d^(-1) sum_{b mod d} S(k,b;d) B_2(b)`,

`B_2(b)=sum_{p_2}e_d(-bp_2)`.

Substitution on all four edges gives the literal fixed-modulus four-Kloosterman cycle recorded as (1056.8) in RESULT.  No positive Cauchy is used in this transform.  The exact transform retains `b=0` Ramanujan sectors and ramified/nonunit difference sectors; they are not silently discarded.

## T05 — current primary PBK / relative-trace audit

Primary/current source checked directly on 2026-09-01:

Y. Hu, I. Petrow, M. P. Young, *A generalized PGL(2) Petersson/Bruggeman-Kuznetsov formula for analytic applications*, Forum of Mathematics, Sigma 14 (2026), e27, DOI `10.1017/fms.2026.10176`, published online 24 February 2026.

The Cambridge publisher final was inspected, including Theorem 1.8, Hypotheses 1.19--1.21 and Theorem 1.23; the relevant PDF pages were also rendered/screenshot-checked.  Current Cambridge/UCL records showed no correction or withdrawal affecting the theorem statements used in this interface audit.

Literal scope facts used:

- Theorem 1.23 is an optimal **quadratic** large sieve over one finite family of trivial-central-character `GL_2/Q` representations of common finite conductor, with pure-tensor local test data and hypotheses TF/NmL/FTB/CvF.
- Theorem 1.8 is a one-`PGL_2` PBK formula with two arithmetic indices and a geometric modulus family.  In its convenient Hecke-eigenvalue form the displayed hypotheses include same-sign indices and coprimality to the finite level.
- The more general Fourier-coefficient formulation can handle ramification at the cost of a more complicated interface, but no theorem statement in the audited source is a four-edge cyclic matrix large sieve of the G1056 shape.
- The paper notes the generalized opposite-sign relative-trace issue separately; G1056 therefore does not silently use a same-sign statement on every integer sign sector.

Secondary conceptual current source checked:

A. Knightly and C. Li, *Kuznetsov's Trace Formula and the Hecke Eigenvalues of Maass Forms*, Memoirs AMS 224 (2013), no. 1055, arXiv:1202.0189.  It validates one-`GL_2` Kuznetsov as a relative trace with an additional Hecke insertion, but it does not state the fixed-squarefree-modulus four-Kloosterman cyclic Schatten theorem needed here.  No relevant correction/withdrawal was found in the current records inspected.

No external theorem is used positively to prove a new number-theoretic saving in G1056.  Literature is used only to classify the present black-box interface.

## T06 — literal PBK mismatches

The exact G1056 object cannot be identified with current one-family PBK by notation alone:

1. four linked Kloosterman edges share the physical `u_j` vertices, whereas a one-PGL2 PBK kernel has two arithmetic indices;
2. G1056 needs exact fixed modulus `d`, while the standard PBK geometric side carries a modulus sum; fixed-modulus isolation would be an additional theorem/construction;
3. `u_j-u_{j+1}` and `b_j` may be nonunits modulo squarefree d;
4. `b_j=0` occurs exactly and must be handled rather than deleted;
5. integer sign sectors are not all covered by the simplest same-sign formulation;
6. Theorem 1.23 is quadratic and does not preserve a four-cycle after four transforms.

Hence tensoring independent one-family formulas and then applying positive Cauchy is not a proof of the desired trace theorem.

## T07 — quantitative positive-PBK ceiling

The full Fourier restriction gives `||K||_op^2<=d`, hence `||G||_op<<d` because `n=o(d)`.

Also, for each fixed sampled row s, complete Parseval over all residues gives `sum_{t mod d}|F_U(s-t)|^2=dm`.  Restricting t to S and summing s in S yields

`tr R^2 <= dnm`,

so `tr G^2<=dnm`.

Therefore a route that has already separated the cyclic covariance and retains only positive one-edge quadratic control yields at best

`tr G^4 <= ||G||_op^2 tr G^2 << d^3nm`.

Against the direct sufficient threshold `d^4/L^8`, this is larger by `H^2 L^6`.  At conductor power scale the missing gain is exactly

`H^2=d^(4beta-2+o(1))`.

Equivalently, the positive trace bound is `n^2m^3 d^(5-7beta+o(1))`, while sufficiency allows only `theta<7-11beta`; subtracting gives `4beta-2`.

There is also a purely structural warning: even an optimistic diagonal-scale second trace, followed by splitting the fourth cycle into two positive blocks, gives `(tr G^2)^2 ~ n^2m^4`, still a factor m above the natural fourth-trace scale `n^2m^3`.  Thus the missing input is genuinely cyclic/nonseparable.

## T08 — successor theorem

Weak direct condition:

`tr G_d^4 << d^4 L^(-8-C)`

with C chosen large enough to pay the fixed declared restoration budget.

More source-facing normalized condition:

`tr G_d^4 << n^2m^3 d^theta L^C`, `theta<7-11beta`.

It must retain the coherent four-cycle before positive edge separation, keep the exact one-count/gcd/localizer state, and cover or separately dispose of the exact zero-frequency, ramified and sign sectors.  A diagonal-scale `theta=0` theorem is robust.

Candidate architecture only: a nonseparable product-PGL2/diagonal-unipotent relative trace or a matrix-valued PBK formula whose spectral side directly controls the centered Schatten-4 norm.  No such theorem is claimed to exist in the audited literature.

## T09 — diagnostic checker

Created `outputs/G1056/CHECKER.py` using only the Python standard library.  It verifies:

- endpoint exponent identities exactly with rational arithmetic;
- a finite partial-Fourier matrix instance with `d=101`, `n=8`, `m=21`;
- `tr G^2=tr R^2-n^2m`;
- the exact power-mean lower floors;
- the full centered four-cycle identity;
- exact finite Kloosterman completion for several nonzero frequencies;
- `tr R^2<=dnm` in the finite diagnostic.

Recorded output begins

`G1056_CHECKER_PASS`

and reports endpoint operator margins `-5/28`, `-7/48`, theta ceilings `5/7`, `7/12`, and missing-H^2 exponents `2/7`, `1/3`.

Finite computations are diagnostics only; promoted claims are the exact algebra and symbolic exponent arguments in RESULT.

## T10 — closeout discipline

Before freeze, rerun the checker, scan for placeholders/text corruption, verify all created files are under `outputs/G1056`, run task-scoped secret scan, compute SHA-256 sidecars, mark RESULT read-only, reverify the frozen hash, and durable-complete the child with the RESULT path as completion reference.  No push or shared synthesis edit is performed.

Final mathematical status: Route429 R remains open; M2 remains open; binary Goldbach remains open.
