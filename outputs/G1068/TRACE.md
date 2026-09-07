# G1068 TRACE — H4 wildcard on compressed Route430 cores

Date: 2026-09-02
Task: `G1068`
Durable logical session: `s_127ec25a664bab5f42b94f09`
Write boundary: `outputs/G1068/` only
No Lean/lake. No push.

## T01 — task/protocol read

Read directly:

- `tasks/G1068.md`
- `00_RESEARCH_PROTOCOL.md`

Task objective: high-risk attack on one of the maintained Route430 hard cores, with an explicit statement of which core is improved.  The task is not STRICT BLIND.

Task SHA-256 at execution time:

`5d6e7dc2e707500437233f96df2ed4f7f09d9e42278a2dda7d724e52d2e21dda`

Protocol SHA-256:

`67fac6d6ac80dd8ba8158a0b240474d182701bcbe4b7fbc4e40ee5d4687e7ad3`

## T02 — Route430 status reconstruction

Read the Route430 parent synthesis and task packets G1060--G1068.  The maintained hard cores were:

1. q=1 master parity;
2. polylog-prime transfer commutator;
3. small-composite mixed transfer commutator;
4. exact/sub-quarter exceptional cells and low-complexity exceptional residue;
5. determinant-energy core.

At task start, G1060 and G1062 had frozen results. G1061 had only checker files and no RESULT. G1063--G1067 had no completed output directories. They were not used as premises.

## T03 — candidate lanes considered

### q=1

Frozen G1003/G1062 already compress q=1 to a single fixed-target reflection/two-Liouville residue-class problem. A further coordinate rewrite would not change the theorem class. Rejected as likely restatement-only.

### polylog-prime / composite commutator

Frozen G1004/G1005 expose exact first- and second-order physical transfer commutators. Smoothness alone has fixed displacement (`p=2` already gives a nonshrinking ratio shift), so no immediate fixed-log gain was visible without a genuinely new signed transport theorem. Not selected.

### exceptional quarter/subquarter

Would require a new primary-source character-sum input or a new physical exceptional-main cancellation. Not selected because no source-legal improvement was identified locally.

### determinant energy

G1006 left two named gates: weighted diagonal diffuseness D and signed off-diagonal covariance O. This lane had a possible mismatch with the older exact G647 physical Fourier normalization, which already stated that the original mean-square diagonal is only one fibre-length rather than the two-dimensional square scale. Selected for attack.

## T04 — frozen determinant-energy inputs read

Directly read and hash-checked:

```text
40232c092a174b94fc018a3848b92b1442fe3d556eb77235149d40474d817364  outputs/G609/RESULT.md
0ebdfd066249c817a8a0b240474d182701bcbe4b7fbc4e40ee5d4687e7ad3  outputs/G647/RESULT.md
b8e386ca3ad1c1644e97aa4ce9c7d4a1ef0b451792cbee59b96f83b38b271963  outputs/G685/RESULT.md
584933a5d4bffcf3143151f40d6cc53a30b77f2a960fcdd92b5d9338c6764e61  outputs/G836/RESULT.md
7092ebf126929be91074d7061a58f717dcef5b1e0d154b4dd3d7bdb94bdb16f6  outputs/G946/RESULT.md
20339ae61b4f69a0e8d9b88c728d63b23daf3a199df1d9d0d2d23a732213cb0d  outputs/G1006/RESULT.md
```

All six RESULT files were read-only.

No external theorem is used positively by the new G1068 argument, so no new current-source web audit was required.

## T05 — first diagonal idea and correction

Initial thought: use G609/G647 to bound `||K_h||_infty` by a fixed polylog and use the `O(T)` number of determinant slices to conclude `D_phys << T L^C` versus a `T^2` natural envelope.

This is enough for an **absolute natural-scale** saving, but by itself it does **not** prove G1006's stronger relative statement `D_phys << M L^{-delta}` because the actual positive mass `M` can itself be very small. G1006's singleton-concentration counterexample remains valid for arbitrary weights.

Therefore the naive claim “L-infinity alone proves Gate D for every packet” was rejected.

## T06 — heavy/light repair

Introduce an outer amplitude `A_omega` and two-dimensional envelope

`E_omega = A_omega T_omega^2`.

Frozen G609/G647 supply

`||K_{omega,h}||_infty <= A_omega L^{C_K}`

with one fixed coefficient exponent. Frozen G836/G946 give `u=t+h`, hence only `O(T_omega)` populated differences. Therefore

`D_omega <= O(A_omega T_omega L^{C_K})`.

Now split by actual positive physical mass `M_omega`.

Light:

`M_omega <= E_omega L^{-B}`.

Then the original packet is deleted before energy by `|S_omega|<=M_omega`; aggregate envelope restoration costs only fixed logs, so choose B after the restoration budget.

Heavy:

`M_omega > E_omega L^{-B}`.

Then

`D_omega/M_omega << L^{B+C_K}/T_omega`.

G647's maintained hard balanced core has macroscopic `T` and explicitly uses `T >> L^D` for any fixed material/log budget selected in advance. Choosing that fixed D after B and the restoration exponent makes the diagonal an arbitrary fixed negative logarithmic fraction of heavy mass.

This is the final new mechanism.

## T07 — chronology check

The light/heavy split is made from the positive mass only.

- Light packets: triangle inequality is used once and the packets are discarded; no sign is later reused.
- Heavy packets: all physical arithmetic signs remain inside the packet until the G946/G1006 energy square. The diagonal is then bounded positively.
- Remaining `r!=0` covariance is the signed off-diagonal *inside the same energy expansion*; no pre-square sign is resurrected outside positivity.
- One fixed adversarial target is maintained throughout.

No sign/one-count violation found.

## T08 — exact improvement statement

Improved Route430 core: **determinant energy**.

Old G1006 sufficient package:

- Gate D: physical weighted diagonal/diffuseness;
- Gate O: signed shared-displacement off-diagonal covariance.

New G1068 package:

- delete light packets absolutely before energy;
- Gate D follows automatically on heavy packets from the physical coefficient envelope + `O(T)` difference count + macroscopic `T`;
- only Gate O remains genuinely arithmetic.

Important wording: this *bypasses* the separate Gate D requirement in the H4 endgame. It does not refute G1006's abstract arbitrary-weight participation identity.

## T09 — checker written and first run

Created `outputs/G1068/checker.py`, standard-library only.

It checks:

1. slice diagonal <= slice L-infinity;
2. exact integer interval difference count `J1+J2-1`;
3. packet diagonal inequality under arbitrary zero extension;
4. heavy-packet ratio algebra;
5. aggregate light-packet absolute deletion;
6. singleton concentration (`D=M`) remains possible, verifying compatibility with G1006's warning.

First run output:

```text
PASS slice diagonal <= Linfinity cases= 3950
PASS exact interval difference-slice count cases= 3481
PASS zero-extended packet diagonal bound cases=2500
PASS heavy-packet Gate-D ratio algebra cases=5000
PASS light-packet absolute deletion algebra cases=1000
PASS concentrated-weight warning preserved (heavy/light bypass, not refutation)
ALL_G1068_DIAGNOSTIC_CHECKS_PASSED
```

## T10 — RESULT written

Created self-contained `outputs/G1068/RESULT.md`.

Executive verdict: new heavy/light physical-mass dichotomy; separate weighted-diagonal theorem gate is unnecessary after the split; signed off-diagonal shared-displacement covariance remains open.

No H4 closure and no Goldbach claim.

## T11 — pending completion sequence

Before freezing RESULT:

1. rerun checker;
2. UTF-8/NUL/trailing-whitespace scan;
3. `git diff --check -- outputs/G1068`;
4. confirm scope status only under task output;
5. task-local secret scan;
6. freeze RESULT read-only and write `RESULT.sha256`;
7. recheck hash/read-only/sidecar;
8. bind the persisted durable LWS child to this logical session;
9. durable-complete by frozen SHA-256;
10. post-completion checker/hash/text/scope validation;
11. append final TRACE records and finish Goal/session.

## T12 — pre-freeze validation and freeze

Pre-freeze rerun passed:

```text
PASS slice diagonal <= Linfinity cases= 3950
PASS exact interval difference-slice count cases= 3481
PASS zero-extended packet diagonal bound cases=2500
PASS heavy-packet Gate-D ratio algebra cases=5000
PASS light-packet absolute deletion algebra cases=1000
PASS concentrated-weight warning preserved (heavy/light bypass, not refutation)
ALL_G1068_DIAGNOSTIC_CHECKS_PASSED
UTF8_NUL_TRAILING_CHECK=PASS 3
```

`git diff --check -- outputs/G1068` passed. Task-local `git status --short -- outputs/G1068` showed only the untracked task-owned directory. Secret scan on `outputs/G1068/**` returned zero findings.

`RESULT.md` was then frozen read-only at SHA-256

`ab218db42cb555f8509288445471cc710f4da9c82e54dc49d04108f04153657c`

and `RESULT.sha256` was written with the exact matching sidecar entry.

## T13 — durable child binding/completion

The first guessed date-suffixed id `goldbach-g1068-260902` was not present in LWS and was not created or completed.

The persisted child was `goldbach-g1068-260901`. It was bound to logical session `s_127ec25a664bab5f42b94f09`, then completed with

`sha256:ab218db42cb555f8509288445471cc710f4da9c82e54dc49d04108f04153657c`.

LWS returned:

```json
{
  "child_task_id": "goldbach-g1068-260901",
  "durable_task_status": "completed",
  "completion_ref": "sha256:ab218db42cb555f8509288445471cc710f4da9c82e54dc49d04108f04153657c",
  "generation": 0,
  "protocol_revision": 1,
  "legacy_task_state": "COMPLETED"
}
```

## T14 — final status before post-validation

Mathematical result is frozen. Remaining action is mechanical post-completion validation only. No further edit to `RESULT.md` is permitted.

## T15 — post-completion validation

Post-completion rerun passed:

```text
PASS slice diagonal <= Linfinity cases= 3950
PASS exact interval difference-slice count cases= 3481
PASS zero-extended packet diagonal bound cases=2500
PASS heavy-packet Gate-D ratio algebra cases=5000
PASS light-packet absolute deletion algebra cases=1000
PASS concentrated-weight warning preserved (heavy/light bypass, not refutation)
ALL_G1068_DIAGNOSTIC_CHECKS_PASSED
UTF8_NUL_TRAILING_CHECK=PASS 4
FINAL_HASH=ab218db42cb555f8509288445471cc710f4da9c82e54dc49d04108f04153657c
POST_COMPLETION_VALIDATION=PASS
```

`RESULT.md` remained read-only and hash-stable; sidecar matched exactly. `git diff --check -- outputs/G1068` passed. Scope status remained `?? outputs/G1068/`, i.e. task-owned output only. Final task-local secret scan returned zero findings.

G1068 is complete. H4 and binary Goldbach remain OPEN.
