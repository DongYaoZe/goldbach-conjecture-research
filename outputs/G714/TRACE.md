# G714 TRACE

Date: 2026-08-31
Durable child: `goldbach-g714-260831`
Logical session: `s_dfe43680e6e22e2dd0c9d36b`

## Scope and fence

Task: strict-blind replay of the H4 quadratic-discriminant factor-switch, starting from hostile-certified Route345.

Hard write scope: `outputs/G714` only.

Blind prohibition before provisional freeze:

- `outputs/G708`
- Route362
- Route367
- derivatives of those items

The prohibition was obeyed. `PROVISIONAL.md` was written and made read-only before any forbidden comparison source was opened.

Frozen provisional hash:

```text
14cce24a49f2631e8c50ae5da7c69420d6de38de6e940d669015860789b4171b  PROVISIONAL.md
```

## Session / durable binding

New logical session started:

```text
s_dfe43680e6e22e2dd0c9d36b
```

Durable child bound by:

```powershell
$env:PYTHONPATH='src'; python -m lws child-bind-session goldbach-g714-260831 --session-id s_dfe43680e6e22e2dd0c9d36b
```

Binding succeeded.

## Blind inputs read

1. `00_RESEARCH_PROTOCOL.md`
   - SHA-256 `67fac6d6ac80dd8ba8158a0b240474d182701bcbe4b7fbc4e40ee5d4687e7ad3`
2. `tasks/G714.md`
   - SHA-256 `430ec4fd659457980fc60de9e01b205d733e2e38f16da66e8961871e4cdcdb19`
3. `synthesis/PARENT_ROUTE_345_hostile_certified_H4_primitive_two_Liouville_reduction.md`
   - SHA-256 `49c2f29c4a63a59a6e6c536c019226a400730e0078c98f7e3a7eac686cda04ef`
4. `outputs/G681/RESULT.md`
   - SHA-256 `2403bf398d40d3713ae31e738cc6ab6f55ab36795d1a603735b65c7c58c44a4d`
5. `outputs/G685/RESULT.md`
   - SHA-256 `b8e386ca3ad1c1644e97aa4ce9c7d4a1ef0b451792cbee59b96f83b38b271963`
6. `synthesis/PARENT_ROUTE_331_hostile_certified_H4_primitive_determinant_cleanup.md`
   - SHA-256 `32e90abbd4508c430e4cb5ca6de556ed30f26d4e4e7fc44362c8bc4b5549e3ae`
7. `synthesis/PARENT_ROUTE_329_hostile_certified_integrated_H4_ratio_survivor.md`
8. `synthesis/PARENT_ROUTE_308_H4_linked_four_Mobius_growing_affine_target.md`
9. `outputs/G647/RESULT.md`
10. `synthesis/PARENT_ROUTE_287_hostile_certified_repaired_H4_target_gcd_descent.md`

No G708/Route362/Route367 material was opened in this phase.

## Blind derivation log

Starting packet:

```text
E=gX, E'=gX', n=hY, n'=hY'
r=ghs
X'-X=ahs
Y'-Y=-kgs
kgX+ahY=c2
XY'-X'Y=-c2 s
M=XY'
```

Key elimination:

```text
Y' = M/X
X' = X+ahs
kg(X+ahs)+ah(M/X)=c2
```

This gave the exact quadratic

```text
kg X^2 + (akgh s-c2) X + ah M = 0.
```

With `P=akgh`, its discriminant is

```text
Delta=(c2-Ps)^2-4PM.
```

Using `kgX+ahY'=c2-Ps`, this becomes

```text
Delta=(kgX-ahY')^2.
```

Defined signed root

```text
z=kgX-ahY'=kg(X+X')-c2.
```

Derived exact endpoint inverse

```text
X  =(c2-Ps+z)/(2kg)
X' =(c2+Ps+z)/(2kg)
Y' =(c2-Ps-z)/(2ah)
Y  =(c2+Ps-z)/(2ah)
```

and products

```text
M       =((c2-Ps)^2-z^2)/(4P)
M+c2 s  =((c2+Ps)^2-z^2)/(4P).
```

Multiplicity conclusion before comparison:

- signed `z`: exactly one;
- unsigned `z^2`: at most two.

Liouville factorization before comparison:

```text
lambda(M)lambda(M+c2 s)
 = lambda(c2-Ps-z)lambda(c2-Ps+z)
   lambda(c2+Ps-z)lambda(c2+Ps+z).
```

Counting diagnosis before comparison:

- exact signed switch is bijective;
- square condition is forced by the original physical factorization;
- therefore no state-count/log saving follows from square rarity.

`PROVISIONAL.md` was then frozen read-only before comparison.

## Diagnostic checker

Created:

```text
outputs/G714/check_g714.py
```

Blind checker initially verified:

- quadratic/discriminant identity;
- signed inverse;
- product reconstruction;
- four unit-slope Liouville identity;
- unsigned multiplicity `<=2`;
- signed multiplicity `=1`.

Observed blind output:

```text
PASS G714 quadratic discriminant / signed inverse: 6730 populated cases
PASS exact four unit-slope Liouville factorization
PASS unsigned square coordinate multiplicity <= 2; signed coordinate multiplicity = 1
```

After comparison, the checker was strengthened to verify the fixed-fibre root step `z -> z+2P`. Current checker hash:

```text
44ed747a5251702400607cb124b28ccafbd6813ac7dc804c9048eb61a74b7ce2
```

Finite checks are diagnostic only.

## Post-freeze comparison sources

Only after the provisional freeze:

1. `outputs/G708/RESULT.md`
   - SHA-256 `d76b1e6d9966d6664f689048d2e0ff0d8448c9305d2b0b7df06528b2c2419994`
2. `synthesis/PARENT_ROUTE_362_candidate_H4_quadratic_discriminant.md`
   - SHA-256 `c1c87b4dc72786440e3db5f558420db233a733dc6aa95517c09864151ac69342`
3. `synthesis/PARENT_ROUTE_367_wave31_full_breakthrough_frontier.md`
   - SHA-256 `479aeeefd0d4617cfa02cd473ade18264f1d3dcfed48ac42046ae72efcfce0ba`

Comparison result:

- exact agreement on the quadratic equation;
- exact agreement on the square discriminant;
- exact agreement on root `kgX-ahY'`;
- exact agreement on the four common-discriminant Liouville factors;
- exact agreement that the switch is theorem-facing and does not reduce state count;
- exact agreement on fixed-fibre root lattice step `2P`;
- no contradiction found.

G714 adds the explicit signed-root inverse and therefore upgrades the multiplicity bookkeeping from `<=2` to exact one-count when signed `z` is retained.

## Result classification

Promoted internally in `RESULT.md`:

- quadratic factor-switch: `proved_lemma`;
- square-discriminant identity: `proved_lemma`;
- signed endpoint reconstruction: `proved_lemma`;
- signed multiplicity one: `proved_lemma`;
- unsigned multiplicity at most two: `proved_lemma`;
- four fixed-slope Liouville factorization: `proved_lemma`;
- fixed-target reflection pairing: `proved_lemma`;
- counting gain from square condition: rejected;
- Route362 structural candidate: strict-blind independent PASS;
- fixed-log H4 cancellation: open;
- Goldbach: open.

No external theorem is used positively in the structural proof. Therefore no primary-source theorem is newly promoted here.

## Files written under G714

Expected owned files:

```text
outputs/G714/PROVISIONAL.md
outputs/G714/PROVISIONAL.sha256
outputs/G714/check_g714.py
outputs/G714/RESULT.md
outputs/G714/TRACE.md
```

Final `RESULT.sha256` is written only after RESULT stabilization and freezing.

## Safety / project constraints

- No Lean/lake.
- No push.
- No destructive operations.
- No shared synthesis edits.
- No target averaging.
- No physical sign reused after positivity.
- All writes confined to `outputs/G714`.

## Final verification ledger

Completed before durable completion:

- `python outputs/G714/check_g714.py` -> PASS;
- `git diff --check -- outputs/G714` -> PASS;
- owned-file scope inspection -> PASS; all writes are under `outputs/G714`;
- secret scan -> no findings;
- blind `PROVISIONAL.md` remains read-only with SHA-256 `14cce24a49f2631e8c50ae5da7c69420d6de38de6e940d669015860789b4171b`;
- final `RESULT.md` frozen read-only;
- final RESULT SHA-256:
  `3cf81719e2513783d5859da67f02cee404ef40ecfee3770ffc019e043127177b`;
- `RESULT.sha256` written with the same digest.

Durable completion executed successfully:

```text
child_task_id: goldbach-g714-260831
durable_task_status: completed
legacy_task_state: COMPLETED
completion_ref: sha256:3cf81719e2513783d5859da67f02cee404ef40ecfee3770ffc019e043127177b
```
