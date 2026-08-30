# G251 TRACE — hostile audit of Route120 selector moments

Date: 2026-08-30  
Durable child: `goldbach-g251-260830`  
Logical session: `s_9794f40f3f3ba1b1dd09765e`  
Active run: `r_3878f49f35a4295c024cc4e2`

## T00 — durable session, Goal mode, binding, and scope

Started a **new** Local Shell MCP durable logical session before substantive work and created a Goal-mode plan.

Bound the LWS child from

`D:\Documents\tools\localshell-web-supervisor`

using

```text
$env:PYTHONPATH='src'; python -m lws child-bind-session goldbach-g251-260830 --session-id s_9794f40f3f3ba1b1dd09765e
```

The command returned

```text
goldbach-g251-260830 session=s_9794f40f3f3ba1b1dd09765e
```

Persistent project writes are confined to `outputs/G251/`. No Lean/lake command was run. No push was performed. No shared synthesis file was edited.

Task: hostile-check Route120's exact selector Dirichlet factorization, reciprocal zero moment, differentiated truncated-Mobius estimate, Mertens-product derivatives, first logarithmic moment, local smooth-kernel guardrail, and the second/third and general fixed higher signed logarithmic moments. Goldbach must remain OPEN.

---

## T01 — exact project inputs and hashes

Read independently:

- `00_RESEARCH_PROTOCOL.md`  
  SHA-256 `67fac6d6ac80dd8ba8158a0b240474d182701bcbe4b7fbc4e40ee5d4687e7ad3`
- `tasks/G251.md`  
  SHA-256 `8ecb1afaebf69603cbfba65159a3be183b82d73b6360513f181f490914d7ab97`
- `synthesis/PARENT_ROUTE_118_selector_compression_and_two_sign_TypeII_target.md`  
  SHA-256 observed in this session: `39d2753d51674a508fdf45cc87417fda1809d127184a74589e9663020730401f`
- `synthesis/PARENT_ROUTE_120_selector_zero_moment_but_first_log_moment_revives.md`  
  SHA-256 `4e124cda8b9f536865a03ce3a7473cde5c3a21186038a15dda09d4158110d9df`
- `outputs/G106/RESULT.md`  
  SHA-256 `a41b5230f9dfeb10e6a68fa40718dba8665ff5a2b5c8c2cb2f54ffc9a14d877d`
- `outputs/G106/TRACE.md`  
  SHA-256 `b6c9c19a6dbabb157415dd3b601425a827252d1a3dac23c2d62412e9f1c914e6`
- `outputs/G227/RESULT.md`  
  SHA-256 `0fca9cc76547140dcffdf2b13c3feea0f2ba623dac5b511a3521ce7da7a50a98`
- `outputs/G227/TRACE.md`  
  SHA-256 `3ee5a2751ea5a7762b2226416db6a28bd5add43256188da8ea4c115c3075e41d`
- `outputs/G243/RESULT.md`  
  SHA-256 `6873a685a3ddefc493688c77b9ab928680ecfa1d6b99d89749aee7abfc0de04c`
- `outputs/G243/TRACE.md`  
  SHA-256 `f0f14b7987c5e7e6878b554d29c64518e43c2de9850890940d4006a2cd846e17`
- `outputs/G245/RESULT.md`  
  SHA-256 `a33cae69cff9053328c3ed23c3e9a2f6fdb2617a8c78682b06202e478118ead5`
- `outputs/G245/TRACE.md`  
  SHA-256 `979fbf4ca09a29bfcce176312831a0beae6221bd583c8079fdd92f28e5c25559`
- `outputs/G246/RESULT.md`  
  SHA-256 `4e5c7f0df34d74d821db2b30dbc03b5cf92705031d7973fd50eb6815caa975c0`
- `outputs/G246/TRACE.md`  
  SHA-256 `11db4661d1d68d12b338f5f584fccb290f7b04b403965d11b19e9d337d06cc99`

The requested earlier audits were used as cross-checks, not as substitutes for the independent derivations below.

---

## T02 — primary zero-free/Perron source read directly

Primary cached source:

`outputs/G35/hl_v2_src/Huang-Li_CANT_2019_updated.tex`  
SHA-256 `9b9a204484ea053eac27eca53ff515075fb6c48bf29f7550711cfb2983f8ee4f`.

Read the source proof around lines 231--365 directly. Relevant source mechanics:

1. factorization of a coefficient Dirichlet series as `zeta(1+s)^(-1) h_N(s)`;
2. finite Perron on `sigma0=1/log R`;
3. explicit truncation error polynomial in `log R` times `1/T`;
4. shift to `sigma1=-c/log T` inside the classical zeta zero-free region;
5. bounds on `1/zeta` and logarithmic derivatives at non-small height;
6. balanced choice `T=exp(sqrt(c log R))`, yielding `exp(-c sqrt(log R))` decay.

The low-height issue is treated source-faithfully using `Z(s)=1/zeta(1+s)`, which is analytic and satisfies `Z(s)=s+O(s^2)` near zero; this is also the repair independently documented in G106.

A broad local text search for a separate cached statement named “Mertens theorem” encountered Windows/path/tooling noise and `rg` is not installed. No mathematical inference depends on that search. Instead the standard Mertens and PNT consequences used below are derived from the same classical zero-free/Perron input just inspected.

---

## T03 — exact factorization rederived

Route118 gives

\[
c_R=b_R*h_R,
\qquad b_R(s)=\mu(s)1_{s\le R},
\qquad h_R(h)=1_{P^+(h)\le R}.
\]

Thus coefficientwise

\[
c_R(q)=\sum_{sh=q}\mu(s)1_{s\le R}1_{P^+(h)\le R}.
\]

For `Re z>0`, the `s` sum is finite and the `h` series factors over only finitely many primes:

\[
\sum_{P^+(h)\le R}h^{-z}
=\prod_{p\le R}(1-p^{-z})^{-1}.
\]

Therefore exactly

\[
C_R(z)=M_R(z)H_R(z)
\]

for `Re z>0`. This strengthens Route120's conservative `Re z>1` starting domain. No continuation is actually needed near `z=1`.

---

## T04 — direct Perron proof of the truncated first derivative

Set

\[
Z(s)=\frac1{\zeta(1+s)}.
\]

For `Re s>0`,

\[
Z'(s)=\sum_{n\ge1}\frac{-\mu(n)\log n}{n^{1+s}}.
\]

Hence the truncated sum of interest is

\[
M_R'(1)=-\sum_{n\le R}\frac{\mu(n)\log n}{n}.
\]

Use the same finite-Perron geometry as Huang--Li:

- `sigma0=1/log R`;
- height `T`;
- shift to `sigma1=-c0/log T`;
- `T=exp(c sqrt(log R))`.

The Perron integrand is `Z'(s)R^s/s`. At `s=0`,

\[
Z(s)=s-\gamma s^2+O(s^3),
\qquad Z'(0)=1,
\]

so the crossed residue equals `1`.

On the shifted zero-free contour, `Z'` is bounded by a fixed power of `log T`; the coefficient size `O(log n/n)` gives a finite-Perron truncation no worse than a fixed polynomial in `log R` times `1/T`. Thus

\[
M_R'(1)=1+O((\log R)^C e^{-c\sqrt{\log R}}).
\]

This directly verifies the differentiated **truncated** Mobius estimate and avoids the forbidden shortcut of merely differentiating `1/zeta(z)` at the boundary and assuming the finite partial sum follows.

---

## T05 — partial summation sharpens the fixed-order error

The same zero-free contour applied to `1/zeta(s)` gives the classical Mertens estimate

\[
\mathcal M(x):=\sum_{n\le x}\mu(n)
\ll x e^{-c\sqrt{\log x}}.
\]

For fixed `j`, partial summation of

\[
\sum_{n>R}\mu(n)(-\log n)^j/n
\]

against `\mathcal M(x)` gives

\[
M_R^{(j)}(1)
=(1/\zeta)^{(j)}(1)
+O_j((\log R)^{j+1/2}e^{-c\sqrt{\log R}}).
\]

Writing `r=log R`, the first values are

\[
M_R(1)=O(r^{1/2}e^{-c\sqrt r}),
\]

\[
M_R'(1)=1+O(r^{3/2}e^{-c\sqrt r}),
\]

\[
M_R''(1)=-2\gamma+O(r^{5/2}e^{-c\sqrt r}),
\]

and `M_R'''(1)=O(1)` with exponentially small truncation error.

At `R=exp(ell^3)`, every fixed polynomial in `r` times `e^{-c sqrt r}` is `O_A(L^{-A})` for every fixed `A`.

---

## T06 — Mertens product and logarithmic derivatives of `H_R`

Using the PNT consequence of the same zero-free region and partial summation,

\[
\sum_{p\le R}1/p=\log\log R+B_1+o(1).
\]

Together with the convergent higher-prime-power part of `log H_R(1)`, comparison with `log zeta(s)` near `s=1` gives Mertens' product theorem

\[
H_R(1)=e^\gamma r(1+o(1)).
\]

Exact logarithmic differentiation gives

\[
\lambda_1:=(\log H_R)'(1)
=-\sum_{p\le R}\frac{\log p}{p-1}
=-r+O(1).
\]

For higher derivatives,

\[
\lambda_j=(-1)^j
\sum_{p\le R}\sum_{k\ge1}
 k^{j-1}(\log p)^j p^{-k}.
\]

The `k>=2` piece is bounded for fixed `j`; PNT partial summation gives

\[
\lambda_2=\frac12r^2+O(1),
\qquad
\lambda_3=-\frac13r^3+O(1).
\]

Hence

\[
H_R'(1)=-(e^\gamma+o(1))r^2,
\]

\[
H_R''(1)=\left(\frac32e^\gamma+o(1)\right)r^3,
\]

and generally `H_R^{(m)}(1)=O_m(r^{m+1})` for fixed `m`.

---

## T07 — zero, first, second, and third signed moments

Use `C_R=M_RH_R`.

### Zero moment

\[
C_R(1)=M_R(1)H_R(1)
=O(r^{3/2}e^{-c\sqrt r})
=O_A(L^{-A}).
\]

### First moment

\[
C_R'(1)=M_R'H_R+M_RH_R'
=(e^\gamma+o(1))r.
\]

Therefore

\[
\sum_q\frac{c_R(q)\log q}{q}
=-C_R'(1)
=-(e^\gamma+o(1))r.
\]

### Second moment

\[
C_R''=M_R''H_R+2M_R'H_R'+M_RH_R''.
\]

The middle term dominates, giving

\[
C_R''(1)=-(2e^\gamma+o(1))r^2.
\]

Thus

\[
\sum_q\frac{c_R(q)(\log q)^2}{q}
=-(2e^\gamma+o(1))r^2.
\]

### Third moment

\[
C_R'''=M_R'''H_R+3M_R''H_R'
+3M_R'H_R''+M_RH_R'''.
\]

The term `3M_R'H_R''` dominates, giving

\[
C_R'''(1)=\left(\frac92e^\gamma+o(1)\right)r^3.
\]

Therefore

\[
\sum_q\frac{c_R(q)(\log q)^3}{q}
=-\left(\frac92e^\gamma+o(1)\right)r^3.
\]

The signs and constants were checked independently below by finite computation.

---

## T08 — general fixed higher-moment ledger and Route120 repair

For fixed `a>=1`, `M_R^{(a)}(1)=O_a(1)`, while `M_R(1)` is exponentially small. For fixed `m`, `H_R^{(m)}(1)=O_m(r^{m+1})`. Leibniz therefore gives

\[
C_R^{(j)}(1)=O_j(r^j)
\]

for every fixed `j>=1`, equivalently

\[
\sum_q\frac{c_R(q)(\log q)^j}{q}=O_j(r^j).
\]

For a genuine fixed finite expansion

\[
\frac Nq\sum_{j=0}^J A_j(\log q/L)^j
\]

with fixed `J` and uniformly bounded `A_j`:

- `j=0` is arbitrary-log small by the zero moment;
- `j=1` contributes `-(e^gamma+o(1))A_1 Nr/L`, which is dangerous if `A_1!=0`;
- every fixed `j>=2` contributes `O_j(Nr^j/L^j)=o(N/L)` because `r^j/L^{j-1}->0`.

Recommended repair to Route120's wording:

> State the harmlessness only for each fixed finite order with uniformly bounded coefficients/derivatives. The moment bound is not uniform in an `N`-dependent Taylor order, coefficients growing with `N`, or an uncontrolled remainder. Those cases require a separate absolute-moment/tail estimate.

No correction is needed to the core first-order guardrail.

---

## T09 — finite sign/constant diagnostic (evidence only)

Ran a dependency-free in-memory Python Mobius sieve and exact finite Euler-product derivative computation for `R=1000,10000,100000,200000`. No project file was written.

At `R=200000` the diagnostic gave

```text
M_R'(1) = 0.9997135290446543
[first moment] / [-e^gamma log R]          = 0.9996050377740786
[second moment] / [-2e^gamma (log R)^2]   = 0.9997688967999059
[third moment] / [-(9/2)e^gamma(log R)^3] = 0.999947198486473
```

At `R=100000` the corresponding ratios were approximately `1.0112`, `1.0127`, and `1.0143`.

These computations are only a sanity check for signs/constants. T03--T08 contain the proof-level argument from standard zero-free/PNT inputs.

---

## T10 — hostile conclusion before freeze

No fatal flaw was found in Route120.

Certified:

1. exact `C_R=M_RH_R`, in fact on `Re z>0`;
2. arbitrary-log reciprocal zero moment at the promoted cutoff;
3. direct source-faithful Perron proof of the differentiated truncated sum;
4. sharper fixed-order derivative truncation by Mertens partial summation;
5. Mertens product and first logarithmic derivative of `H_R`;
6. first signed logarithmic moment with constant `-e^gamma`;
7. second and third signed moments with constants `-2e^gamma` and `-(9/2)e^gamma`;
8. fixed higher moment bound `O_j((log R)^j)`;
9. first-order local smooth-kernel obstruction `N log R/L`;
10. harmlessness of every fixed bounded order `j>=2` after division by `L^j`.

Qualified:

- the higher-order harmlessness is fixed-order, not uniform in growing Taylor order or coefficients;
- the actual Route118 divisor-localized Type-II kernel is not a smooth `G(log q/L)` test, so these moment facts do not estimate it.

Goldbach remains OPEN.

## T11 — freeze / validation / durable completion

`RESULT.md` was frozen before hashing. Final SHA-256:

```text
559CE91B617800BFE1B8CA4615E3194FEC7D70763137BC9D3CCEE0A9BDB1C13E
```

Scoped validation before durable completion:

- `outputs/G251/` contains exactly `RESULT.md` and `TRACE.md`;
- strict UTF-8 decoding passed for both files with no U+FFFD replacement character;
- `git diff --check -- outputs/G251` returned no whitespace error;
- `git status --short -- outputs/G251` showed only the task-owned untracked directory;
- `secret_scan` on `outputs/G251/*.md` returned no findings;
- no Lean/lake command was run;
- no push was performed.

The first `child-complete` attempt was blocked by stale spawn `spawn_a81ae079ea67431c` in state `ARMED`. `child-spawn-status` showed that this was strictly pre-send: `window_handle`, `browser_pid`, `conversation_url`, and `worker_id` were all null, with no prompt-submission evidence. The read-only reconcile helper could not transition `ARMED -> RECONCILE_REQUIRED` because that transition is intentionally disallowed.

The LWS registry state machine explicitly permits `ARMED -> FAILED`. Using that typed registry API, and only after asserting all browser/conversation fields were null, the stale pre-send attempt was terminalized `FAILED` with metadata `prompt_replayed=false`, `terminalized_pre_send=true`, the current bound-session reconciliation source, and the frozen RESULT hash. No browser mutation and no prompt replay occurred.

The official completion command was then retried and succeeded:

```text
child_task_id: goldbach-g251-260830
durable_task_status: completed
completion_ref: outputs/G251/RESULT.md#sha256=559CE91B617800BFE1B8CA4615E3194FEC7D70763137BC9D3CCEE0A9BDB1C13E
generation: 0
protocol_revision: 1
legacy_task_state: COMPLETED
```

`RESULT.md` remained frozen throughout reconciliation and durable completion.
