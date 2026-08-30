# G424 TRACE

## Scope / durable session

- Task: G424 conditional H5 end-to-end integrator after Wave10 candidates.
- Durable child: `goldbach-g424-260830`.
- Fresh logical session: `s_7ae328c16a695bcf2f20273a`.
- Active run: `r_38826090a825992edfaf5aaa`.
- Hard write scope respected: only `outputs/G424/*` was intentionally written.
- No Lean/lake. No push.

## Sources read

Task/protocol:
- `00_RESEARCH_PROTOCOL.md`
- `tasks/G424.md`

Certified parent synthesis:
- Route153
- Route156
- Route158
- Route160
- Route161
- Route162
- Route169
- Route170

Explicitly permitted Wave10 candidate results:
- `outputs/G402/RESULT.md`
- `outputs/G404/RESULT.md`
- `outputs/G405/RESULT.md`

Blind duplicate status checked twice during integration:
- G415: no RESULT available
- G416: no RESULT available
- G417: no RESULT available

Their task packets were read only to identify the intended blind-audit correspondence:
- G415 duplicates G404;
- G416 duplicates G402;
- G417 duplicates G405.

Primary theorem material independently inspected:
- Fouvry--Shparlinski 2011 cached primary text (`outputs/G381/fouvry_shparlinski_2011.txt`), including the Lemma-2.4/Corollary-2.6/Lemma-2.7 interfaces used by the certified routes and G402/G405.
- Baker 2012 cached primary text (`outputs/G206/sources/baker_2012.txt`), especially Lemmas 9--11 and the following Theorem-2 proof architecture used by G404.

No missing blind-duplicate conclusion was inferred.

## Integration log

1. Disjointized H5 first by original physical overlap `(q,m)>1` versus reduced reciprocal root `(q,m)=1`. Confirmed Route156 numerator descent `(K_j,q)>1` is a different gcd anatomy.
2. Reconstructed the Route162 primitive-squarefree shapes and exact breakpoints.
3. Applied certified Route169 T0 deletion through `beta<9/16`.
4. Applied certified Route170 one-medium deletion. This gives certified reduced-root closure through `beta<7/13`, leaving `h<=tau<=c` on `7/13<beta<13/24`.
5. Overlaid G404 conditionally. If promoted, it deletes exactly that residual collar, extending reduced primitive-squarefree closure through `beta<13/24` on fixed-margin cells.
6. Overlaid G405 conditionally. Exact geometry: upper U1 collar survives before `9/16`; lower U1 collar is born at `9/16` where `b=ell`; the same beta is Route169's sharp T0 wall; at `7/12`, `ell=h` and the G405 central window collapses.
7. Checked the `4/7` high-beta anatomy. M1/M2 appear there, but are never the only current survivors because T0 and U1 collars remain.
8. Reconstructed the certified Route160/161 squarepart good-window map and kept squarepart no-good anatomy distinct from primitive Route162.
9. Overlaid G402 conditionally on the pure-tiny squarepart branch only. Recorded its exact piecewise `nu` lower boundary and beta projection to `<3/4`; did not promote its non-certified theorem.
10. Restored equality/theorem collars and physical overlap as explicit survivor buckets.

## Exact checker

Created `outputs/G424/h5_map_check.py` using exact `fractions.Fraction` arithmetic.

It checks:
- all beta breakpoint orderings;
- G404 closure strip;
- U1 crossover identities;
- high-beta M1/M2 ordering and exclusion inequalities;
- G402 piecewise-boundary continuity, squarefree wall, and `3/4` projection collapse.

Checker output: PASS.

## First exact remaining targets

Certified-only first target:
- primitive squarefree one-medium collar `7/13<beta<13/24`, `1-beta<=tau<=12beta-6`.

Conditional on all Wave10 candidates passing:
- squarefree T0 for `beta>9/16`;
- later U1 upper collar;
- later U1 lower collar for `beta>9/16`;
- M1/M2 for `beta>4/7`;
- squarepart non-tiny no-good anatomy and pure-tiny cells outside G402 wedge;
- original physical overlap `(q,m)>1`;
- theorem/anatomy boundary collars.

Goldbach remains OPEN.

## Finalization

- RESULT.md frozen read-only.
- SHA-256: `062f36b296200196cea3c4cc49c851be0d4f0f1ccea53a0db2636cc9b7971076`.
- Final exact checker and write-scope validation performed after freeze.
