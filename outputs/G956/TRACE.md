# G956 TRACE

Date: 2026-09-01
Durable session: `s_2f4a2d5dec9ac71ebed84260`
Task: M1 small-shell truncated-divisor four-structure covariance.

## 1. Assignment and protocol

Read:

- `tasks/G956.md`, SHA-256 `04c310244b932ea1a65172aac516c35936916f145b4daae6a3598441c4680a94`;
- `00_RESEARCH_PROTOCOL.md`, SHA-256 `67fac6d6ac80dd8ba8158a0b240474d182701bcbe4b7fbc4e40ee5d4687e7ad3`.

Started durable session `s_2f4a2d5dec9ac71ebed84260` and a four-step Goal plan: inspect, derive, write, validate.

Hard constraints obeyed: fixed adversarial target, no target averaging, no Lean/lake, no push, writes only under `outputs/G956`, no reuse of signs after positivity.

## 2. Frozen dependency gate

Read and hash-checked the directly relevant frozen results:

- G892 `6357629e4b98a917a4347f5a6a2c8042f08e64e23b5b107e5f199cc6c9b7d3af`;
- G841 `2474605b822623300e4341b6fe3b8171071609eebda950b36e024c49780f690b`;
- G563 `584a9b3e454e69f7d3defa759b10c93ee956bcba56c5f4dc1d016ca558a6bd36`;
- G842 `549c5af666f99c70e2b2fba846031627a8e630924509f164c4a6bbd667da4bd8`.

All four RESULT files were read-only at the gate. No unfinished sibling was promoted.

## 3. Reconstructed G892 hard core

G892's compact-cell small-shell flattening gives exactly

`T_C^(d<K^eta)(rho) = C W(r/R) D_eta(C)`

with

`D_eta(C)=sum_{d|C,d<K^eta} mu(d)/d`.

At fixed physical `(a,r)` row and pair shift `Delta`, G892 gives

`q2=q1+a Delta`,

`b2=b1+r Delta`,

`a b1-q1 r=N0`.

Therefore the theorem-facing coefficient still contains simultaneously:

- `mu(q1) mu(q2)`;
- `beta_K^o(b1) conjugate(beta_K^o(b2))`;
- common one-count selector;
- fresh coherent scalar mass factor;
- all still-live kappa/root-number signs and localizers;
- `D_eta(C)`.

No positive character-fiber norm has yet separated the four arithmetic slots at the point where G956 acts.

## 4. New exact Euler completion

Set `Y=K^eta`.

Computed exactly

`sum_{d|C} mu(d)/d = product_{p|C}(1-1/p) = phi(C)/C`.

Hence

`D_eta(C)=phi(C)/C + E_eta(C)`

with

`E_eta(C)=-sum_{d|C,d>=Y} mu(d)/d`.

Pointwise,

`|E_eta(C)| <= sum_{d|C,d>=Y}1/d <= tau(C)/Y`.

On a compact strict fixed-power M1 cell, `C=N^(1+o(1))` and `K=N^(kappa+o(1))` with fixed positive `kappa`, so `tau(C)=K^o(1)`. Therefore

`|E_eta(C)| <= K^(-eta+o(1))`.

This gain is obtained before any positivity and without using the two physical Möbius factors or the two centered-semiprime coefficients.

## 5. Favorable-sector local density

Frozen G842 gives `C=c1 c2` and `(c1,c2)=1` on the favorable sector. Therefore

`phi(C)/C=(phi(c1)/c1)(phi(c2)/c2)>0`.

This showed that the main part of the truncated primitive-divisor Möbius inversion is not signed oscillation; it is a positive local primitive-density factor.

## 6. Legal component deletion

Inserted

`D_eta(C)=phi(C)/C+E_eta(C)`

state-by-state into the G892 small-shell coherent packet. The state family and one-count were unchanged.

For the `E_eta` component, the pointwise `K^(-eta+o(1))` factor is available before positivity. Only then restored the inherited G892/G842 positive physical envelope of trivial scale `A R K^(2+o(1))`.

Obtained

`|S_div-tail| << A R K^(2-eta+o(1))`.

This is a new fixed-power component deletion.

## 7. Exact obstruction to divisor-only log or power saving

Observed that if every prime divisor of `C` is at least `K^eta`, then the only divisor `d<K^eta` is `1`, so

`D_eta(C)=1` exactly.

Therefore the divisor coefficient alone cannot satisfy a uniform pointwise logarithmic or fixed-power saving over its modulus range. This is a statement about the divisor coefficient; no claim was made that every such modulus appears as a full legal physical state.

The actual survivor is consequently the positive-local-density four-structure covariance

`sum_X (phi(C_X)/C_X) Omega_X`

` * mu(q_X) mu(q_X+a_X Delta_X)`

` * beta_K^o(b_X) conjugate(beta_K^o(b_X+r_X Delta_X))`.

No fixed power or logarithmic saving for this joint object was proved.

## 8. Mertens/zeta barrier audit

Read frozen G841's exact bounded-mode Mertens-channel reduction. Its relevant conclusion is internal to the project: a generic scalar/raw affine-Möbius fixed-power BDH theorem with natural dyadic uniformity would imply fixed-power smoothed coprime Mertens cancellation and hence a fixed zero-free strip for zeta.

The G956 Euler completion contributes only the positive factor `phi(C)/C`; it introduces no sign that algebraically removes the untwisted channel.

Therefore a successor that first erases the true centered-semiprime pair and then seeks the required fixed power from a generic Möbius theorem remains at the G841 barrier.

Guardrail: this does not rule out a theorem specialized to the true four-structure packet before positivity.

## 9. External-source audit

No external theorem was used positively.

All positive G956 statements are exact algebra or deductions from frozen project results. Consequently no new primary-source theorem status check was required by the task's external-theorem rule.

## 10. Diagnostics

Created `outputs/G956/CHECKER.py` and ran it. The script checks finite exact instances of:

- Euler completion of `D_eta`;
- `|E_eta| <= tau(C)/Y`;
- rough-modulus identity `D_eta=1`;
- coprime factorization of `phi(C)/C`.

Recorded in `CHECKER.txt`:

```text
exact_identity_checks 500
rough_modulus_cases 3
coprime_density_factorization_checks 200
G956_DIAGNOSTICS_PASS
```

Finite diagnostics are not evidence for the infinite Goldbach conjecture.

## 11. Final classification before validation

Promoted:

- exact Euler completion of the truncated divisor scalar;
- fixed-power pointwise bound for the Euler-completion tail;
- legal fixed-power deletion of the divisor-tail packet;
- exact positive-local-density four-structure core;
- exact obstruction to obtaining log/power saving from `D_eta` alone.

Left open:

- any logarithmic saving for the true local-density four-structure covariance;
- any fixed `K` power for that covariance;
- restoration of non-favorable circle sectors;
- full M1.

Goldbach remains OPEN.

## 12. Validation and freeze

Validation completed after writing RESULT/TRACE:

- `CHECKER.py` rerun successfully; `CHECKER.txt` ends with `G956_DIAGNOSTICS_PASS`;
- `git diff --check -- outputs/G956` returned no whitespace error;
- `git status --porcelain -- outputs/G956` shows only the task-owned untracked `outputs/G956/` tree;
- task-local secret scan returned zero findings;
- final `RESULT.md` SHA-256 is
  `278f3864671521caef12f26ee8d0939ac1eacbc1206745c054518d70098b695e`;
- wrote `RESULT.sha256` with that digest;
- set `RESULT.md` read-only and verified the flag.

No shared synthesis file was edited. Durable completion follows after the final rehash/scope check.
