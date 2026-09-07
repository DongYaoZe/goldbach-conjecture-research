# G1075 TRACE

Date: 2026-09-02 (+08:00)
Durable child: `goldbach-g1075-260901`
Logical session: `s_841484472b17c6371390d218`

## 0. Task and protocol

Task packet:

`tasks/G1075.md` — Actual weighted discriminant-fiber bound for I30.

Objective: compute and bound the true maximum weighted discriminant fiber `omega` in the repaired packet and test whether the actual geometry yields

`D_eff >= P^(1+2 eta+epsilon)`.

Task SHA-256 at read gate:

`2b9021a3ea2029d216d6d0b3e4f5b0882c60aeef34a9e43fc064567b528356a4`.

Research protocol SHA-256:

`67fac6d6ac80dd8ba8158a0b240474d182701bcbe4b7fbc4e40ee5d4687e7ad3`.

`tasks/G1075_PROMPT.txt` identifies the persisted LWS child as `goldbach-g1075-260901`. The first attempted binding used the current-date suffix `260902` and failed with `unknown child dispatch`; repository lookup then recovered the exact persisted id and the child was successfully bound to logical session `s_841484472b17c6371390d218`.

No STRICT BLIND fence occurs in G1075. Broad repository search was therefore legal, subject to explicit status/provenance for unfinished siblings.

No Lean/lake. No push. Writes are confined to `outputs/G1075`.

---

## 1. Dependency reconstruction

The current repaired I30 frontier was reconstructed from the maintained Route431 synthesis and frozen children.

Read/hash-checked positive project inputs:

```text
de52267e271b607bfa494ee5a1db74f0af953bb571e27ecc9236f8a1ad5cc3f1  outputs/G792/RESULT.md
ed5bbd9017c45e8f923481d44a94f1885e3f33bc3bc5cabf0d817ae6077607d1  outputs/G837/RESULT.md
b871ee884723054d42eee77839d03057051dd39e31b5e76154f3a50246b629c6  outputs/G886/RESULT.md
c2506e6645501819f123bfe910927d5d2716b08f3862b28d4e40b87daec26439  outputs/G951/RESULT.md
213240ebf4f9665805cbc98f717f073b3c60f90f5c626841c249b09fe74fd89b  outputs/G953/RESULT.md
fb30b9da172f7022b6484194eec3b3472e240f220df03d5f80780941d48458a9  outputs/G1009/RESULT.md
1d9ded5be9bbb74e7431df810c94beb5f1f1270322832b86657d86cbb2f8f04a  outputs/G1013/RESULT.md
52260c100685ea22b766cb418e9358292fe2281f64f958f83fd7b45e96d92040  outputs/G949/RESULT.md
8a37fec8ee8bfca3bb4e0f25a1bca1e42b39ce65018c8218aed5ac0dfbaf936f  synthesis/PARENT_ROUTE_431_I30_wave37_joint_calibration_frontier.md
```

Important status exclusions:

- `outputs/G1010/RESULT.md` existed but was writable (`readonly=False`) at the G1075 gate. It was read only as comparison/status evidence and is not used as a frozen positive premise. Its current gate hash was `bc5a1fd683d38b6af73e4874dec5f42f24666d15664ec583b00d108bde8efe20`.
- `outputs/G1074/RESULT.md` was checked twice and was absent both times. G1074 is not used.
- `outputs/G950/RESULT.md` remained writable; its weight theorem is used only through the hostile-frozen G1013 audit.

No new external theorem is imported positively by G1075. New mathematics is finite nonnegative-weight algebra; source-facing results enter only through the frozen project inputs above.

---

## 2. Repaired geometry extracted from the dependencies

From frozen G886:

- on one clean repaired `O x O` orbital cell, the theorem-facing common-k discriminant is
  `Delta = 4AB mod C`;
- `r,r'` occur only in the scalar DFI/Gauss/product-character coefficient and do not move the discriminant;
- fixed cusp numerators are restricted root selectors; the clean full quadratic discriminant is restored only by coherent cusp recombination;
- generalized cusp width does not inflate the material discriminant conductor;
- the frozen ancestry deliberately does not provide a universal physical formula for `(A,B,C)` on every `O x O` convolution descendant.

From frozen G792:

- the two moving spectra and the geometric `O x O` orbital expansion are the spectral and geometric sides of one nonseparable pair-pretrace;
- a spectral pair is not automatically an independent geometric discriminant sample.

From frozen G953:

- after positivity the theorem-facing weight is the actual nonnegative squared post-DFI coefficient;
- on a fixed conductor the correct quantity is `D_eff=W/omega`;
- the top fixed-C threshold is `D_eff >= P^(1+2 eta+epsilon)` with fixed positive margin;
- on one fixed repaired orbital cell the physical far shift family has at most `P^(1+o(1))` states.

From frozen G1013:

- after coherent cusp recombination the physical smooth h-vectors have a common `P^epsilon`-rank approximation to arbitrary fixed power accuracy;
- this removes arbitrary moving-vector coding but does not prove discriminant transversality or scalar coefficient anti-concentration.

From G1009/Route431:

- moving conductors cannot simply be pooled as fixed-C discriminants;
- a general repaired cell has only a residue-class discriminant `[4AB]_C`, not a canonical small ordinary integer shared across moving conductors;
- even the favorable equal-slope fixed-small-D corridor has only critical `O(P)` conductor support.

---

## 3. Independent reconstruction of the actual weighted state

After collapsing every label that does not define an independent theorem-facing geometric discriminant, write the fixed-C state as `(u,d)`:

- `d` = genuine physical far shift;
- `u` = only genuine physical/convolution orbital information needed to determine `(A,B)` at this conductor;
- `Delta_{u,d}=4A_{u,d}B_{u,d} mod C`;
- `w_{u,d}>=0` = total actual post-DFI squared mass above this geometric state.

This collapse does not discard weights. It sums representation refinements into the unique genuine geometric state on which they sit.

For each orbital cell:

`F_u(delta)=sum_{d:Delta_{u,d}=delta} w_{u,d}`,

`W_u=sum_delta F_u(delta)`,

`omega_u=max_delta F_u(delta)`,

`D_u=W_u/omega_u`.

Globally:

`F(delta)=sum_u F_u(delta)`,

`W=sum_u W_u`,

`omega=max_delta F(delta)`,

`D_eff=W/omega`.

This is the literal true weighted-fiber quantity requested by G1075.

---

## 4. New exact lemma

Set

`Omega=sum_u omega_u`,

`D_d,harm=W/Omega`,

`U_sep=Omega/omega`.

Then exactly

`D_eff = D_d,harm * U_sep`.

Also

`1/D_d,harm = sum_u (W_u/W) / D_u`,

so `D_d,harm` is the `W_u/W`-weighted harmonic mean of the within-cell supports.

Bounds:

- `1 <= U_sep`, since for each delta, `sum_u F_u(delta) <= sum_u omega_u`;
- `U_sep <= #active u`, since `omega >= max_u omega_u`;
- `D_u <= #active d in u <= P^(1+o(1))`;
- hence `D_d,harm <= P^(1+o(1))`.

This factorization separates two logically different resources:

1. weighted d-direction spreading inside orbital cells;
2. weighted separation of the heavy fibers of different orbital cells.

---

## 5. Threshold test

The desired theorem is

`D_eff >= P^(1+2 eta+epsilon)`.

Because `D_d,harm <= P^(1+o(1))`, this would force

`U_sep >= P^(2 eta+epsilon-o(1))`.

This is only a necessary condition. Current frozen inputs do not even prove `D_d,harm >= P^(1-o(1))`; the nonnegative mass may, in principle under the currently certified axioms, concentrate on one discriminant fiber inside each orbital cell.

Therefore the sharp exact target is the global weighted anti-concentration inequality

`omega <= W P^(-1-2 eta-epsilon+o(1))`.

No frozen input proves it.

A clean two-stage sufficient replacement would prove both

`D_d,harm >= P^(1-o(1))`

and

`U_sep >= P^(2 eta+epsilon+o(1))`

with enough fixed margin for restoration. Neither is available.

---

## 6. Diagnostics

Created `outputs/G1075/CHECKER.py` using only the Python standard library.

The diagnostic tests:

- exact factorization on rational nonuniform weights;
- aligned orbital discriminant images (`U_sep=1` despite many orbital labels);
- disjoint orbital images (ideal `U_sep=#u`);
- complete concentration (`D_eff=1`).

The latter examples are not claimed as physical I30 witnesses. They are sharp finite examples showing that the current abstract nonnegative-weight/cardinality information cannot imply the desired lower bound.

---

## 7. Successor theorem isolated

Fixed-C minimal target:

`max_delta sum_{u,d:Delta_{u,d}=delta} w_{u,d}`

`<= P^(-1-2 eta-epsilon+o(1)) sum_{u,d} w_{u,d}`.

Every quantity must be the actual repaired post-DFI mass after coherent cusp recombination and the physical one-count.

Illegal replacements:

- counting `r,r'` again as discriminant states;
- multiplying spectral cardinality by geometric cardinality;
- treating cusp/width labels as independent discriminants;
- using unweighted bounded fibers without scalar mass anti-concentration.

If the useful orbital variable moves the conductor, the successor must instead be a genuine moving-`(C,Delta)` weighted Gram / relative-trace theorem before final positivity.

---

## 8. Classification

New proved lemma:

- exact two-stage identity `D_eff=D_d,harm U_sep`;
- exact necessary orbital-separation threshold from the fixed d-cardinality ceiling.

Frozen proved inputs:

- repaired discriminant independence from `r,r'`;
- physical `d` cardinality ceiling;
- low-rank coherent h-weight interface;
- fixed-C weighted discriminant threshold.

Open:

- actual d-weight anti-concentration;
- actual cross-orbit discriminant separation;
- requested `D_eff >= P^(1+2 eta+epsilon)`;
- I30;
- Goldbach.

No target averaging. No sign reuse after positivity. No Lean/lake. No push.
---

## 9. Completion and acceptance

Final checker: `G1075 CHECK PASS`.

Secret scan: zero findings.

`RESULT.md` was frozen read-only with SHA-256

`acd091c9f0f9417bff9441a696ab1094c23e0a3fe82adbdfdf8bac7d10671940`.

`RESULT.sha256` was written with that digest.

LWS durable child completion succeeded:

`goldbach-g1075-260901` -> `COMPLETED`

completion ref:

`sha256:acd091c9f0f9417bff9441a696ab1094c23e0a3fe82adbdfdf8bac7d10671940`.
