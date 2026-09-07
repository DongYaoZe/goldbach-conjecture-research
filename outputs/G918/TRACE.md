# G918 TRACE — Stage-A A0 Poisson/Ramanujan resonance attack

Date: 2026-09-01 (+08:00)  
Task: `tasks/G918.md`  
Durable child: `goldbach-g918-260901`  
Logical session: `s_0bb41c781676c8e5bf29a2c6`

## T0 — scope and protocol

G918 was run at one fixed adversarial sufficiently large even target `N`.

Protocol constraints obeyed throughout:

- no target averaging used positively;
- exact one-count and physical Möbius/kappa/root-number chronology retained;
- no sign reused after positivity;
- no Lean/lake;
- no push;
- task-owned writes only under `outputs/G918`;
- finite computations diagnostic only;
- Goldbach remains open.

## T1 — dependency gate

Read and hash-checked the frozen Stage-A chain:

- G706 — exact `X_c`, determinant incidence, reciprocal phase collapse, fibre rigidity consequences, and `X_-c=conj(X_c)`;
- G819 — continuous Stage-A delta-shell and projective decomposition;
- G820 — constant gauge and exact A0 scalar `X0=sum_c kappa_E(c)X_c`;
- G864 — actual material Poisson coefficient, complete two-sided zero mean, residue/Ramanujan filtering, and one-sided Archimedean operator;
- G865 — fixed-power closure of centered A1 and exact reconstruction of the primitive constant material projection.

Hashes used are recorded in RESULT.

Later sibling gate at continuation:

- G915 existed but `RESULT.md` was writable and had no sidecar: provisional only, not used positively;
- G916 had no `RESULT.md`;
- G917 had no `RESULT.md`.

Therefore G918 is independent of unfinished A0 siblings.

## T2 — exact surviving object

After frozen G865, the remaining Stage-A scalar is

`X0 = sum_{c!=0} kappa_E(c) X_c`,

`kappa_E(c)=A_E(c)-1`.

Frozen G706/G820 give

`X_-c = conj(X_c)`

and

`kappa_E(-c)=kappa_E(c)`.

Thus

`X0 = 2 sum_{c>0} kappa_E(c) Re X_c`.

This is the maximum exact compression available from the orientation involution before a new analytic theorem.

## T3 — actual material coefficient and full two-sided mean

Frozen G864 gives on one smooth Poisson cell

`c_h = hat W(h/H_q)`, `H_q~H`.

Because `W` is compactly supported away from zero,

`sum_{h in Z} c_h = H_q sum_m W(H_q m)=0`

for large `H_q`.

Important chronology warnings retained:

1. the original Poisson `h=0` mode has already been separated upstream, so the nonzero family itself sums to `-c_0`, not zero;
2. Stage A multiplies `c_h` by shell/projective weights varying on the same normalized scale `h/H`, so the weighted two-sided sum generally has a nonzero Archimedean main.

The task nevertheless asks whether the full zero mean can be exploited before orientation by combining it with Ramanujan filters.  The rest of G918 isolates that interaction exactly.

## T4 — derivation of the divisor/Ramanujan resonance criterion

Let a divisor state impose `d|a`, so `a=dt`.  Insert one unit additive frequency modulo `D`:

`e(b a/D)`, `(b,D)=1`.

For a compact smooth normalized test `F`, define

`S = H^-1 sum_t F(dt/H) e(b d t/D)`.

Poisson in `t` gives exactly

`S = d^-1 sum_m hat F((H/d)(m-bd/D))`.

Put `g=(d,D)`.  Because `b` is a unit modulo `D`, reducing `bd/D` has denominator `D/g`.

Therefore:

- if `D` does not divide `d`, the distance of `bd/D` from an integer is at least `g/D` and repeated integration by parts gives
  `S <<_A d^-1 (dD/(Hg))^A ||F||_{C_A}`;
- if `D|d`, the frequency is an integer and the principal term is
  `d^-1 hat F(0)` plus a power-small dual tail.

On every bounded/polylog local state, the first case is fixed-power small because `H` is a fixed positive power on a strict U1 cell.

For the full Ramanujan sum

`c_D(a)=sum_{b mod D}^* e(ba/D)`,

all unit frequencies resonate simultaneously exactly when `D|d`.

The exact finite period identity is

`D^-1 sum_{t mod D} c_D(dt) = 0` if `D` does not divide `d`, and `phi(D)` if `D|d`.

This is the central new G918 lemma.

## T5 — one-sided orientation main

For a fixed physical sign cell G864 writes the test as

`F(x)=hat W(sigma e x) U(x,s)`.

When `D|d`, the additive mode has become principal.  Euler/Poisson summation on the positive material ray gives

`H^-1 sum_{t>0} F(dt/H) = d^-1 int_0^infty F(x) dx + O(d/H L^C)`.

The integral is generally nonzero.

Even before one-sided orientation, multiplying the two-sided coefficient by a nonconstant same-scale `U` replaces the bare zero mean by

`int_R hat W(x) U(x) dx`,

which is also generically nonzero.

Thus the exact full-lattice zero mean survives only in the constant-test channel; the actual Stage-A shell does not preserve that channel.

## T6 — local primitive normalization identifies the resonances with A0

The next question was whether the resonant `D|d` states might be sparse or cancel after the primitive-gcd Möbius sum.

They do not.

At one unconditioned odd prime `p` not dividing bounded `c`, the primitive pair projector has local density

`sum_{d|p} mu(d)/d^2 = 1-1/p^2`.

The hostile-certified local Stage-A constant mean is

`m_p(c)=p^2/(p^2-1)`.

Therefore exactly

`(1-1/p^2)m_p(c)=1`.

This shows what the resonance is doing: the gcd restriction that turns the Ramanujan frequency principal is precisely the restriction whose density must be renormalized when passing to the primitive material domain.

If `p|c`, the exact support forces both material slopes to be units and the local affine factor is already constant `p/(p-1)`.

Multiplying local means gives frozen G820's flat constant

`A_flat(c)=pi^2/4 product_{p|c,p>2}(1+1/p)`.

Hence the resonant product is same-order and nonzero.  It is not an exceptional tail.

## T7 — interpretation relative to G865

This resolves why G865 closes A1 but not A0.

G865 studies

`S_E - A_E(c)`.

After small divisor states are sampled by the actual Poisson coefficient, the resonant main reconstructs exactly `A_E(c)` and therefore cancels against the definition of A1.

A0 instead contains

`A_E(c)-1`.

There is no second centered subtraction.  Using the Ramanujan zero-mean mechanism again would reuse a cancellation already spent in reconstructing the constant projection.

Thus G918's resonance lemma and G865's positive theorem are perfectly compatible.

## T8 — physical root/orientation audit

A possible hidden sign was checked explicitly.

The continuous Stage-A shell is

`iint Phi(p1,p2) delta(Ap1-Bp2-C) dp1 dp2`.

Solving for `p2` uses

`delta(Ap1-Bp2-C) = |B|^-1 delta(p2-(Ap1-C)/B)`.

The Jacobian is absolute.  Reversing an affine root/orientation does not create `sgn(B)`.

The exact physical swap exchanges the two Gram copies, sends `k->-k`, `c->-c`, and conjugates the complete coefficient and slow phase.  Hence

`X_-c=conj(X_c)`,

and with real even `kappa_E`, the pair is

`2 kappa_E(c) Re X_c`.

No antisymmetric zero occurs.

Separate sign chronology:

- residual prime Möbius pair is `+1`;
- normalized root number has already been spent in exact character/reciprocal reassembly and conjugate Gram pairing;
- principal/zero-shift compensation is disjoint and already spent.

No sign is reused.

## T9 — sharp obstruction and successor theorem

The free Poisson/Ramanujan architecture can legally delete:

- all nonprincipal low-modulus additive material modes;
- every Ramanujan mode with `D` not dividing the active gcd state `d`;
- centered A1 local-density modes, by frozen G865;
- Poisson tails and upstream fixed-power exceptional cells.

It cannot delete the resonant `D|d` channel.  That channel is the constant A0 projection itself.

Therefore the sharp surviving theorem is the aggregate fixed-target covariance

`|2 sum_{c>0} kappa_E(c) Re X_c| << Q0 P L^(-4-delta)`

for some fixed `delta>0`, after replacing material coordinates by G864's explicit resonant Archimedean operators and retaining the exact primitive-gcd, residual-prime, hard-prime, one-count and fixed-target slow-phase structure.

The aggregate theorem is weaker than a separate theorem for every `X_c` because only finitely many bounded `c` occur and cross-c cancellation remains allowed.

Possible genuinely new routes must exploit cross-outer-state covariance or undo the Stage-A Archimedean passage and attack an unsplit Stage-A/Stage-B object with a discrete oscillatory variable still present.

No such theorem is proved by G918.

## T10 — diagnostics

Created `outputs/G918/CHECKER.py`.

Preserved output:

```text
PASS Ramanujan full-period zero mean cases=59
PASS exact divisor/Ramanujan resonance cases=2457
PASS primitive-density/A0-normalization cases=13
PASS Hermitian c/-c pairing cases=12
PASS zero-linear-mean does not force determinant/Gram covariance zero
G918 diagnostics PASS (finite checks are diagnostic only)
```

Checks are diagnostic only.  The exact resonance and Poisson formulas are proved algebraically in RESULT.

## T11 — classification before final validation

New proved content:

1. exact divisor/Ramanujan resonance criterion `D|d`;
2. arbitrary-power deletion of nonresonant bounded/polylog material frequencies after exact gcd restriction;
3. exact identification of the resonant primitive density with the local A0 constant normalization;
4. root/orientation no-sign lemma via absolute delta Jacobian;
5. structural no-go: full two-sided zero mean plus Ramanujan filtering cannot algebraically close A0 because the surviving resonances are A0.

Still open:

- aggregate A0 fixed-log theorem;
- whole U1 equality;
- binary Goldbach.

No external analytic theorem is used positively in G918.

## T12 — final completion operations

To be performed after RESULT/TRACE are stable:

- rerun `CHECKER.py` and `py_compile`;
- `git diff --check -- outputs/G918`;
- scope check `git status --short -- outputs/G918`;
- secret scan task-owned output;
- set `RESULT.md` read-only;
- compute frozen SHA-256 and write `RESULT.sha256`;
- verify hash after freeze;
- mark durable child complete;
- finish logical session.

## T13 — frozen RESULT and durable completion

Final frozen `RESULT.md` SHA-256:

`073759980203f95656d3b1057ae08c170b79d8ef4a98c52ab7dd9a62ad7f2ad2`

Completion operations:

- `CHECKER.py` rerun: PASS;
- `python -m py_compile CHECKER.py`: PASS; generated task-local `__pycache__` removed;
- scoped `git status --short -- outputs/G918`: only task-owned untracked output tree;
- task-scoped secret scan: zero findings;
- `RESULT.md` frozen read-only before hashing;
- `RESULT.sha256` written and rehash matched frozen bytes;
- `lws child-complete goldbach-g918-260901` succeeded;
- durable task status: `completed`;
- completion ref: `sha256:073759980203f95656d3b1057ae08c170b79d8ef4a98c52ab7dd9a62ad7f2ad2`;
- generation `0`, protocol revision `1`, legacy state `COMPLETED`.

The frozen RESULT was not modified after hashing.  A0/U1/Goldbach status remains OPEN as stated there.
