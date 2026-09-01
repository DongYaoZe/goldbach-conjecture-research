# TRACE 鈥?G862 hostile moving-mask obstruction

## Assignment

Task: `tasks/G862.md`.

Objective: treat the exact maintained Stage-B `w_n` family as target, test whether bounded projective rank or low variation is uniformly plausible, build finite arithmetic countermodels for generic moving support masks, and distinguish those generic obstructions from the actual fixed-target physical family.

## Protocol

Read `00_RESEARCH_PROTOCOL.md` before writing outputs. No Lean/lake. No push. Fixed adversarial even `N`; no target average. Child writes only under `outputs/G862` as required by the task packet.

## Durable session

Session: `s_69f3eae276bf0cfd196aa01e`.

Plan:
1. locate maintained equality packet and dependency gate;
2. build rank/BV/arithmetic countermodels;
3. separate generic obstruction from physical restrictions;
4. write/freeze/hash/validate/complete.

## Dependency chronology

Task packet explicitly stated G824 and G830 were unfinished at dispatch.

At G862 gate:

- G824: `RESULT.md` read-only; `RESULT.sha256` present and recomputation matched. Later-frozen evidence was therefore eligible. No substantive G824 theorem was needed by the G862 proof.
- G830: `RESULT.md` not read-only; no `RESULT.sha256`. Not used positively.

Relevant frozen/hash-valid maintained results verified before use:
G724, G747, G752, G813, G814, G815, G816, G824.

Immediate successor/extraction status:
- `outputs/G861`: missing at G862 freeze.
- `outputs/G857`: missing.
- `outputs/G858`: missing.
Thus no unfinished sibling result from those tasks was imported.

## Maintained mathematical target

From frozen G724/G813/G747:

`alpha_n(h,r,p)=c_h mu(r) w_n(h,r,p)`

and at Stage B

`W_12(n)=c_{h1} conj(c_{h2}) mu(r1)mu(r2) w_n(h1,r1,p1) conj(w_n(h2,r2,p2))`.

All one-count/support/localizer/gcd/target-conditioned dependence not already legally separated remains conservatively inside `w_n`. Fixed-n Gram rank one is not a global separation theorem.

Frozen G816 provides a weaker analytic invariant on **consecutive integer moduli**:

`BV_I(z)=sup_{q in I}|z_q| + sum_{q,q+1 in I}|z_{q+1}-z_q|`.

This must not be confused with the prime-order BV diagnostic used below. A physical attachment requires the prime/`Lambda(n)` coordinate to be separated and the remaining amplitude extended to integer moduli with controlled BV. G816 proves the weighted theorem once such a BV bound is available; it does not itself certify G724 packet membership.

## Countermodel A 鈥?moving singleton

For M prime labels `n_j` and M state labels `x_i`, define

`w_{n_j}(x_i)=delta_{ij}`.

Then the n-by-state matrix is `I_M`, exact projective rank M.

Approximate lower bound: any rank-R matrix B has kernel dimension at least M-R. On an orthonormal basis of ker B, `(I-B)v=v`; hence `||I-B||_F^2 >= M-R`. Relative Frobenius error epsilon requires `R >= (1-epsilon^2)M`.

For each fixed state x_i, the ordered-label sequence is one isolated spike. Its prime-order BV is <=3 (2 at an endpoint). If the labels are taken to be consecutive integer moduli instead, the literal G816 integer-BV is also <=3. Hence maximal rank coexists with O(1) rowwise BV in either abstract indexing convention. The prime-labelled statement is only diagnostic until prime support is separately extracted.

Gram version: `U_{n_j}=e_j`, `G_{n_j}=e_j e_j^*`; each fixed-n Gram matrix is rank one, but the M diagonal matrix units are linearly independent.

## Countermodel B 鈥?alternating fixed state

Define one state x_1 with

`w_{n_j}(x_1)=j mod 2`

and zero on all other states. The matrix rank is 1. For even M the active-state BV is exactly M. Any uniform approximation within 1/4 must still pay at least `(M-1)/2` total variation because every adjacent jump remains >=1/2.

Thus rank and rowwise BV are independent invariants.

## Countermodel C 鈥?finite arithmetic support encoding

Given any subset S of the finite distinct prime list, define

`T_S = product_{j in S} n_j`.

Then exactly

`1_{n_j | T_S}=1_S(j)`.

Thus unrestricted target/divisibility support can encode any finite binary pattern.

Frequency-sector argument: for arbitrary unit phases z_j, partition the unit circle into 8 sectors. A sector contains at least M/8 phases; choosing S to be that sector gives a rotated real projection at least `cos(pi/8) M/8`. The divisibility mask for T_S therefore yields a masked phase sum of order M. This refutes any coefficient-blind cancellation theorem uniform over generic unrestricted arithmetic masks.

## Physical restriction audit

The generic target construction is not physical. In the actual packet the target N is fixed and hard primes satisfy `n~P>N^(1/2)`.

Two distinct hard primes cannot both divide N because their product exceeds N. Therefore `n|N` selects at most one hard prime.

On nonzero material modes, `|h| << H L^O(1) = o(P)`, so eventually `|h|<n`. Prime `n|Nh` then implies `n|N`, again at most one exception.

Any supported positive physical variable u<n is automatically coprime to prime n. These obvious target/gcd masks cannot realize Countermodel C.

Frozen G815, now hash-valid, supplies related one-copy J=7 evidence that deterministic one-count is n-independent and remaining nonkernel movement is sparse/smooth. This was kept as related-packet evidence only: it does not replace the missing G861 extraction of the literal G724 Stage-B pair packet, and G858 hostile audit is absent.

## Diagnostic computation

A pure-Python exact-rational checker was first prototyped interactively because the Local Shell Python environment lacked NumPy. It used M=16 explicit prime labels and returned:

- moving-singleton matrix rank 16;
- fixed-state BV values all <=3;
- alternating one-state matrix rank 1;
- alternating BV 16;
- exact selected-prime product mask reproduced the prescribed subset;
- flattened fixed-n rank-one Gram matrices had span rank 16.

A reproducible copy is written as `outputs/G862/countermodel_check.py`. The computation is diagnostic; the RESULT contains general elementary proofs.

## No external literature import

G862 did not invoke any new external analytic theorem positively. All new countermodel claims are elementary finite mathematics. Frozen internal theorem interfaces were hash-gated as listed above.

## Provenance hashes

`67fac6d6ac80dd8ba8158a0b240474d182701bcbe4b7fbc4e40ee5d4687e7ad3  00_RESEARCH_PROTOCOL.md`
`767ac3e5475b6037952421c0ef3edb0fd0f63dc04c41c560f0ac36e944d800a0  tasks/G862.md`
`60a4365c6053b3e00e0acfcfecb803a2e1da6f929a7214a7024fc228c189e728  outputs/G724/RESULT.md`
`aeb72105248476edf0e7797958b521a4145756a0c97fca6692184ef8b71fa371  outputs/G747/RESULT.md`
`6fcc04bfbb6cde1f702ceb64d1f1e988125306ee74b9403135ea5e547201795b  outputs/G752/RESULT.md`
`d2672bddf56e7ceb2eb3830899939c18080182d1fc3a1bf1f917c044d73d77d8  outputs/G813/RESULT.md`
`7c1e8419c993d7dc83414b101f52ce86a6390102e08ed99116bbcec33c467e11  outputs/G814/RESULT.md`
`1f1eefde0135d60fc54cc808a6537a4d8d8335046310532979dcaa3cb2b80099  outputs/G815/RESULT.md`
`2d82c0ac2a75b93abf491e56df239f7e915c9fa065d7eaf02e0c32c2f91cfb06  outputs/G816/RESULT.md`
`728d4ac9eed486b5eaafb108ea69fe9577a28405186248b08361e3f6df35e045  outputs/G824/RESULT.md`

## Claim boundary

Certified:
- finite generic moving-mask projective-rank obstruction;
- finite generic BV obstruction;
- independence of the two complexity notions;
- exact finite divisibility encoding of arbitrary prime subsets;
- physical fixed-target exclusion of that target-divisibility encoder on the hard scale.

Not certified:
- complete exact extraction of every G724 `w_n` discrete layer;
- a physical counterexample to low BV;
- a physical proof of low BV/projective BV mass;
- Stage-B closure;
- Goldbach.

## Freeze / completion validation

- `countermodel_check.py` executed successfully; `CHECKER.txt` records `G862 diagnostic checks: PASS`.
- Pre-freeze secret scan over `outputs/G862/*`: zero findings.
- `RESULT.md` SHA-256: `cc70fc1f9434325ff8c9a1d953edf7065e92108cc7e04ccae6d6d3e5618df29a`.
- `RESULT.sha256` written; recomputed hash matched.
- `RESULT.md` set Windows read-only.
- Scope validation: `git diff --name-only` = NONE and `git diff --cached --name-only` = NONE. G862 owns only files under `outputs/G862`.
- No G830 positive use. No unfinished G861/G857/G858 output imported.
- No target averaging, Lean/lake, or push.

## Post-freeze continuation (2026-09-01)

User requested continue after G862 durable completion. Frozen RESULT.md was not modified.

New dependency gate:
- G861 is now read-only/hash-valid: $g861.
- G863 is now read-only/hash-valid: $g863.
- G858 remains absent.
- G857 is provisional only (not read-only; no RESULT.sha256), not used positively.

POSTFREEZE_RECONCILIATION.md records the reconciliation. Main new consequence: G861 proves the actual physical discrete moving family is empty generically except the at-most-one-prime target divisor; combining G861's exact Abel/projective BV ledger with G863's prime-indexed kernel-variation theorem discharges the physical moving-mask minor arcs. G814 major/main compatibility remains the unpromoted integration obligation. Goldbach remains open.

POSTFREEZE_RECONCILIATION SHA-256: $h.

