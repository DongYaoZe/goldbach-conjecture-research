# G820 TRACE 鈥?joint Stage-A/Stage-B signed theorem after possible Stage-B closure

Date: 2026-09-01
Durable child: `goldbach-g820-260901`
Logical session: `s_1848aed0091904c1328551cd`

## Protocol and scope

1. Read `tasks/G820.md` and `00_RESEARCH_PROTOCOL.md` first.
2. Confirmed fixed adversarial even `N`, no target averaging as a positive substitute, no Lean/lake, no push, and unique write scope `outputs/G820`.
3. Started a fresh Local Shell MCP durable Goal-mode session and a five-step plan: read dependencies, research, write, validate, complete.
4. Preserved physical signed/complex chronology throughout. No M枚bius/kappa/root-number sign was reused after positivity.

## Evidence read and status

Frozen / hostile-certified inputs directly read:

- `outputs/G725/RESULT.md`, SHA-256 `1bc15264b7c91a3d0edce92ec7f5eaea2ef09d6ea5c32fdf3596ad3871537e15` 鈥?unsplit centering-gauge invariance.
- `outputs/G722/RESULT.md`, SHA-256 `dd974fd7dd98b652ce62769d7a4b104febececcb9ee7ac1ea096161fa2be0ac7` 鈥?fixed-quotient Stage-A determinant/projective obstruction.
- `synthesis/PARENT_ROUTE_359_hostile_certified_U1_stageA_constant_projection.md`, SHA-256 `893601c5c3d8f9dcd51e9aea9ff29ab45609d50d194f70c1f901329740f4e625` 鈥?hostile-certified constant material projection.
- `outputs/G688/RESULT.md`, SHA-256 `5b9cf7aaa42903e550531c00d2e99ef80ba033515e0f629f509cdc56a33287f0` 鈥?A0/A1 split and exact local means/variances.
- `outputs/G703/RESULT.md`, SHA-256 `4a875f7ad34a827c2451436e2abb7c22d1a8d25c1ea1e0c0dc94b078bc5e92f8` 鈥?strict-blind duplicate of the A0 obstruction; A1 remains open.
- `outputs/G706/RESULT.md`, SHA-256 `b0bfa0d3d3acd0f5d95f2db67884e7fffc25268bccfc69c1589a6d49af879611` 鈥?phase collapse, Hermitian `c<->-c`, Poisson/fibre guardrails.
- `outputs/G724/RESULT.md`, SHA-256 `60a4365c6053b3e00e0acfcfecb803a2e1da6f929a7214a7024fc228c189e728` 鈥?two-sided slope tensor theorem interface.
- `outputs/G752/RESULT.md`, SHA-256 `6fcc04bfbb6cde1f702ceb64d1f1e988125306ee74b9403135ea5e547201795b` 鈥?hostile source/interface audit of G724 and prime-Fourier-admissibility guardrail.
- `outputs/G674/RESULT.md`, SHA-256 `7fdffcf545444de2b2aa31e52cf7c79c10e3550d294dcd2ee216926caaeecdcd` 鈥?exact singular-series centering and Euler truncation.
- `outputs/G776/RESULT.md`, SHA-256 `13124926d45d12829deaa27641eb6cccc7d74237bf2d97366ff72d5576d827d9`, with matching `RESULT.sha256` 鈥?frozen child candidate physical Stage-B attachment.

Project-level status was checked independently by searching current synthesis/audit files. The maintained frontier states that G776/Route382 is a **candidate** closure requiring hostile/strict-blind audit. `tasks/G812.md`, `tasks/G813.md`, and `tasks/G814.md` are precisely those audits; at the time of G820 execution no final `outputs/G813` existed. Therefore G820 never promotes G776 to certified Stage-B closure.

No unfinished sibling claim is used positively. No external analytic theorem is newly imported by G820, so no new primary-source theorem gate is needed.

## Research path

### A. Replayed G725 unsplit algebra

For each fixed bounded nonzero quotient `c`, kept the exact physical coefficient `W_omega` and wrote

`U_c = sum W (I - V_E)`.

Replayed Route342:

`I - V_E = (S_E-1)V_E + (I-S_E V_E)`.

This confirms G725's centering gauge but by itself leaves the entire unsplit covariance.

### B. Extracted the hostile-certified constant Stage-A mode

Used Route359/G688/G703 to split

`S_E - 1 = (A_E(c)-1) + (S_E-A_E(c))`.

Defined

`X_c = sum W V_E`,

`A1_c = sum W(S_E-A_E(c))V_E`,

`B_c = sum W(I-S_E V_E)`.

Then derived exactly

`U_c = (A_E(c)-1) X_c + A1_c + B_c`.

This suggested the natural new gauge

`J_c := sum W(I-A_E(c)V_E)`.

Direct algebra gives

`J_c = A1_c+B_c`

and

`U_c = kappa_E(c) X_c + J_c`, `kappa_E=A_E-1`.

This is the main G820 exact reduction.

### C. Quantified the Stage-B-closure question

Checked the maintained Stage-A status: G688 TRACE, G703 RESULT/TRACE and G706 all explicitly mark the centered nonconstant `A1` fixed-log theorem OPEN.

Therefore a hypothetical certified bound `B=O(TL^{-4-delta_B})`, `T=Q0P`, implies only

`U = X0 + A1 + O(TL^{-4-delta_B})`,

not `U=X0+small`.

By contrast, a direct signed theorem `J=O(TL^{-4-delta})` reduces U to the one scalar

`X0=sum_c kappa_E(c) X_c`.

This answers the task precisely: Stage-B closure alone is insufficient; Stage-B plus A1, or one joint A1+B theorem before positivity, gives the scalar reduction.

### D. Sharpened the scalar interface

Used frozen G706:

`X_{-c}=conj(X_c)`.

Since the constant local projection depends only on prime divisibility of `c`, `kappa_E(-c)=kappa_E(c)` and is real. Hence the complete oriented scalar is

`X0=2 sum_{c>0} kappa_E(c) Re X_c`.

Thus the final aggregate is literally one real scalar. It is weaker than per-`c` bounds because the bounded `c` fibres may cancel.

### E. Derived the explicit infinite flat constant projection

Starting from hostile-certified finite formula

`A_P(c)=2 prod_{l|c} l/(l-1) prod_{l not|c} l^2/(l^2-1)`,

used the absolutely convergent odd-prime base product

`prod_{l>2}(1-1/l^2)^(-1)=pi^2/8`

and replacement ratio `(l+1)/l` for each odd `l|c`. Derived

`A_flat(c)=pi^2/4 prod_{l|c,l>2}(1+1/l)`.

Kept the normalization warning explicit: conditioned `E` deletes already-spent local factors and parity may already be conditioned.

### F. Tested whether the remaining A1 multiplier is a tensor-rank obstruction

Used the hostile-certified local root rule. For odd `l`, exceptional/generic ratio is `(l-1)/(l-2)`. Since `(A,B)=1` and `(AB,C)=1`, prime divisor sets of `A,B,C` are pairwise disjoint. Derived the exact factorization

`S(A,B,C)=2 C2 F(A)F(B)F(C)`,

`F(m)=prod_{l|m,l>2}(l-1)/(l-2)`.

On `A=a2 r1`, `B=a1 r2`, `C=cn`, hard/residual prime factors are `1+O(P^-1)` and `1+O(R^-1)`. Therefore the nontrivial Stage-A variation is concentrated in bounded `c` and material factors. This shows the remaining obstruction is physical signed covariance, not raw tensor rank of the singular multiplier.

Also derived exact squarefree expansion

`F(m)=sum_{d|m, d odd squarefree} prod_{l|d}1/(l-2)`.

### G. Built a constant-centered Euler ladder

For finite ordered low primes, set `S_j=prod_{i<=j} sigma_i` and `A_j=prod_{i<=j} m_i(c)`. Applied the exact difference-of-products identity

`S_J-A_J = sum_j (prod_{i<j}sigma_i)(sigma_j-m_j)(prod_{i>j}m_i)`.

For `l not|c`, inserted G688/G703's exact centered increment

`l/(l-1)^2 (1_{l|a1}+1_{l|a2}-2/(l+1))`.

For `l|c`, the increment is zero.

This gives a canonical A1 divisor-mode theorem interface while preserving one-count chronology.

### H. Attempted the obvious Poisson/divisibility shortcut and rejected it

Searched the frozen Route125 descendants for the exact certified material coefficient properties. The usable statement is rapid decay / weighted restoration such as

`H^-1 sum_h |c_h|(1+|h|/H)^3 << 1`.

G688/G706 explicitly certify that no zero-mean or multiplicative orthogonality against the local arithmetic modes is known. G628 fibre rigidity leaves at most one material pair after outer `(q1,q2,n,k)` is fixed. Reverse Poisson reconstructs the original fixed-target equation.

Therefore G820 does not claim that the centered local modes are killed by Poisson smoothness.

### I. Relation to the Stage-B candidate

Used only the certified G724/G752 conditional theorem interface unconditionally.

Read G776 as frozen candidate evidence. If it survives G812-G814, then G724/G752 gives

`sum W I = sum W S_E V_E + arbitrary fixed-log error`,

so

`J_c=A1_c+arbitrary fixed-log error`.

This is a typing consequence, not an A1 estimate.

## Final mathematical verdict

- New exact constant-gauge reduction: **PROVED**.
- Stage-B closure alone -> one scalar: **NO**; A1 remains.
- One joint theorem for `J=A1+B` -> one scalar aggregate `X0`: **YES / exact**.
- `X0` can be taken as one real aggregate after `卤c` pairing: **PROVED**.
- Flat constant projection closed form: **PROVED elementary consequence**.
- Singular-series multiplicative separability and constant-centered ladder: **PROVED exact**.
- Physical A1 fixed-log covariance: **OPEN**.
- G776 physical Stage-B closure: **candidate pending hostile audits; not promoted**.
- Whole U1 equality: **OPEN**.
- Goldbach: **OPEN**.

## Files produced

Only under `outputs/G820`:

- `RESULT.md`
- `TRACE.md`
- `checker.py`
- `checker_output.txt`
- `SOURCE_MANIFEST.txt`
- `RESULT.sha256`
- `completion.json`

Validation/freeze details are appended after checks.

## Final validation / freeze

- `checker.py`: PASS on all finite diagnostics; maximum random gauge error `3.662e-15`.
- `git diff --check -- outputs/G820`: PASS.
- Explicit trailing-whitespace scan including untracked artifacts: PASS after removing four markdown line-break spaces found on the first pass.
- Local Shell `secret_scan` on `outputs/G820/**/*`: no findings.
- Durable child label `goldbach-g820-260901` bound to logical session `s_1848aed0091904c1328551cd` via LWS `child-bind-session`.
- RESULT SHA-256 and read-only freeze are recorded in `RESULT.sha256` / `completion.json`.
- LWS `child-complete goldbach-g820-260901 --completion-ref sha256:09978d9eea25ba27de7dc1d2341d5ee3bd897ef0753dadae709b69cfb25a57fc --json` succeeded: durable status `completed`, legacy state `COMPLETED`, generation `0`, protocol revision `1`.
