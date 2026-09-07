# G1019 TRACE

Date: 2026-09-01
Durable logical session: `s_f0afe4738bac66001023e642`
Durable child id: `goldbach-g1019-260901`

## 1. Assignment and protocol

Read directly:

- `tasks/G1019.md`, SHA-256 `ad740db7fd45006046564175a00020d27d2c93b2ca20766cfdcec5b7fda6c61f`;
- `00_RESEARCH_PROTOCOL.md`, SHA-256 `67fac6d6ac80dd8ba8158a0b240474d182701bcbe4b7fbc4e40ee5d4687e7ad3`.

Started Local Shell logical session `s_f0afe4738bac66001023e642` and bound durable child `goldbach-g1019-260901` with

`python -m lws child-bind-session goldbach-g1019-260901 --session-id s_f0afe4738bac66001023e642`.

A Goal-plan creation attempt hit the connector's hidden `session_id` validation mismatch, so the durable session progress channel was used instead; this procedural tool mismatch did not affect mathematical work.

Hard constraints followed: fixed adversarial sufficiently large even `N`, no target averaging, no Lean/lake, no push, and writes only under `outputs/G1019`.

## 2. Dependency gate

Verified read-only status and matching stored SHA-256 hashes for the frozen positive inputs:

- G956 `278f3864671521caef12f26ee8d0939ac1eacbc1206745c054518d70098b695e`;
- G841 `2474605b822623300e4341b6fe3b8171071609eebda950b36e024c49780f690b`;
- G563 `584a9b3e454e69f7d3defa759b10c93ee956bcba56c5f4dc1d016ca558a6bd36`;
- G892 `6357629e4b98a917a4347f5a6a2c8042f08e64e23b5b107e5f199cc6c9b7d3af`;
- G842 `549c5af666f99c70e2b2fba846031627a8e630924509f164c4a6bbd667da4bd8`;
- G757 `7a8a09179d8dc6272e8e522c18a0bcfd94f138a3cd06dcbe02067426c147fdd9`;
- G786 `c529de082a7e59211c2e23a0102b2b4a67e414a1cd088d950083eb0f2e30faf3`.

No unfinished sibling was promoted positively.

## 3. Reconstructed low-shell core

From frozen G892, on a compact favorable physical small shell the relative trace has only the zero geometric translate and equals

`C W(r/R) D_eta(C)`

with

`D_eta(C)=sum_{d|C,d<K^eta} mu(d)/d`.

From frozen G956,

`D_eta(C)=phi(C)/C+E_eta(C)`

with pointwise

`|E_eta(C)|<=K^{-eta+o(1)}`.

Therefore the tail is already fixed-power deleted before positivity. The hard theorem-facing core is the positive local density `phi(C)/C` times

`mu(q1) mu(q2) beta_K^circ(b1) conjugate(beta_K^circ(b2))`

under the exact row relations

`q2=q1+a Delta`,

`b2=b1+r Delta`,

`a b1-q1 r=N0`,

with common one-count, legal localizers and all still-live signs retained.

## 4. Local-density check

Derived source-free:

`C/phi(C)<=2 omega(C)<=2 log_2 C`.

Hence

`phi(C)/C >= 1/(2 log_2 C)`.

This proves that the positive primitive local density is only subpower/logarithmic on polynomial-size circle moduli and cannot itself be the requested fixed `K` power.

## 5. Main new obstruction: row-invisible ambient centering

Consider a finite ambient coefficient window with positive weights. Let `S` be the complete set of physical `b` values used by one fixed affine row and its paired shift. Let ambient mass be `M` and row mass `m<=M/2`.

Defined exactly

`gamma=1` on `S`,

`gamma=-m/(M-m)` off `S`.

Verified algebraically:

- weighted mean exactly zero;
- sup norm at most one;
- weighted energy exactly `mM/(M-m)<=2m`;
- every physical pair sees product exactly one.

Conclusion: any theorem which forgets prime-product anatomy and retains only generic ambient centering, support and norm information still contains the scalar physical-row model. This is a theorem-interface no-go, not a claim that the fake coefficient is the true centered semiprime function.

## 6. Coherent-centering chronology

Recorded the exact identity

`(beta1-lambda1)(conj beta2-conj lambda2)`

`= beta1 conj beta2-lambda1 conj beta2-beta1 conj lambda2+lambda1 conj lambda2`.

If positive/triangle bounds are applied termwise before the gain, the final scalar-profile term has discarded both centered semiprime fluctuations. In the scalar-centering model of frozen G563, it returns a scalar multiple of the raw two-Mobius affine channel.

Frozen G841 then supplies the precise guardrail: a generic fixed-`K`-power raw affine Mobius theorem, with natural dyadic uniformity, implies power smoothed Mertens and a fixed zeta zero-free strip.

No claim was made that a special nonconstant physical profile cannot annihilate this projection; G841 explicitly leaves that possibility open.

## 7. Minimal successor theorem

Formulated a restricted “prime-product-sensitive relative covariance” (PP-RT) target. It keeps:

- the exact G956 state set;
- `phi(C)/C`;
- both physical Mobius signs;
- both literal centered prime-product factors;
- exact one-count and all live signs/localizers;
- fixed target and affine relations.

Required estimate for any fixed `delta>0`:

`|sum_X Omega_X phi(C_X)/C_X mu(q1)mu(q2) beta^circ(b1)conj beta^circ(b2)|`

`<< A R K^(2-delta+o(1))`.

The theorem must restrict its coefficient input to the literal prime-window convolution `beta_K=sum_{pt=n} omega_P(p)omega_T(t)` and preserve the coherent centered product until after a gain. Thus the artificial centered witness cannot be substituted, and the direct G841 scalar reduction mechanism does not attach.

This is only an interface/no-substitution statement; no claim of logical independence from zeta theory was made.

## 8. Finite diagnostics

Created `outputs/G1019/CHECKER.py` and ran it to `CHECKER.txt`.

Recorded:

```text
weighted_center_witness_checks 5000
supnorm_checks 5000
energy_formula_checks 5000
coherent_centering_algebra_checks 5000
G1019_DIAGNOSTICS_PASS
```

Finite diagnostics are not evidence for the infinite conjecture.

## 9. External-source discipline

No external theorem is used positively by G1019. All new positive statements are elementary exact algebra/totient estimates or deductions from frozen project results. Therefore no new primary-source theorem status claim is required.

## 10. Final classification before validation

Promoted:

- elementary lower bound for `phi(C)/C`;
- exact sparse-row centering witness and its norm ledger;
- exact coherent-centering chronology obstruction;
- theorem-design conclusion that a generic centered coefficient class still contains the scalar/Mertens witness;
- minimal prime-product-sensitive PP-RT successor theorem.

Not promoted:

- any fixed-power or logarithmic saving for the true PP-RT packet;
- any physical centered-semiprime asymptotic main;
- any claim that every special profile implies a zeta zero-free strip;
- non-favorable sector restoration;
- M1 or Goldbach closure.

Goldbach remains OPEN.

## 11. Validation placeholder

Final hash/freeze, `git diff --check`, task-scope status, secret scan and durable completion are performed after the final RESULT/TRACE write and are appended/recorded by the completion commands.

## 12. Final validation and freeze record

- `CHECKER.py` rerun: `G1019_DIAGNOSTICS_PASS`.
- strict task-local UTF-8/NUL/trailing-whitespace/content validation: PASS.
- `git diff --check -- outputs/G1019`: no whitespace error.
- `git status --porcelain -- outputs/G1019`: only task-owned untracked `outputs/G1019/`.
- repository-global status contains unrelated concurrent Goldbach-child changes; none were edited by G1019.
- Local Shell secret scan of `outputs/G1019/**/*`: zero findings.
- final `RESULT.md` SHA-256: `13758a89e846565f65adafff6e891692e3c360124c07e3df0f309ed6fac2bb86`.
- wrote `RESULT.sha256`; RESULT read-only freeze is applied immediately after this record.
- durable child completion uses the same SHA-256 as completion reference.
