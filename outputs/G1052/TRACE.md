# G1052 TRACE — common Hilbert-space equivalence/non-equivalence audit

Date: 2026-09-01 (+08:00)  
Durable child: `goldbach-g1052-260901`  
Logical session: `s_e228dcd145394bd3581732ec`

## T00 — scope and evidence gate

Read `00_RESEARCH_PROTOCOL.md` and `tasks/G1052.md`. G1052 is not STRICT BLIND.

Positive inputs were checked read-only and SHA-256-valid before use:

```text
65d2bc0322b2183c2f1270d1f8ef530160fb28a55b24a57277213c174505df87  outputs/G991/RESULT.md
4c47a5b181067e17e8de53cbebbed2c3b3e620b4e98ed84adf952902cf725af4  outputs/G933/RESULT.md
70012bf79d47e9884c82a76a104b039a2ebe963fc5f77b1c084bb1812aff21a9  outputs/G989/RESULT.md
352a1a01714fc57095709f2e1a99622fb0fd12bddc85979795307adb23582ba0  outputs/G867/RESULT.md
```

Important provenance update: G991 had correctly treated G989 as provisional at the earlier G991 gate. At the G1052 gate G989 is now read-only with matching sidecar and can be used positively.

No new literature theorem is used positively. The new argument uses only frozen project algebra, finite Fourier orthogonality and Hilbert-space Cauchy. The target `N` remains one fixed adversarial sufficiently large even integer. No target averaging, Lean/lake or push.

## T01 — common physical evaluation map

For each legal large `D`, use frozen G867 injectivity to identify the physical `(h,p_1)` packet with a coefficient vector `c_D` on an occupied frequency set `U_D`, with energy `E_D=||c_D||_2^2`.

Define

```text
H = direct sum_D l2(U_D)
P = l2(physical p2 family)
(V_D c)(p) = b_{2,D}(p) sum_u c(u) e_D(u p^{-1})
```

Then:

- diagonal sampled moment is `||V_D c_D||^2`;
- cross kernel is `<V_{D1}c_{D1},V_{D2}c_{D2}>`;
- G991 energy is exactly `||sum_D mu(D) rho_D V_D c_D||^2`.

This gives the common Hilbert space before any new inequality.

## T02 — common-lcm nonzero-frame calculation

For `M=[D1,D2]`, lift frequencies by `iota_i(u)=(M/D_i)u mod M`.

For physical sample weight

```text
w12(p)=b_{2,D1}(p) conjugate(b_{2,D2}(p))
n12=sum_p w12(p)
```

define the weighted sampler `sigma12` on inverse-prime residues modulo `M`, then center it against the exact nonzero additive frame:

```text
nu12(x)=sigma12(x)-n12/(M-1) for x != 0
nu12(0)=0.
```

Let `B12` be the complete nonzero-frame matrix and `K12` the centered matrix. Exact algebra gives

```text
G12 = n12/(M-1) B12 + K12.
```

G991's cross-resonance theorem determines `B12`:

- diagonal: `BDD = D I - J`;
- distinct levels: `B12=-J`, because full complete cross-Parseval is zero and removing `x=0` subtracts exactly one from every matrix entry.

Thus

```text
GDD = nD/(D-1)(D I-J)+KDD,
G12 = K12 - n12/(M-1)J12  (D1 != D2).
```

The first is G989's matrix decomposition. The second is the exact cross-level analogue.

## T03 — G991 all-residue versus G989 nonzero-frame centering

For distinct levels, G991's all-residue centered block equals the raw block `G12`, because its complete all-residue cross Fourier block is zero.

Therefore

```text
D991_12 = K12 - n12/(M-1) J12.
```

On physical vectors the correction is

```text
-n12/(M-1) S_D1 conjugate(S_D2),
S_D=sum_u c_D(u)=A_D(0).
```

Hence the two centering conventions are not algebraically identical.

## T04 — rank-one cross correction is power-small

On the G991 hard region `M>P^2 L^C`, use

```text
|n12| <= n_* L^{O(1)},      n_* << P/log P,
|S_D|^2 <= m_* E_D,         m_* << HP/log P L^{O(1)},
#levels << X,
D ~ X.
```

Absolute Cauchy gives

```text
|R_hard| << n_*/(P^2 L^C) * X L^{O(1)} m_* sum_D E_D.
```

Relative to G991 critical energy `X sum_D D E_D ~ X^2 sum E_D`, the ratio is

```text
<< n_* m_*/(P^2 X) L^{-C+O(1)}
<< H/(X (log P)^2) L^{-C+O(1)}
= Q^{eta-1} L^{O(1)-C}, eta in (1/7,1/6).
```

Thus the correction is fixed-power small (`Q^{-6/7+o(1)}` to `Q^{-5/6+o(1)}`) and the two cross-centerings are equivalent for every fixed logarithmic target after the explicit correction is recorded.

## T05 — G933 versus G989

On one diagonal level:

```text
D933 = GDD - nD I
KDD  = GDD - nD/(D-1)(D I-J)
```

so

```text
KDD = D933 + nD/(D-1)(J-I).
```

On the physical vector this is G989's scalar shift

```text
<KDD> = <D933> + nD qD,
qD=(|S_D|^2-E_D)/(D-1).
```

The exact difference-spectrum Pythagorean identity is

```text
sum_{k!=0}|C_D(k)|^2
= (|S_D|^2-E_D)^2/(D-1)
  + sum_{k!=0}|C_D(k)-qD|^2.
```

Therefore G933's raw-energy sufficient criterion implies G989's balanced criterion. The converse does not hold because the deterministic first term can be large; this is exactly G989's corrected obstruction.

## T06 — centered same-level and raw same-level are equivalent at fixed-log scale

The deterministic nonzero-frame density operator has norm

```text
<= nD D/(D-1) << P/log P * L^{O(1)}.
```

Since `D~Q/polylog`, `P=Q^beta`, `beta<1`, this is smaller than `D L^{-R}` for every fixed `R` once `Q` is sufficiently large.

Therefore a fixed-log bound for the centered diagonal block is equivalent, up to a power-small baseline, to the same fixed-log bound for the raw sampled Gram block.

## T07 — implication G989 -> G991

Assume for every legal physical level packet

```text
|<c_D,KDD c_D>| << D E_D L^{-2A-C_*}.
```

By T06,

```text
||V_D c_D||^2 << D E_D L^{-2A-C_*}.
```

Then the exact common-space G991 energy satisfies

```text
||sum_D z_D V_D c_D||^2
<= (#levels) sum_D |z_D|^2 ||V_D c_D||^2
<< X sum_D D E_D L^{-2A-C_*+O(1)}.
```

Choosing `C_*` to pay the fixed restoration/tensor coefficient budget gives exactly the G991 `L^{-2A}` energy target, hence `L^{-A}` after the outer physical `p2` Cauchy.

So a uniform G989-type same-level theorem closes G991 even without using Möbius cancellation. The coefficient-uniform operator version is stronger but also sufficient.

## T08 — non-implication G991 -> G989

G991's hard successor contains only `D1!=D2`, only the hard-lcm region, and only the physical signed coefficient family `mu(D)rho_D`. It is therefore silent about the diagonal block `KDD`, while G989's operator theorem is a diagonal coefficient-uniform statement.

Hence there is no logical implication from G991 hard signed covariance to G989 same-level operator/energy control. This asymmetry is structural: G991 explicitly benefits from the fact that its diagonal is already `X^{-1}` below the signed-family critical scale.

## T09 — single common successor theorem

A clean operator theorem sufficient for both is

```text
||KDD||_{l2(U_D)->l2(U_D)} << D L^{-2A-C_*}
```

uniformly for all legal large levels/cells.

However full operator norm is not needed. The weakest common physical successor isolated here is only the quadratic-form statement on the actual inherited coefficient vector:

```text
|<c_D,KDD c_D>| << D E_D L^{-2A-C_*}.
```

This directly solves the G989 physical branch and, by T07, closes G991.

No frozen project theorem proves either statement.

## T10 — diagnostic checker

Created `outputs/G1052/CHECKER.py`, stdlib-only. It verifies finite versions of:

- distinct-level complete cross frame = 0;
- distinct-level nonzero frame = `-J`;
- diagonal nonzero frame = `D I-J`;
- `G=n/(M-1)B+K`;
- the exact G933/G989 matrix and scalar rank shift;
- G989's Pythagorean raw/balanced energy identity.

Recorded output:

```text
CROSS M=1001 full=1.470e-13 nonzero_frame=1.464e-13 decomp=0.000e+00
DIAG D=77 frame=5.371e-15 matrix_shift=4.441e-16 scalar_shift=4.190e-15
PYTHAGORAS err=2.487e-14 raw=29.875000 floor=0.266447 balanced=29.608553
G1052_COMMON_SPACE_CHECK_PASS
```

Finite checks are diagnostic only; all promoted identities have direct proofs in RESULT.md.

## T11 — final status

New proved content:

1. explicit common Hilbert-space/Gram representation of G991 and G989;
2. exact nonzero-frame block formula simultaneously covering diagonal and distinct levels;
3. exact rank-one relation between G991 all-residue cross centering and G989-style nonzero-frame cross centering;
4. fixed-power deletion of that cross rank-one correction on the G991 hard region;
5. exact implication chain showing uniform G989 physical same-level control closes G991;
6. exact theorem-scope non-implication in the reverse direction;
7. weakest common physical successor theorem identified.

Open:

- the centered physical diagonal covariance theorem;
- its stronger coefficient-uniform operator version;
- M2 deletion;
- binary Goldbach.

## T12 — frozen final state

Final owned-file scope before sidecar creation contained only `CHECKER.py`, `RESULT.md`, and `TRACE.md` under `outputs/G1052`; `git status --short -- outputs/G1052` showed only the untracked G1052 directory and `git diff --check -- outputs/G1052` returned cleanly.

`RESULT.md` was frozen read-only after computing

```text
SHA-256 9d0c94d32cbea851e9eb1953a07a34eebf96c237546c723884009b7bb84b0746
```

Sidecar `RESULT.sha256` was written in standard `hash  path` form. Pre/post-freeze Local Shell `secret_scan` on `outputs/G1052` returned no findings.

LWS durable completion succeeded:

```text
child_task_id: goldbach-g1052-260901
durable_task_status: completed
completion_ref: outputs/G1052/RESULT.md@sha256:9d0c94d32cbea851e9eb1953a07a34eebf96c237546c723884009b7bb84b0746
```

Goldbach remains OPEN.
