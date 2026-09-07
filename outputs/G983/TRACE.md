# G983 TRACE

Date: 2026-09-01  
Task: `G983 - U1 A0 wildcard`  
Durable child: `goldbach-g983-260901`  
Logical session: `s_60ba86880e5f0dc535e5b3cf`

## 0. Scope / protocol

- Fixed one sufficiently large adversarial even target `N`; no averaging in `N`.
- No reuse of residual Möbius, kappa, or root-number signs after their frozen chronology has erased them.
- No Lean/lake. No push.
- Task-owned writes only under `outputs/G983`.
- Goal: attack the exact G917 Stage-A constant/resonant scalar `A0` by any legal fixed-target method; do not reopen A1/Stage B unless an unsplit theorem genuinely needs them.

Protocol hash:

```text
67fac6d6ac80dd8ba8158a0b240474d182701bcbe4b7fbc4e40ee5d4687e7ad3  00_RESEARCH_PROTOCOL.md
```

Task hash:

```text
61bcce282945e80e02581e3808bbb63861aacd6590d0e9df3111878435631cb0  tasks/G983.md
```

## 1. Initial dependency gate

Frozen/hash-valid inputs positively used during the independent analysis:

```text
6c99d57d7eeb1eb3a689a5eb508e13ea616acd435f92117d6c034875c983de1b  outputs/G583/RESULT.md
4d5c8df2df3c075d5d605baad0d9c049ef6354c077aebaa74fba211da971e3f9  outputs/G819/RESULT.md
41872d4e61b528732a67d4e585391f08aa72355f0ac96e10e726205477811028  outputs/G864/RESULT.md
4e52a483670fe19f71d3daf0fd205dff35663a9dae828f9ff742f834ecd2c6d5  outputs/G917/RESULT.md
2fa0624219a34d52103900431b7a78c30800d42eb1822131bf06410bf377b7da  outputs/G919/RESULT.md
acb3adfe2179229c8f45fcd5327e8ae8a42aff401cd8d57a6c6a49208561f3e8  outputs/G924/RESULT.md
```

At the **initial** G983 gate, Wave37 siblings G974/G975/G976/G977/G981/G982 had no frozen result available for positive use. The independent attack therefore started from G917/G864/G583 and the maintained Wave36 frontier.

Maintained frontier used only for typing/status: Stage B and centered A1 are closed at project level; exact Stage-A A0 is the principal strict-cell U1 wall. Binary Goldbach remains open.

## 2. First attack: test whether the actual Poisson coefficient is truly mean-zero on the oriented Stage-A side

Frozen G864 proves the full-lattice identity

```text
sum_h hat W(h/H) = 0
```

for source profiles supported away from zero, but also states that a one-sided oriented same-scale Stage-A functional is generally nonzero.

G983 attacked this qualitative statement directly for the **actual physical Poisson coefficient**

```text
C(h;q) = (F/q) * hat W(h F/q).
```

Put `lambda=F/q`. For `W` compactly supported inside `(0,infinity)`, regularize

```text
int_0^infinity exp(-eps x) exp(-2 pi i e t x) dx
  = 1/(eps + 2 pi i e t).
```

Since `t` stays away from zero, `eps -> 0+` is dominated and gives

```text
int_0^infinity hat W(e x) dx
  = - i/(2 pi e) * int_0^infinity W(t) dt/t.
```

Euler/Riemann summation on the progression `d|a` then gives the exact asymptotic

```text
lambda * sum_{d|a, a>=1} hat W(e a lambda)
  = - i/(2 pi e d) * M_{-1}(W) + O_W(lambda),
M_{-1}(W) = int W(t) dt/t.
```

Key new structural fact: after including the physical Poisson prefactor, the leading one-sided main is **independent of `F/q`**. Thus changing the semiprime modulus/source length ratio cannot produce a hidden logarithm in this channel.

Classification: new `proved_lemma`.

## 3. Exact evaluation for the frozen G583 cutoff

G583 fixes the nonnegative `C^12` multiplicative dyadic partition

```text
w(x) = chi(x) - chi(2x),
0 <= w <= 1,
supp(w) subset [1/2,2].
```

G983 evaluated its inverse Mellin mass exactly. For small `eps` and large `M`,

```text
int_eps^M [chi(x)-chi(2x)] dx/x
 = int_eps^(2eps) chi(x) dx/x - int_M^(2M) chi(x) dx/x
 = log 2.
```

Hence

```text
M_{-1}(w) = log 2
```

and therefore

```text
lambda sum_{a>=1} hat w(e a lambda)
 = - i log(2)/(2 pi e) + O(lambda).
```

This resolves the earlier “generically nonzero” statement to an explicit coefficient for the project's concrete dyadic profile.

Classification: new exact `proved_lemma`.

## 4. Primitive-gcd test

To see whether the primitive material projector restores cancellation, open

```text
1_{gcd(a1,a2)=1} = sum_{d|a1,d|a2} mu(d).
```

For

```text
B_d(lambda) = lambda sum_{d|a} hat w(e a lambda),
```

the previous lemma gives

```text
B_d(lambda) = - i log(2)/(2 pi e d) + O(lambda).
```

Thus

```text
lambda^2 sum_{a1,a2>=1, gcd(a1,a2)=1}
  hat w(ea1 lambda) conj(hat w(ea2 lambda))
 = sum_d mu(d) |B_d(lambda)|^2
```

has main

```text
(log 2)^2/(4 pi^2 e^2) * sum_d mu(d)/d^2
 = 3 (log 2)^2/(2 pi^4 e^2),
```

with error `O(lambda log(1/lambda))` after the standard Schwartz tail split.

The leading constant is strictly positive. The primitive projector therefore preserves a rank-one resonant channel; it does not create a negative logarithm.

Important chronology: the `mu(d)` here is the exact primitive-gcd projector used algebraically to obtain the primitive density. G983 does **not** reuse it later as a stochastic sign.

Classification: new `proved_lemma`.

## 5. Low polynomial material modes

The same regularized Laplace identity gives, for `0<=m<=10` (the range supported absolutely by G583's `C^12` Fourier decay),

```text
int_0^infinity x^m hat w(e x) dx
 = m! i^{-(m+1)} /(2 pi e)^{m+1}
   * int_0^infinity w(t) t^{-(m+1)} dt.
```

Because `w>=0` and nonzero, every inverse Mellin moment is positive before the displayed phase. Hence each of the first eleven polynomial slow modes is nonzero.

This prevents a misleading interpretation in which only one isolated constant mode is bad and a finite local centering would automatically solve the material operator.

Classification: new `proved_lemma` for `m=0,...,10`.

## 6. Diagnostic checker

Created only under the child directory:

```text
outputs/G983/CHECKER.py
```

It uses only the Python standard library and checks:

- U1 scale identities;
- numerical quadrature of `int w(t) dt/t` against `log 2`;
- positivity/nonvanishing of inverse Mellin moments `m=0,...,10`;
- finite approach of `sum mu(d)/d^2` to `6/pi^2`;
- the explicit primitive rank-one constant.

Observed output:

```text
G983 CHECKER PASS
scale-free U1 exponent identities PASS
G583 integral w(t)/t dt = 0.6931471799506448 target log(2)= 0.6931471805599453
inverse Mellin moments m=0..10 all positive; min= 0.6694422633166898 max= 2.244061703067407
sum_{d<=50000} mu(d)/d^2 = 0.6079271129624664 target 6/pi^2= 0.6079271018540267
primitive one-sided constant e=1 = 0.007398483172640792
finite computations are diagnostic only
```

Finite computation is diagnostic only; the exact identities are proved in RESULT Sections 2–5.

## 7. High-risk question: does this refute G917.A0 itself?

No.

The explicit rank-one material channel proves a **method obstruction**, not a lower bound for the complete physical scalar. The full G917 object still contains:

- the exact Stage-A determinant shell;
- fixed-target slow reciprocal phase;
- residual and hard-prime outer variables;
- one-count and conditioned local projectors;
- finite `(e,c,j)` aggregation;
- possible signed/complex cancellation across distinct outer physical states.

Therefore G983 does **not** claim

```text
|A0| >= c * natural_scale
```

and does not claim G917.A0 is false.

The strongest safe conclusion is:

```text
post-Stage-A material Poisson cancellation + primitive restoration +
coefficient-blind positivity cannot by themselves supply L^{-delta}.
```

A successful post-Stage-A proof must exploit cancellation across outer physical states while these explicit Mellin modes remain coherent.

## 8. Late sibling chronology

During G983, G974 appeared and later became read-only/hash-valid:

```text
3e025ea0dfd9508dc4530f0e25ff1b74fca7151eb1ffcecb767673954135430d  outputs/G974/RESULT.md
```

It was read **only after** the independent G983 Mellin derivation. G974 proves the normalized Stage-A determinant, reciprocal phase and Poisson argument are all fixed compact/unit-scale and contain no growing spectral parameter. This independently agrees with G983's coefficient-specific no-go.

At the final pre-write sibling gate:

```text
G975  writable RESULT, no RESULT.sha256
G976  writable RESULT, no RESULT.sha256
G977  writable RESULT, no RESULT.sha256
G981  no RESULT
G982  writable RESULT, no RESULT.sha256
```

None of those provisional sibling conclusions is used positively.

## 9. Successor target

The minimal A0-only target is now a signed outer-state theorem, not a generic material large sieve:

```text
G983.M: retain the literal G917 determinant shell, actual Poisson profiles,
primitive/local projectors, one-count, bounded (e,c) family and fixed target;
prove the aggregate resonant Archimedean/Mellin material operators gain a
fixed negative logarithm through cancellation across outer physical states
before any coefficient-uniform positive norm.
```

Two broader alternatives remain:

- move back to the discrete determinant/resonant-major architecture of frozen G919 and late-frozen G974, where the identity/resonant orbit must remain signed;
- move further back to G924's pre-Cauchy `H^{-1/2}` material theorem, which would bypass A0 and also bridge the post-`4/7` U1 wall.

No successor theorem is proved by G983.

## 10. Final mathematical status before filesystem closeout

- New Poisson–Mellin residue: **PROVED**.
- Exact G583 `M_{-1}=log2`: **PROVED**.
- Explicit primitive rank-one constant: **PROVED**.
- Low polynomial modes `m=0,...,10`: **PROVED nonzero**.
- Generic post-Stage-A material-only fixed-log mechanism: **NO-GO at theorem-class level**.
- Full physical A0 lower bound: **NOT PROVED**.
- G917.A0 estimate: **OPEN**.
- Whole U1 equality: **OPEN**.
- Binary Goldbach: **OPEN**.

## 11. Filesystem closeout

Final verification after writing the mathematical result:

- `python outputs/G983/CHECKER.py`: **PASS**.
- `python -m py_compile outputs/G983/CHECKER.py`: **PASS**; transient `__pycache__` removed afterward.
- incomplete-token audit over RESULT/TRACE: **PASS / zero findings**.
- scoped `git diff --check -- outputs/G983`: **PASS**.
- scoped `git status --short -- outputs/G983`: only `?? outputs/G983/`, as expected for the task-owned new output directory.
- Local Shell secret scan on `outputs/G983/**/*`: **zero findings**.
- `RESULT.md` frozen read-only: **YES**.
- final RESULT SHA-256:

```text
b6be3ceb68b55534c8dcdb04304331747acf30de120358cb4bfcdca995858e45  RESULT.md
```

- `RESULT.sha256` sidecar matches the frozen RESULT: **YES**.

No file outside `outputs/G983` was written by G983. No Lean/lake and no push were run.

Durable plan/session completion is recorded in the LWS logical session after this trace update.
