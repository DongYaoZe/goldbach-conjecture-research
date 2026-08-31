# G703 TRACE — strict-blind duplicate of U1 Stage-A constant material-residue projection obstruction

Date: 2026-08-31
Durable child: `goldbach-g703-260831`
Logical session: `s_46ad6dfda53914c0da62e514`

## 0. Durable setup / protocol

A fresh Local Shell logical session and Goal plan were started. The exact current durable child was bound successfully:

`goldbach-g703-260831 session=s_46ad6dfda53914c0da62e514`.

Hard constraints observed:

- fixed adversarial even `N` throughout;
- no target averaging;
- only writes under `outputs/G703`;
- no Lean/lake;
- no push;
- physical material/root-number/one-count coefficient retained before positivity;
- exact finite checks diagnostic only;
- RESULT frozen/read-only and SHA-256 sidecar required before durable completion.

## 1. Strict blindness chronology

Task G703 explicitly forbids reading, before the provisional freeze:

- `outputs/G688`;
- Route347;
- Route352;
- derivatives of those items.

This fence was obeyed.

Pre-freeze inputs were only:

- `tasks/G703.md`;
- `tasks/G703_PROMPT.txt`;
- `00_RESEARCH_PROTOCOL.md`;
- hostile-certified Route342;
- pre-fence hostile-certified Route316 and Route335;
- G674 and strict-blind G682 as Route342 ancestry.

No G688 / Route346 / Route347 / Route352 content was opened before the provisional was written and frozen.

The independent provisional was then written to

`outputs/G703/PROVISIONAL.md`

and frozen read-only with SHA-256

`709f1fc1cd8980b67ce7f47e7c0d211bc5f21323d149083d4e31a09ada045655`.

Only after this freeze was the blindness fence lifted.

## 2. Pre-freeze mathematical reconstruction

From Route342/316:

`h_i=e a_i`, `(a_1,a_2)=1`, `c=k/e !=0`,

`A=a_2 r_1`, `B=a_1 r_2`, `C=cn`,

`A p_1-B p_2=C`, `(A,B)=1`, `(AB,C)=1`, and populated cells have `2|ABC`.

The low-prime local singular factor is

`sigma_l=l/(l-1)` if `l|ABC`,

`sigma_l=l(l-2)/(l-1)^2` otherwise,

with `sigma_2=2`.

The character prime `n` is already conditioned and is macroscopic. Fixed low primes are also below the residual-prime windows, so `r_i` are units modulo every low prime. Thus material residue counting may be done equivalently on `(A,B)` or `(a_1,a_2)`.

### Odd l not dividing c

Primitive domain:

`D_l=F_l^2 \ {(0,0)}`.

Counts:

- one zero coordinate: `2(l-1)`;
- two nonzero coordinates: `(l-1)^2`;
- total: `l^2-1`.

Exact mean:

`mu_l=l^2/(l^2-1)`.

With `I_l=1_{l|a_1}+1_{l|a_2}`:

`sigma_l-mu_l = [l/(l-1)^2] [I_l-2/(l+1)]`.

Exact variance:

`2 l^2 / ((l-1)^3 (l+1)^2)`.

Relative variance:

`2/(l^2(l-1))`.

### Odd l dividing c

`(AB,C)=1` forces both material coordinates to be units, so

`mu_l=l/(l-1)` and variance `0`.

### Parity

If `2|c`, both material slopes are odd. If `c` is odd, the affine equation forces opposite parity. In either case `sigma_2=2` deterministically, with variance `0`.

## 3. Finite CRT product

For a finite set `P` of unconditioned odd low primes, CRT gives the exact constant projection

`A_P(c)=2 * prod_{l in P,l|c} l/(l-1) * prod_{l in P,l∤c} l^2/(l^2-1)`

in Route316's flat parity normalization.

For variable primes `V={l in P:l∤c}` define

`Y_l=(sigma_l-mu_l)/mu_l`.

Then

`E Y_l=0`,

`E Y_l^2=2/(l^2(l-1))`,

and

`S_P=A_P(c) prod_{l in V}(1+Y_l)`.

The centered subset-products are mutually orthogonal under the exact CRT product measure, giving the exact finite-product variance

`Var(S_P)=A_P(c)^2 [ prod_{l in V}(1+2/(l^2(l-1))) -1 ]`.

This was the independent new refinement beyond the task's minimum requested one-prime variance.

## 4. Stage-A obstruction found blindly

Expanding the finite product,

`S_P = A_P(c) + centered nonconstant modes`.

Therefore after subtracting the flat principal `1`, even perfect removal of all nonconstant modes leaves

`(A_P(c)-1) X_c`,

where

`X_c=sum_{omega:c_omega=c} W_omega V_{E,omega}`.

With parity retained, `A_P(c)>=2`, so the multiplier is at least `1`. It is a same-order signed volume. A positive/nonprincipal low-mode theorem cannot remove it.

Thus, conditional on solving the centered-mode obligation, the exact remaining Stage-A theorem is:

for some fixed `delta>0`, every bounded nonzero physical `c`,

`|X_c| << Q0 P (log N)^(-4-delta)`.

For the full Stage-A problem one also still needs the centered low-mode estimate at the same fixed-log scale.

## 5. Exact diagnostics before comparison

A first scratch diagnostic correctly verified all one-prime formulas but then failed on a Python `math.prod` calling-convention detail. No mathematical assertion depended on that failed line.

A dependency-free rerun passed all local and product identities. The final preserved checker is `outputs/G703/checker.py`.

Latest output:

`LOCAL_MEAN_VARIANCE=PASS`

`FINITE_PRODUCT_PROJECTION_VARIANCE=PASS`

`CENTERED_INDICATOR_FORMULA=PASS`

`ALL_G703_CHECKS_PASS`.

## 6. Post-freeze hostile comparison

After the provisional freeze, read:

- G688 RESULT/TRACE;
- Route346;
- Route347;
- Route352.

### G688

Independent formulas agree exactly:

- primitive material residue domain;
- local mean `l^2/(l^2-1)` for `l∤c`;
- centered indicator formula;
- variance `2l^2/((l-1)^3(l+1)^2)`;
- constant factor `l/(l-1)` for `l|c`;
- parity factor `2`;
- finite CRT constant projection;
- surviving signed volume `X_c`;
- required A0 fixed-log theorem.

The only pre-freeze notation difference is harmless: G703 initially wrote the local domain in `(A,B)`, while G688 uses the physical `(a_1,a_2)`. Since the low primes are below the residual windows, `r_i` are units, so the maps `a_2 -> A=a_2r_1` and `a_1 -> B=a_1r_2` are local bijections.

### Route346

Route346 is explicitly a candidate requiring independent replay. G703 supplies that strict-blind replay and finds no flaw. Parent-facing verdict: **Route346 replay gate PASS**.

### Route347

Route347 is a Stage-B theorem target after arithmetic centering. G703's Stage-A result is disjoint and does not supply the missing Stage-B fifth log.

### Route352

Route352's partial frontier correctly records the Stage-A constant projection as a separate obligation and Stage B as still open. G703 confirms that classification.

## 7. Source provenance hashes

- `tasks/G703.md`: `dd15377cb8fcf8a446a34d5e30b44aaca712f5965e6abb26609389cfcb89e434`
- `tasks/G703_PROMPT.txt`: `7690a57ffa32e64afe12384510d6a132c008bf8db875751d36ebda091cf2f2d5`
- protocol: `67fac6d6ac80dd8ba8158a0b240474d182701bcbe4b7fbc4e40ee5d4687e7ad3`
- Route342: `a7c16bce35d6d4105d7a165fc2a2b7a4a879748606b9ccce4d67625a2a6ea30d`
- Route316: `fc0a299bf9b65fe507226d72f6446e5e131c2f8ed27d7bd5a531ef3db5cbbbcc`
- Route335: `23fbb678664406a11e56480769496c16910031e36268b59924e23c53cff0ae25`
- G674 RESULT: `7fdffcf545444de2b2aa31e52cf7c79c10e3550d294dcd2ee216926caaeecdcd`
- G682 RESULT: `7fcbe98a878b6b911bedbe4c977eed0cf496505e1599c5c94229452b6d5aa158`
- post-freeze G688 RESULT: `5b9cf7aaa42903e550531c00d2e99ef80ba033515e0f629f509cdc56a33287f0`
- post-freeze G688 TRACE: `fef90dc651c57bfc8cdc765c5568418fb46f698fb366eb82f6cf26a2a7816a7e`
- post-freeze Route346: `edf2473301c35bfd326f5dcc0bc2e82bb02a17b65486007ea9a175b06367e85d`
- post-freeze Route347: `8ef16fa553e14572f891b0c5aa30c84476836f692d53cff363516caf0f806c42`
- post-freeze Route352: `909509a41346a1bc5331eafc21483c479a6177207a40b59fa48deb0186d2bff0`

No new external theorem was imported positively. All new promoted claims are elementary finite residue counting, CRT/product measure, and exact algebra on hostile-certified project geometry. Therefore there is no new primary-source theorem interface to audit.

## 8. Final mathematical classification before freeze

- strict-blind duplicate of G688/Route346: PASS;
- finite constant projection: proved exact;
- one-prime and product centered variance: proved exact;
- parity: deterministic constant mode;
- nonconstant-mode deletion alone closes Stage A: NO;
- A0 signed zero-mode fixed-log estimate: OPEN;
- A1 centered low-mode fixed-log estimate: OPEN;
- Stage B: OPEN;
- U1 / Goldbach: OPEN.

No Lean/lake. No push.

## 9. Final freeze / validation / durable completion

- `RESULT.md` frozen read-only.
- Final RESULT SHA-256: `4a875f7ad34a827c2451436e2abb7c22d1a8d25c1ea1e0c0dc94b078bc5e92f8`.
- `RESULT.sha256` matches the frozen bytes.
- Blind `PROVISIONAL.md` remains read-only at SHA-256 `709f1fc1cd8980b67ce7f47e7c0d211bc5f21323d149083d4e31a09ada045655`.
- `python outputs/G703/checker.py`: PASS.
- `git diff --check -- outputs/G703`: PASS.
- Scope validation: no G703-labelled change outside `outputs/G703`.
- `secret_scan` on `outputs/G703/**`: no findings.
- Durable child `goldbach-g703-260831`: COMPLETED.
- Completion ref: `sha256:4a875f7ad34a827c2451436e2abb7c22d1a8d25c1ea1e0c0dc94b078bc5e92f8`.
- No Lean/lake. No push.

Goldbach remains OPEN.
