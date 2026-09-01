# G865 TRACE — centered Stage-A local-density covariance theorem

Date: 2026-09-01  
Durable child: `goldbach-g865-260901`  
Logical session: `s_04dc094215ac44278f7835dc`

## Assignment / scope

Task packet: `tasks/G865.md`.

Objective: starting from G820, estimate the centered Stage-A multiplier against the physical signed material-residue measure at one fixed adversarial even target.  Exact multiplicative local-factor separation is allowed; summable variance alone is explicitly forbidden as a source of cancellation.

Write scope: only `outputs/G865`.

No Lean/lake. No push.

## Dependency chronology

### Initial gate

Read and verified:

- `00_RESEARCH_PROTOCOL.md`;
- `tasks/G865.md`;
- frozen G820 centered Stage-A object / Euler ladder;
- frozen G819 Stage-A continuous-shell low-projective reduction;
- frozen G703/G688 primitive local means and centered formulas;
- frozen G706/G725/G722 sign, phase and covariance guardrails;
- frozen Route291/293 one-count/equality geometry;
- frozen G301/G583 Route125 exact Poisson and concrete C^12 material normalization.

Dispatch-sensitive siblings:

- G824 had become frozen/hash-valid but is an M2 result and was not needed;
- G830 was not fully frozen and was not used positively;
- G864 appeared during the first pass without a `RESULT.sha256`; snippets located by broad search were labeled provisional and not used as proof input.

### Continuation gate

During continuation, `outputs/G864/RESULT.sha256` appeared.  Immediately before positive use I rehashed and checked attributes:

```text
G819  4d5c8df2df3c075d5d605baad0d9c049ef6354c077aebaa74fba211da971e3f9  sidecar match  ReadOnly
G820  09978d9eea25ba27de7dc1d2341d5ee3bd897ef0753dadae709b69cfb25a57fc  sidecar match  ReadOnly
G864  41872d4e61b528732a67d4e585391f08aa72355f0ac96e10e726205477811028  sidecar match  ReadOnly
```

Only after this check did G865 use G864 positively.

## T1 — exact target object

G820 leaves

`A1 = sum W (S_E - A_E(c)) V_E`

as the centered/nonconstant Stage-A covariance.  G703/G688 prove exact uniform primitive CRT centering but warn that uniform mean zero is not physical weighted mean zero.

The goal is therefore to prove physical weighted equidistribution of low-prime divisibility states, not to appeal to local variance.

## T2 — first candidate and its missing hypothesis

The first pass observed that G819 turns the Stage-A shell into separated side forms in `(a2,r1)` and `(a1,r2)`.  A natural hope was to use ordinary arithmetic-progression sampling of the material variable.

The immediate hostile question was whether the actual material coefficient is regular enough.  Frozen G583 only states rapid decay and weighted L1 restoration, and G819 itself explicitly says those envelope facts do not imply cancellation.

I therefore did not promote the first argument at this point.

## T3 — exact physical material coefficient after G864 freeze

Frozen G864 supplies the missing exact coefficient:

`c_h = hat W(h/H_q)`, `H_q ~ H`,

before the standard bounded smooth/Stieltjes superpositions.

It also proves that a fixed-sign one-sided slow pairing is generally a nonzero Archimedean functional.  This is an important guardrail: G865 must carry the unrestricted side sum, not set it to zero.

The key new idea is relative residue sampling:

`sum_{m|a} f(a) = (1/m) sum_a f(a) + small`,

where `f(a)=c_{sigma e a} U(a/H)`.

This can close the centered A1 part even when `sum_a f(a)` is of natural size.

## T4 — discrete Abel progression discrepancy

For

`b_a = 1_{m|a} - 1/m`,

all partial sums are bounded by 1.  Abel summation gives

`|sum f(a)b_a| <= O(sup|f| + sum |f(a+1)-f(a)|)`.

Thus

`sum_{m|a}f(a) = m^-1 sum f(a) + O(||f||_BV)`.

For one of finitely many fixed residue classes modulo `q0=O_c(1)`, CRT gives the same statement for `(m,q0)=1` with an `O_{q0}(1)` discrepancy constant.

From G864's sampled Fourier-transform formula and G819's smooth normalized side weights,

`||f||_BV <= L^C`.

This statement uses no zero mean and no target average.

## T5 — local-factor divisor expansion

Frozen G820 gives

`F(a)=sum_{d|a, d odd sf} lambda(d)`

with

`lambda(d)=prod_{p|d} 1/(p-2)`.

Elementary bound:

`lambda(d) <= 3^omega(d)/d <= tau_3(d)/d`.

Hence

`sum_{d<=X} lambda(d) <= sum tau_3(d)/d <= O((1+log X)^3)`

by writing `tau_3(d)=sum_{abc=d}1` and using three harmonic sums.

Also

`sum_{d>D} lambda(d)/d <= D^-1/2 sum tau_3(d)/d^(3/2) = O(D^-1/2)`.

No Mertens theorem or external analytic input is needed for these bounds.

## T6 — exact primitive opening

Use

`1_(a1,a2)=1 = sum_{d0|a1,d0|a2} mu(d0)`.

After expanding both local factors, the material sum becomes exactly

`sum_{d0,d1,d2} mu(d0) lambda(d1) lambda(d2)
 F_f(lcm(d0,d1)) F_g(lcm(d0,d2))`.

Here `F_f(m)=sum_{m|a}f(a)`.

Choose

`D=H^(1/10)`.

For `d0,d1,d2<=D`, insert the Abel approximation.  The finite coefficient sums cost only fixed powers of `log H`, while the lcm denominators make the linear error sum harmonic in `d0` rather than cardinality-sized.

Result: finite-state discrepancy is

`O(H^-1 L^C + H^-19/10 L^C)`

relative to the natural `H^2` two-material mass.

## T7 — exact scalar reconstructed by the finite main

For one odd low prime `p` not dividing bounded `c`, let `lambda_p=1/(p-2)`.

Primitive baseline density is `1-p^-2`.

The primitive mean of

`(1+lambda_p 1_{p|a1})(1+lambda_p 1_{p|a2})`

is

`1 + 2 lambda_p/(p+1)`.

Multiplying by the generic local singular factor

`p(p-2)/(p-1)^2`

gives exactly

`p^2/(p^2-1)`,

which is the hostile-certified G703/G820 local mean.

For `p|c`, both material slopes are units and the local factor is already constant `p/(p-1)`.  Parity is a finite constant state.

Therefore the small-state main is exactly `A_{E,z}(c)`, not an approximate replacement.  Subtracting the G820 constant projection cancels it algebraically.

This is the step that repairs the resonant-divisor warning in G864: resonant states are not discarded individually; they are recombined and reproduce the correct primitive constant ledger.

## T8 — primitive gcd tail

For `d0>D`, use positivity only after the centered main has already been isolated.

The pointwise local multiplier is bounded by fixed logs using

`F_z(a) <= sum_{d|a} tau_3(d)/d <= O((1+log H)^3)`.

Then

`sum_{d0>D}(H/d0+1)^2`

is

`O(H^2/D + H log H)`.

Thus the primitive-gcd tail is relatively

`O(H^-1/10 L^C + H^-1 L^C)`.

No auxiliary Möbius cancellation is credited in this tail.

## T9 — local divisor tail

For one side,

`sum_a |f(a)| sum_{d>D,d|a}lambda(d)`

is bounded by

`L^C sum_{d>D}lambda(d)(H/d+1)`.

Using T5 gives

`O(H L^C D^-1/2 + L^(C+3))`.

With `D=H^(1/10)`, the relative one-side tail is `H^-1/20` up to fixed logs.  Restoring the other side and local multiplier preserves this fixed-power gain.

This is the binding tail.

## T10 — G819 projective restoration

G819 has fixed-polylog projective mass for the Stage-A continuous-shell kernel and separately treats the residual diagonal as fixed-power exceptional cleanup.

Apply T4--T9 for every fixed residual/projective/local state.  The error may now be restored absolutely because it already contains `H^-1/20+o(1)`.

This yields the finite-Euler centered estimate

`|A1_z| <= Q0 P L^-4 H^(-1/20+o(1))`.

Physical signs are not discarded until after the centered main has canceled.

## T11 — high Euler tail

Frozen G688 records the G674 Euler-tail lemma: for `z=L^(1+eta)`, relative truncation error is

`O(L^-eta / loglog N)`

on a fixed compact U1 cell.

Choose `eta` larger than every fixed restoration power and the desired final log margin.  The high-Euler tail is then `O_A(Q0 P L^(-4-A))`.

Because `H=N^(beta-1/2)` is a fixed positive power on the strict cell, the `H^-1/20` term beats every fixed negative logarithm.

Conclusion:

`A1 << Q0 P L^(-4-delta)`

for some fixed `delta>0` (indeed arbitrary fixed logarithmic accuracy after taking N sufficiently large on the fixed compact cell).

## T12 — what remains open

G865 does not control

`X_c=sum_{omega:c} W_omega V_omega`

or

`X0=sum_c(A_E(c)-1)X_c`.

G864's one-sided Archimedean functional is allowed to survive precisely here.

Thus:

- centered Stage-A A1: closed;
- constant Stage-A A0/X0: open;
- Stage B: separate certification question;
- whole U1 equality: open;
- Goldbach: open.

## Diagnostics

Created `outputs/G865/checker.py`.

Its output was saved as `checker_output.txt` and includes:

```text
PASS exact primitive Euler mean for 10 odd primes
PASS weighted centered residue diagnostics
PASS lambda(d) <= tau_3(d)/d sample check
```

The sample weighted centered ratios decrease on increasing material lengths.  These computations are diagnostic only; T4--T11 are the proof.

## Source / dependency hashes used positively

At minimum rechecked during this task:

```text
67fac6d6ac80dd8ba8158a0b240474d182701bcbe4b7fbc4e40ee5d4687e7ad3  00_RESEARCH_PROTOCOL.md
01d6ce63c38eab510a45371cc1c90ef1d694e7806ce54adc0072d794c1e7329d  tasks/G865.md
09978d9eea25ba27de7dc1d2341d5ee3bd897ef0753dadae709b69cfb25a57fc  outputs/G820/RESULT.md
4d5c8df2df3c075d5d605baad0d9c049ef6354c077aebaa74fba211da971e3f9  outputs/G819/RESULT.md
41872d4e61b528732a67d4e585391f08aa72355f0ac96e10e726205477811028  outputs/G864/RESULT.md
4a875f7ad34a827c2451436e2abb7c22d1a8d25c1ea1e0c0dc94b078bc5e92f8  outputs/G703/RESULT.md
b0bfa0d3d3acd0f5d95f2db67884e7fffc25268bccfc69c1589a6d49af879611  outputs/G706/RESULT.md
9d20f4e3550a07e80935e69ca3e9297d5682af11f75d412013baa5f0be1210af  outputs/G301/RESULT.md
6c99d57d7eeb1eb3a689a5eb508e13ea616acd435f92117d6c034875c983de1b  outputs/G583/RESULT.md
```

No external theorem was newly imported positively by G865.

## Pre-freeze status

Owned files at this stage:

- `RESULT.md`
- `TRACE.md`
- `checker.py`
- `checker_output.txt`

Next: run scope/diff/secret checks, hash/freeze RESULT, write sidecar, bind and durable-complete.

## Final freeze / validation

- `RESULT.md` frozen read-only.
- Final SHA-256: `c7542c09299bc1923147cb3fc7346fd463b79a35dbcc6b8ad796e68a19653cc8`.
- `RESULT.sha256` matches exactly.
- `git diff --check -- outputs/G865`: PASS.
- Scoped git status: only `outputs/G865/` is untracked/child-owned.
- Local Shell secret scan after sidecar creation: no findings.
- Diagnostic checker: PASS.
- Durable child bound to logical session `s_04dc094215ac44278f7835dc`.
- No Lean/lake; no push; no target averaging.
- Durable `child-complete`: `durable_task_status=completed`, `legacy_task_state=COMPLETED`, `generation=0`, `protocol_revision=1`, completion ref `sha256:c7542c09299bc1923147cb3fc7346fd463b79a35dbcc6b8ad796e68a19653cc8`.
