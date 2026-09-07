# G1027 TRACE — fourth exposed Buchstab prime extension

Date: 2026-09-02
Durable local session: `s_3b92882fa11a11e6265e51d8`
Target: one fixed adversarial sufficiently large even integer `N`; no target averaging.
Owned output directory: `outputs/G1027` only.

## 1. Task and protocol gate

Read `tasks/G1027.md` directly.

- task SHA-256: `1381e05ca27ccaaaad67cc7c268246210086582b2931cd28ba2eda93d202d2f0`
- protocol `00_RESEARCH_PROTOCOL.md` SHA-256: `67fac6d6ac80dd8ba8158a0b240474d182701bcbe4b7fbc4e40ee5d4687e7ad3`

Task objective: test a fourth Buchstab layer with exact alternating chronology and source-factor assignments; find a source-legal positive fourth-layer correction beyond the existing three-layer mechanism, or prove an obstruction.

The task is not STRICT BLIND. Unfinished sibling finals were therefore allowed only with explicit provisional status; no unfinished sibling was used positively.

## 2. Dependency gate

Frozen/hash-valid project inputs used positively:

- `outputs/G851/RESULT.md`, SHA-256 `3a12773e7c60147f621f204856dac0af206bc7e659e10b2edef8c54a5d9ea988` — repaired fixed-target Lichtman transfer, literal source epsilon reserves, moving-cutoff and no-medium conventions.
- `outputs/G960/RESULT.md`, SHA-256 `988b1620eac3984d4b6335545f518d1c3655785b21f79851dc7edd86d1557d52` — frozen source-shrunk two-Buchstab moving-cutoff and one-count architecture.

Status at the final G1027 gate:

- `G1026` had no completed RESULT, so the requested *globally optimized* three-layer coefficient was unavailable.
- `outputs/G962/RESULT.md` existed but was not frozen/hash-certified. It was read only as provisional candidate guidance during exploration and was never promoted as a theorem premise.
- The final four-prime source assignment and all load-bearing inequalities were rebuilt directly from primary source material.

## 3. Primary-source gate

### Lichtman

Read local primary TeX from

`literature/lichtman_2309.08522_source.tar`

SHA-256 `a9ddb5eb9b402aa9b934dfdf5cf8f347bea64dbd2c82b6dd58299ac144a8425f`.

Load-bearing source statement: Proposition 5.2 (`proposition:MainProp`), with conditions

- `Q1 < U x^{-epsilon}`;
- `U^2 Q2 Q3^2 < x^{1-8 epsilon}`;
- `a^theta U Q1 Q2^5 Q3^2 < x^{2-15 epsilon}`;
- `(U Q3/Q2)^{2 theta} U Q1 Q2^5 Q3^2 < x^{2-15 epsilon}`.

The source's top-three anatomy proposition was inspected but is **not** used to treat the fourth prime. This became an important correction during the task.

Current source status was rechecked on 2026-09-02 at the arXiv record for 2309.08522: submission history still contains only v1, submitted 2023-08-30; no later version, correction, or withdrawal is shown.

### Matomaki--Zuniga Alterman

Read local primary published-text extraction

`outputs/G128/matomaki_zuniga_2405.19063.txt`

SHA-256 `17a05ccb05624c8e81461c5a172cf12f3616c35c2c692ef7f54dd6c8a13cc407`.

Section 2.3 defines the linear sieve functions with `sF(s)=2e^gamma` for `0<s<=3`. Hence the normalized upper-sieve function satisfies

`Phi(s)=F(s)/(2e^gamma)=1/s` for `0<s<=3`.

The Cambridge record was rechecked on 2026-09-02 and remains live as *Mathematical Proceedings of the Cambridge Philosophical Society* 179 (2025), 351--372, DOI `10.1017/S0305004125000258`; no correction/retraction affecting the used formula surfaced.

## 4. First sign audit

The exact physical chronology is

`-S_ell + S_{ell p} - S_{ell p q} + S_{ell p q r}`.

This immediately rules out a naive fourth-layer imitation of the third layer: the fourth child has positive outer sign. Lower-bounding that child would not improve an upper bound.

Correct Bellman direction:

`S_{ell p q}(q) = S_{ell p q}(Y) - sum_{Y<=r<q} S_{ell p q r}(r)`.

To lower-bound the negative third parent one uses a lower certificate for the frozen parent and **upper** certificates for the positive fourth children. Therefore a stronger fourth-child source level can improve the terminal upper bound by decreasing those upper certificates. No erased Mobius/kappa/root-number/Heath--Brown sign is reused.

## 5. Exploratory false start and repair

Initial exploration noticed that pairing the largest and fourth exposed primes could put `s+r` near the anatomy peak `25/128`. A first informal formulation attempted to read this through the source's top-three anatomy summary.

Hostile rereading showed that this would be over-strong: the top-three formula only summarizes the three largest prime factors and does not itself license treating the fourth exposed prime as one of those coordinates.

Repair: discard the top-three shortcut and attach the four-prime coefficient directly to Proposition 5.2. Use the nonconsecutive exposed product

`Q2 = ell * r4`

and place `p,q` plus residual well-factorable mass into `Q1,Q3` according to the isolated medium exponent. This direct source assignment is the final proof.

## 6. Final rational box

Set

- `s in [14/125, 57/500] = [0.112,0.114]`;
- `v in [23/250, 97/1000] = [0.092,0.097]`;
- `w in [87/1000,183/2000] = [0.087,0.0915]`;
- `r in [2/25,81/1000] = [0.080,0.081]`.

Exact ordering margins:

- `s0-v1 = 3/200`;
- `v0-w1 = 1/2000`;
- `w0-r1 = 3/500`.

With `mu=25/128`, the checker verifies:

- `s+v` stays to the right of the peak by at least `139/16000`;
- `v+w` stays to the left by at least `109/16000`;
- `s+r` stays to the left by at least `1/3200`.

Thus the relevant source levels are explicit affine branches:

- two-stage: `theta(s+v)=(32-34(s+v))/39`;
- three-stage: `theta(v+w)=(1+v+w)/2`;
- four-stage: `theta(s+r)=(1+s+r)/2`.

The same fixed shrink `20 epsilon`, `epsilon=10^-10`, is paid at every level.

## 7. Exact level gains

The exact checker proves on every corner of the box:

`Theta3 - Theta2 >= 39/8000 = 0.004875`,

so the chosen branch is genuinely favorable already at three layers, and then

`Theta4 - Theta3 >= 7/4000 = 0.00175`.

Therefore the fourth step is a strict improvement over the best preceding level used on this branch, not merely over an obsolete one-stage or two-stage baseline.

## 8. Complete old fourth-prime coverage

Before inserting a favorable fourth-cell improvement, the old three-layer level must control the complete fourth-prime identity.

Use `Q2=pq`. For each physical fourth prime `0<r<w`, put the fourth prime plus the isolated medium factor on one side and the residual mass on the other. Sufficient overlap conditions checked on the box are

`Theta3 > v+w+2(s+r)`

and

`Theta3 > v+w+2r`.

The exact principal margins are respectively

- `87/800`;
- `711/4000`.

The fixed `20 epsilon` shrink is negligible relative to these positive power margins. Hence no unfavorable fourth-prime child is dropped before the new cell is inserted.

## 9. Direct new Q2 = ell*r source assignment

Set `Q2=ell*r4`, exponent `t4=s+r`, total source level

`Theta4 = theta(t4)-20 epsilon`.

Because `t4<25/128`, `theta(t4)=(1+t4)/2`.

For an isolated medium exponent `nu`, assign `p,q` one each to `Q1,Q3` and split residual well-factorable mass between those blocks. The available total residual budget after removing `Q2` is `Theta4-t4`; the checker proves the two assignment-overlap margins

- `Theta4-t4-2(v+q) >= 49/400`;
- `Theta4-t4-2q >= 417/2000`,

at principal level, again with fixed room after the `20 epsilon` shrink.

Literal Proposition-5.2 epsilon reserves inherited from the exact G851 algebra are checked as

- condition 2 reserve `28 epsilon`;
- condition 3 reserve `22 epsilon`;
- condition 4 reserve `(247/8) epsilon`.

The minimum new `Q3` exponent remains about `0.0691666653`, positive by a fixed amount.

No-medium fallback: the maximum new total level is `3199/5000`, still below `2/3` by

`1/6400`.

## 10. Moving-cutoff and one-count audit

Each moving exposed-prime cutoff is frozen on a short multiplicative packet in the sign-safe direction. Elementary counting gives the relevant `+1` exponents

- second cutoff: `s+2v <= 77/250`;
- third cutoff: `s+v+2w <= 197/500`;
- fourth cutoff: `s+v+w+2r <= 929/2000`.

All are `<1`, so choosing packet width `(log x)^(-B)` after the desired error exponent gives arbitrary fixed logarithmic saving.

After the fourth cutoff freeze, residual sieve primes satisfy

`P^+(d)<r4<q<p<ell`.

Hence the four largest prime factors of `ell*p*q*r4*d` uniquely recover `ell,p,q,r4`. This gives exact one-count for the four-exposed-factor source modulus; no factorial multiplicity is introduced.

Physical coprimality with fixed `N` is inherited from the modified sieve product excluding primes dividing `N` and from exposing only primes coprime to `N`.

## 11. Fourth-child upper-sieve coefficient

Define

`u3=(Theta3-s-v-w-r)/r`,

`u4=(Theta4-s-v-w-r)/r`.

The checker verifies throughout the box

`2 < u3 < u4 < 3`.

Therefore primary linear sieve gives exactly

`Phi(u)=1/u`

on both old and new child parameters. Since `u4>u3`,

`Phi(u3)-Phi(u4)>0`.

The checker derives a uniform rational pointwise lower bound approximately

`0.0028125422310296784`.

## 12. Coefficient integration

The explicit fourth-layer cell gain is bounded below by

`4 * integral_s W_epsilon(s) ds/s * integral_v dv/v * integral_w dw/w * integral_r [Phi(u3)-Phi(u4)] dr/r^2`,

with the source-shrunk outer weight

`W_epsilon(s)=log((1+s-40 epsilon)/(1-s+40 epsilon))`.

`outputs/G1027/CHECKER.py` uses exact rational box arithmetic and outward `mpmath.iv` arithmetic only for the elementary logarithms. It certifies

`E4_B > 1.8448313488690949e-8`.

A conservative fixed theorem-facing credit

`S4 = 9e-9`

leaves more than half of the certified main coefficient margin available to dominate all already identified `o(1)` packet/freezing/localization errors for sufficiently large fixed `N`.

## 13. Reproducibility run

`outputs/G1027/CHECKER.py`

SHA-256 after final correction:

`bc3ec0a7f576b0fb53115b10f54712c0ea6968168c550413fcf593fd79183a3a`.

The system `python` lacked `mpmath`; this was an environment issue, not a mathematical failure. The project-available Anaconda Python was used instead:

`D:\Program Files\anaconda\python.exe outputs\G1027\CHECKER.py`.

Captured successful output: `outputs/G1027/CHECKER.out`, SHA-256

`5569975dfa9709da26db5e5b60763633c8b1a1519d474e2ce5a6a86d0622bb24`.

Final line:

`G1027_FOURTH_LAYER_CERTIFICATE=PASS`.

## 14. Scope of conclusion

Proved local theorem: any source-legal sign-safe three-layer coefficient ledger which contains this physical branch, uses the inherited three-stage child level there, and has not already refined its fourth children can be improved for sufficiently large fixed `N` by at least `9e-9` in normalized coefficient.

Not proved here:

- the globally optimized three-layer coefficient (G1026 unavailable at gate);
- the globally optimized fourth-layer coefficient;
- a new decimal restricted-Goldbach threshold;
- binary Goldbach.

Sharp successor: freeze the full three-layer optimizer, enumerate every direct Proposition-5.2 four-prime assignment including nonconsecutive products such as `ell*r`, deterministically partition overlaps, interval-integrate all positive fourth increments, and rerun the fixed-N coefficient crossing.

## 15. Protocol notes

- No target averaging.
- No Lean/lake command.
- No push.
- No shared synthesis edit.
- All writes confined to `outputs/G1027`.
- `RESULT.md` is self-contained and labels literature, frozen inputs, exact lemmas, finite interval evidence and open claims separately.
- Binary Goldbach remains OPEN.

## 16. Final acceptance gate

Final checker rerun after formatting cleanup: PASS (`G1027_FOURTH_LAYER_CERTIFICATE=PASS`).

Scope validation:

- `git status --short -- outputs/G1027` shows only the child-owned untracked directory `?? outputs/G1027/`;
- no staged files;
- unrelated tracked workspace modifications reported by Git were pre-existing/concurrent and were not edited by G1027.

Secret scan of `outputs/G1027/**`: zero findings.

Final frozen RESULT acceptance:

- `RESULT.md` SHA-256: `5aab9aae9d23e1886300070783c440c15f4db666b55e8e6c09bc0ab2aa1f34ab`;
- stored `RESULT.sha256` matches the actual RESULT hash;
- `RESULT.md` read-only: true.

Final reproducibility hashes:

- `CHECKER.py`: `bc3ec0a7f576b0fb53115b10f54712c0ea6968168c550413fcf593fd79183a3a`;
- `CHECKER.out`: `5569975dfa9709da26db5e5b60763633c8b1a1519d474e2ce5a6a86d0622bb24`.

Protocol outcome: G1027 complete. The proved object is a positive local fourth-Buchstab refinement with safe normalized credit `9e-9`; global three-/four-layer optimization and binary Goldbach remain OPEN.