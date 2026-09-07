# G903 TRACE — hybrid classical-BV / repaired-switching comparison

Date: 2026-09-01
Durable child: `goldbach-g903-260901`
Write fence: only `outputs/G903/`.

## T1 — task and protocol gate

Read `tasks/G903.md` and `00_RESEARCH_PROTOCOL.md` before substantive work.

Task objective: combine the hostile-certified classical-BV and repaired switching/anatomy bad-semiprime bounds **cellwise in the smaller-prime exponent**, optimize the partition, and determine whether the resulting coefficient improves the current `a_*`.

Hard conditions retained:

- one fixed adversarial sufficiently large even `N`;
- canonical one-count;
- no target averaging promoted to a pointwise theorem;
- no sign reuse after positivity;
- distinguish exact algebra, frozen proved inputs, candidate reasoning, and finite diagnostics;
- no Lean/lake, no push;
- write only under `outputs/G903`.

Protocol SHA-256:
`67fac6d6ac80dd8ba8158a0b240474d182701bcbe4b7fbc4e40ee5d4687e7ad3`.

Task SHA-256:
`3bf3e22f9d0ed0817b2c3241965219b92b10af77ad5e7d6ada2c86b2c0036aad`.

## T2 — frozen dependency gate

Located and independently re-hashed the relevant frozen results.

- G845 `RESULT.md`: `9367ba689fa1f3b40bdb8e33b3e14ad5902e25522c0779d9d844f6d0e4572e81`; read-only/hash-valid.
- G847 `RESULT.md`: `102c4a8576438b8c22cb8392cab66d80d3d07ff91fa6b2ff19939b0acb7a0099`; read-only/hash-valid.
- G851 `RESULT.md`: `3a12773e7c60147f621f204856dac0af206bc7e659e10b2edef8c54a5d9ea988`; read-only/hash-valid.
- G856 `RESULT.md`: `a1db4be693bfca3c0415b50025757d42c9120470f53b9b906a92ada6ba89f8e5`; read-only/hash-valid.

No G895--G902 final was used; at the first gate those output finals were absent. No unfinished sibling is promoted.

G903's theorem-facing work is purely an exact comparison of frozen project theorems. It does not newly invoke a primary external theorem. The frozen inputs contain their own direct primary-source audits.

## T3 — classical local density extracted

From G845 equations (G845.9)--(G845.10), with the canonically smaller factor `r=N^rho`, the leading positive bad-count coefficient is

`int 8/[rho(1-rho)^2] d rho`.

Hence

`f_BV(rho)=8/[rho(1-rho)^2]`.

G847 independently hostilely confirms the same formula and one-count/fixed-target bookkeeping.

## T4 — repaired local density extracted

From G856 equations (3.1)--(3.2), set `L=1-rho`. The repaired local density is

`f_rep(rho)=[4/(1-rho)-Delta(1-rho)]/[rho(1-rho)]`

on `21/50<rho<1/2`.

G856 proves on `1/2<=L<29/50`:

- `Delta(L)>=0`;
- `4/L-Delta(L)>0`.

The first gives the upper comparison; the second confirms the repaired local density remains positive.

## T5 — exact cellwise dominance

Compute before any numerical work:

`f_BV-f_rep`

`= 8/[rho(1-rho)^2] - [4/(1-rho)-Delta]/[rho(1-rho)]`

`= 4/[rho(1-rho)^2] + Delta/[rho(1-rho)]`.

Every denominator is positive on `0<rho<1/2`, and `Delta>=0`. Therefore the difference is strictly positive throughout the shared legal support.

This immediately kills the hoped-for interior optimizer: the repaired route wins every overlap cell.

A useful stronger observation is that even setting `Delta=0` gives

`f_rep = 4/[rho(1-rho)^2] = (1/2) f_BV`.

Thus the classical route cannot become locally competitive merely because the anatomy correction is small near some cell.

## T6 — optimal partition

Since repaired is legal only for `rho>21/50` and wins everywhere it is legal, the optimized partition is forced:

- `rho<=21/50`: classical BV if such cells occur;
- `rho>21/50`: repaired switching/anatomy.

No internal switch point exists.

The physical lower integration endpoint is `tau(a)=(a-1)/a`. Solve exactly

`tau(a)>21/50 iff a>50/29`.

Thus `a0=50/29=1.724137931...` is the support-wall parameter.

For every fixed `a>a0`, all leading bad-semiprime cells lie in the repaired region, so the hybrid coefficient equals the repaired coefficient identically.

## T7 — current root is safely inside the repaired region

Used exact rational arithmetic for the G856 certified root bracket.

For `a_minus=1.7510558011`,

`tau(a_minus)-21/50 = 7806182319/875527900550`

`=0.008915972082781389... >0`.

For `a_plus=1.7510558012`,

`tau(a_plus)-21/50 = 1951545587/218881975150`

`=0.008915972115395085... >0`.

Exactly the same margins equal `29/50-1/a`.

Therefore the G856 crossing is not a delicate strict-endpoint phenomenon. There is a fixed exponent collar between the entire root bracket and the repaired support wall.

Conclusion already forced:

`a_hybrid=a_*`, with the same interval bracket.

## T8 — below-support diagnostic

For `tau(a)<21/50`, the legal hybrid coefficient has a BV-only positive piece

`int_{tau(a)}^{21/50} f_BV(rho) d rho`

plus the repaired piece above `21/50`.

This added term is strictly positive if the interval is nonempty. Hence moving below the support wall cannot create a hidden smaller crossing by hybridization.

This is a structural monotonicity observation; no floating quadrature is needed.

## T9 — sign and one-count audit

Checked chronology:

1. Both routes start from the same physical canonical orientation `r<=q`.
2. Each frozen route ends in a positive cell upper bound.
3. G903 chooses the minimum **after** those route-specific sign arguments are finished.
4. No Möbius, kappa, root-number, Heath--Brown, or switching sign is reintroduced.
5. Cells are partitioned by `rho`; a physical representation belongs to one cell and is not duplicated.
6. The square `r=q` is still one canonical representation.
7. `N` is fixed. No target average appears.

Thus hybridization is a legal upper-bound selection, not a new signed decomposition.

## T10 — checker chronology

Created `outputs/G903/CHECKER.py`.

First attempt used the system `python` but imported `sympy`; the local system interpreter did not have that package and failed with

`ModuleNotFoundError: No module named 'sympy'`.

This was an environment-only failure, not a failed mathematical assertion.

Rewrote the checker dependency-free using only `fractions.Fraction` and exact rational algebra plus a finite-difference diagnostic for the elementary antiderivative.

Successful run preserved in `outputs/G903/CHECKER.txt`:

- `tau(a0)=rho0: PASS`
- exact positive root-bracket support margins;
- `local dominance identity: PASS exact rational samples + algebra in source`
- `zero-correction repaired/classical ratio = 1/2: PASS`
- `classical antiderivative derivative diagnostic: PASS`
- `ALL_G903_DIAGNOSTICS_PASSED`

Finite diagnostics are not used as evidence for Goldbach; they check the explicit algebra and endpoint arithmetic only.

## T11 — final mathematical classification

- exact local dominance: proved lemma from frozen proved formulas;
- optimizer has no interior crossover: proved lemma;
- support wall `a0=50/29`: exact algebra;
- root support margin: finite-verified exact rational arithmetic;
- hybrid threshold equals repaired threshold: proved consequence;
- threshold improvement: none;
- Goldbach: OPEN.

## T12 — closeout continuation

The first web turn ended after the mathematical conclusion and checker were obtained but before the formal artifact closeout. On user `continue`, resumed durable session `s_6734af8722f947f22daf5baf` with takeover and continued only the protocol finalization. No mathematical claim was changed during continuation.

## T13 — final closeout record

Final validation passed: dependency-free checker, UTF-8/replacement scan, trailing-whitespace/tab scan, unfinished-marker scan, owned-path git status/diff-check, and secret scan all clean.

Frozen RESULT SHA-256 prepared for durable registration:
$hash.

The RESULT is frozen read-only before durable completion; RESULT.sha256 carries the same digest.
