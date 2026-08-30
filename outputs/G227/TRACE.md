# G227 TRACE — hostile audit of Route103 `M_R` first moment and AP uniformity

Date: 2026-08-30  
Durable child: `goldbach-g227-260830`  
Logical session: `s_4aeded66fcfedf8a53a05cd0`  
Active run: `r_fd64a99ea3a9ce79caf909a8`

## T00 — protocol, isolation, durable Goal session

Started a new Local Shell MCP durable logical session and Goal plan before substantive work. Bound it from the LWS repo with

```text
$env:PYTHONPATH='src'; python -m lws child-bind-session goldbach-g227-260830 --session-id s_4aeded66fcfedf8a53a05cd0
```

which returned

```text
goldbach-g227-260830 session=s_4aeded66fcfedf8a53a05cd0
```

Hard constraints obeyed: no Lean/lake, no push, no destructive workspace operation. Persistent project writes are confined to `outputs/G227/`.

## T01 — exact inputs and hashes

Read in full:

- `00_RESEARCH_PROTOCOL.md`  
  SHA-256 `67FAC6D6AC80DD8BA8158A0B240474D182701BCBE4B7FBC4E40EE5D4687E7AD3`
- `tasks/G227.md`  
  SHA-256 `34F3A32A957077FF97B57A21D6FBA80305EB928B2D5912B97C8AC3888A15D755`
- `synthesis/PARENT_ROUTE_102_truncated_mu_log_boundary_compression.md`  
  SHA-256 `912C325A9E33186F21C328A507FD771755E53AF23EDEDA3A20FCBB2112002AAB`
- `synthesis/PARENT_ROUTE_103_MR_first_moment_reduced_AP_candidate.md`  
  SHA-256 `4E77CCA38C8D0BCC8E5CA42EEE8233C3500C9FD7D259B4082ABB36A45E3EB221`
- `outputs/G106/RESULT.md`  
  SHA-256 `A41B5230F9DFEB10E6A68FA40718DBA8665FF5A2B5C8C2CB2F54FFC9A14D877D`
- `outputs/G116/RESULT.md`  
  SHA-256 `A896D2242C81DB707D03A055236E315BEE6E5FF19DC2E75E597E4FCEDD95CB1C`
- `outputs/G153/RESULT.md`  
  SHA-256 `3406D9A798AF48C243791806597DF4896F5F37B9DC4621980F4269E60C51EEAD`
- `outputs/G219/RESULT.md`  
  SHA-256 `E3013B29FA2E0FE2D7855051DB71C64854DED5D812760A9EFFE3DF7F88A9D198`

Also read the corresponding G106/G116/G153/G219 TRACE files in full.

Primary source read directly:

- `outputs/G35/hl_v2_src/Huang-Li_CANT_2019_updated.tex`  
  SHA-256 `9B9A204484EA053EAC27ECA53FF515075FB6C48BF29F7550711CFB2983F8EE4F`

The primary-source regions inspected directly were lines 185--380, especially:

- Goldston--Yildirim coefficient lemma statement, lines 193--212;
- Huang--Li Lemma 2 statement, lines 216--229;
- Euler factorization `f_N=zeta(1+s)^(-1)h_N`, lines 231--256;
- explicit finite Perron formula and truncation error, lines 269--281;
- zero-free shift `sigma1=-c/log T`, lines 283--307;
- contour estimates and choice `T=exp(sqrt(c log R))`, lines 327--364.

The source was used only for the standard Perron/zero-free mechanism. All `M_R` and `A_q` identities below were rederived independently.

## T02 — Route103 complete first moment rederived

From

`M_R(m)=sum_{d|m,d<=R}mu(d)`

finite interchange gives exactly

`sum_{m<=X}M_R(m)=sum_{d<=R}mu(d) floor(X/d)`.

Writing `floor(X/d)=X/d+epsilon_d`, `|epsilon_d|<1`, gives

`sum_{m<=X}M_R(m)=X A(R)+E`,

`A(R)=sum_{d<=R}mu(d)/d`,

with the literal bound

`|E|<=sum_{d<=R}|mu(d)|<=R`.

No asymptotic assumption is needed for this identity.

## T03 — independent Perron audit for `A(R)`

Use

`F(s)=sum mu(d)d^(-1-s)=1/zeta(1+s)`.

At `s=0`, `F(s)=s+O(s^2)`, so the Perron integrand `F(s)R^s/s` is analytic there: no residue is crossed.

Take

`sigma0=1/log R`,

`T=exp(c sqrt(log R))`,

`delta~1/sqrt(log R)`,

and shift to `sigma=-delta`, strictly inside the zero-free region.

The primary Huang--Li finite Perron formula shows the standard sharp-cutoff error. Here the coefficients are easier (`<=1/d`) than Huang--Li's `polylog(d)/d` coefficients. Splitting the near-boundary window `|d-R|<=R/T` and dyadic annuli gives only `polylog(R)/T`; an exact integer boundary contributes at most `1/R`. Thus no `R/T` loss occurs.

On the left line, `|1/zeta(1+s)|<<log T` at height `>=2`; on bounded height use analyticity of `Z(s)=1/zeta(1+s)` directly, as in the G106 repair. The vertical integral is `polylog(R) R^-delta`; horizontals are `polylog(R)/T`. Choosing the usual balanced `T` gives

`A(R)<<poly(log R) exp(-c sqrt(log R))`.

At `log R=ell^3`, this is `exp(-c ell^(3/2)+O(log ell))`, hence `O_A(L^-A)` for every fixed `A`.

Scale check for the floor error on macroscopic `X`:

`log(R L^A/X)=ell^3+A ell-log X -> -infinity`

when `log X asymp log N`. Therefore the complete first moment is `O_A(XL^-A)`.

## T04 — smooth-weight Euler summation

For absolutely continuous compactly supported `w`, the discrepancy of a Riemann sum on a lattice of spacing `d/X` is bounded by `||w||_infinity+integral|w'|`. Thus, uniformly in `d`,

`sum_{k>=1} w(dk/X) = (X/d) integral w + O(||w||_BV)`.

Multiplying by `mu(d)` and summing `d<=R` gives exactly the Route103 formula

`sum_m M_R(m)w(m/X)=X A(R) integral w + O(R||w||_BV)`.

The claimed arbitrary-log consequence is valid for fixed or polylogarithmic BV norm.

## T05 — reduced AP formula rederived

For `(a,q)=1`, the congruence `dk=a mod q` has no solution if `(d,q)>1`. If `(d,q)=1`, it gives one class `k=a d^{-1} mod q`, so

`# {k<=X/d: dk=a mod q}=X/(dq)+O(1)`.

Summing over `d<=R` gives

`sum_{m<=X,m=a mod q} M_R(m) = (X/q)A_q(R)+O(R)`

with

`A_q(R)=sum_{d<=R,(d,q)=1}mu(d)/d`.

The error is uniform in reduced `a`.

## T06 — hostile finite Euler-product audit for polynomial `q`

This was the main G227 target.

### Exact removal of primes above the cutoff

Define

`q_R=product_{p|q,p<=R} p`.

For every `d<=R`, `(d,q)=1` iff `(d,q_R)=1`. Hence `A_q(R)=A_{q_R}(R)` exactly. This is cleaner than trying to carry all `p>R` factors through Perron.

### Product on the actual shrinking line

For the reduced `q_R`,

`F_q(s)=1/zeta(1+s) * P_q(s)`,

`P_q(s)=product_{p|q}(1-p^(-1-s))^-1`.

On `sigma>=-delta`, `delta=O(ell^-3/2)`,

`log|P_q(s)| << sum_{p|q} p^(-1+delta)`.

Assume `q<=N^C`. Split at `Y=2(C+1)L`.

Small primes:

`delta log Y = O(ell^-1/2)`, hence `p^delta=O(1)` and

`sum_{p|q,p<=Y}p^(-1+delta) << sum_{p<=Y}1/p << log log Y << log ell`.

Large primes:

their count is at most `CL/log Y` from `sum_{p|q}log p<=CL`. Monotonicity of `x^(-1+delta)` gives

`sum_{p|q,p>Y}p^(-1+delta) << (CL/log L)(CL)^(-1+delta) << L^delta/log L = O(1)`

because `delta log L=delta ell=o(1)`.

Therefore `P_q(s)<<_C ell^K` on the actual contour. No fixed negative strip is claimed or needed.

### Perron

At zero,

`F_q(s)=(s+O(s^2))P_q(0)`,

so `F_q(s)R^s/s` is analytic. The coefficient bound is still `1/d`, independent of `q`, so Perron truncation is uniform. The contour therefore gives

`A_q(R)<<_C ell^K (log R)^K exp(-c sqrt(log R))`.

At the promoted cutoff this is `O_{A,C}(L^-A)` for every fixed `A,C`.

Conclusion: Route103 (103.14) survives hostile audit.

## T07 — largest safe modulus range from the literal lattice error

The exact reduced AP formula is

`S=(X/q)A_q(R)+O(R)`.

After asking for the desired coefficient saving, the `O(R)` term is <= the target `X/(qL^A)` exactly when

`q R L^A << X`.

Thus the largest safe range delivered by this **elementary** error bound is

`q << X/(R L^A)`

for the requested exponent `A`.

The parent range `q<=sqrt(X)L^B` is safely inside this because

`R L^(A+B)=exp(ell^3+O(ell))=o(sqrt X)`.

This is a strengthening, not a contradiction.

## T08 — general nonprimitive formula

For arbitrary `a`, let `h=(d,q)`. Then `dk=a mod q` is solvable iff `h|a`; after division by `h` it is one class modulo `q/h`. Therefore

`# = X h/(dq)+O(1)`

and

`sum_{m<=X,m=a mod q}M_R(m)=(X/q)B_{a,q}(R)+O(R)`

with

`B_{a,q}(R)=sum_{d<=R,(d,q)|a} mu(d)(d,q)/d`.

If `g=(a,q)`, the infinite Euler series has local factors

- `1-p^(-1-s)` for `p not|q`;
- `1` for `p|q`, `p not|g`;
- `1-p^(-s)` for `p|g`.

Equivalently it is

`zeta(1+s)^(-1) product_{p|q}(1-p^(-1-s))^-1 product_{p|g}(1-p^(-s))`.

The extra `p|g` factors are exactly where reduced-residue uniformity can fail.

## T09 — explicit nonprimitive boundary-prime counterexample

Choose a prime `p` with `R/2<p<=R` (Bertrand). Set `q=p,a=0`.

Then

`B_{0,p}(R)=A_p(R)-A_p(R/p)`.

Since `R/p<2`, the second sum contains only `d=1`, so `A_p(R/p)=1`. The first excludes the single `d=p` term from `A(R)`, so

`A_p(R)=A(R)+1/p`.

Hence

`B_{0,p}(R)=A(R)+1/p-1=-1+o(1)`.

Therefore

`sum_{m<=X,p|m}M_R(m)= -X/p + o(X/p)`

for macroscopic X, since `A(R)` is arbitrary-log small, `1/p=o(1)`, and `R=o(X/p)` because `R^2=o(X)`.

Direct exact identity used as a sign check:

for `p in (R/2,R]`, divisors of `pk` that contain `p` and are `<=R` consist only of `p`, unless `p|k` in which case that same prime divisor is already present in `k`. Thus

`M_R(pk)=M_R(k)-1_{p not|k}`.

Summing to `Y=floor(X/p)` gives

`sum_{k<=Y}M_R(pk)=sum_{k<=Y}M_R(k)-Y+floor(Y/p)`.

This independently reproduces the negative main term.

## T10 — finite diagnostics

A first diagnostic attempt imported `sympy`, which is not installed in the Local Shell workbuddy environment and failed before any mathematical check ran. No project file was written.

A second self-contained Python diagnostic used a Möbius sieve and exact divisor enumeration.

Ten random reduced-residue tests all satisfied the predicted residual bound `|S-X A_q/q|<=R`. Sample rows included:

```text
R=22 X=678 q=4 a=3   residual=-0.917950
R=36 X=547 q=25 a=17 residual= 0.607375
R=18 X=490 q=23 a=8  residual=-1.040813
```

Boundary-prime nonprimitive checks showed the predicted `-Y` scale:

```text
R=30  p=29  X=20000  Y=689  S=-685  S/Y=-0.9942
R=50  p=47  X=20000  Y=425  S=-423  S/Y=-0.9953
R=100 p=97  X=20000  Y=206  S=-196  S/Y=-0.9515
R=200 p=199 X=20000  Y=100  S=-99   S/Y=-0.9900
```

The direct identity and the general `B_{a,q}` formula agreed exactly in every displayed case. These computations are corroboration only; the proof is algebraic.

## T11 — what nonprimitive sectors can still be recovered

The counterexample rules out a uniform theorem over all residues, but not every nonprimitive class is bad.

If `(a,q)` has no prime factor `<=R`, then for every `d<=R` the condition `(d,q)|a` forces `(d,q)=1`; hence `B_{a,q}(R)=A_q(R)` and the reduced coefficient theorem applies unchanged.

For a fixed common prime `p`, one has explicitly

`B_{0,p}(R)=A_p(R)-A_p(R/p)`.

If both cutoffs `R` and `R/p` remain in the same zero-free regime, this difference is small. The failure occurs when a common factor enters the truncation boundary, e.g. `p~R`, making the lower cutoff `R/p=O(1)`. General fixed-gcd inclusion-exclusion can be handled similarly, but no uniform polynomial-modulus nonprimitive theorem follows without quantitative control of every induced cutoff.

## T12 — one-variable cancellation does not touch Route102 prime kernels

Route102 couples `M_R(m_i)` to inner von Mangoldt variables through

`m_1 r + m_2 s = N`.

The outer weight as a function of one `m_i` is neither smooth nor an unweighted residue indicator. It contains a reflected prime constraint depending on the other live variables. Thus the first-moment/AP lemma cannot legally be substituted into the coupled sum.

A hard sanity check is available without touching the full kernel. For every prime power,

`M_R(p^k)=0` if `p<=R`, because the only squarefree divisors contributing are `1,p`;

`M_R(p^k)=1` if `p>R`, because only `1` lies below the cutoff.

Therefore exactly

`sum_{m<=X}M_R(m)Lambda(m)=sum_{p>R,p^k<=X}log p`.

For macroscopic `X`, PNT gives `psi(X)~X`; the omitted prime-power bases `p<=R` contribute at most `pi(R) log X = N^{o(1)}`, hence

`sum M_R Lambda ~ X`.

So a natural prime weight converts a tiny complete first moment into a full-size main term. This decisively blocks any inference of Route102 prime-kernel cancellation from Route103 one-variable cancellation alone.

## T13 — Cauchy / second moment

Route102 gives `M_R(m)=1` for every `R`-rough integer. Standard fundamental-sieve estimates at `R=N^{o(1)}` and macroscopic `X` give a rough population of order `X/log R`, hence

`sum_{m<=X}|M_R(m)|^2 >= #R-rough(m) >> X/log R`.

This is much larger than `X/L^A`. Thus Route103's warning against early absolute values/Cauchy is correct.

## T14 — hostile conclusions

Certified:

1. exact first moment and literal `O(R)` floor error;
2. smooth BV formula and `O(R||w||_BV)` error;
3. exact reduced-residue AP formula;
4. `A_q(R)<<_{A,C}L^-A` uniformly for polynomial `q`, with explicit shrinking-contour Euler-factor proof;
5. root-size AP range, and stronger natural elementary endpoint `qRL^A<<X`;
6. exact general nonprimitive coefficient formula;
7. no legal insertion of one-variable lemmas into the Route102 coupled prime kernels.

Refuted/qualified:

1. any hidden suggestion that all nonprimitive residues should behave like reduced ones is false;
2. carrying `p>R` factors as an analytic tail is unnecessary—discard them exactly for the truncated coefficient;
3. root-size is not the largest range delivered by the elementary progression error;
4. unweighted cancellation is not robust under prime weights; `sum M_R Lambda~X`.

Goldbach remains OPEN.

## T15 — frozen RESULT hash and scoped verification

RESULT.md SHA-256: `0FCA9CC76547140DCFFDF2B13C3FEEA0F2BA623DAC5B511A3521CE7DA7A50A98`

Scoped git status at freeze time:

```text
?? outputs/G227/
```

The task-owned directory contains exactly `RESULT.md` and `TRACE.md`. `RESULT.md` is frozen from this point onward. No Lean/lake and no push.


## T16 — durable completion reconciliation

The first `child-complete` attempt was correctly blocked by pre-existing spawn `spawn_feeca8762d574810`, initially observed in `WINDOW_BOUND`. Running official read-only `child-spawn-reconcile` moved it to `RECONCILE_REQUIRED` with the fence `child-spawn outcome remains ambiguous; do not open/send again`; no prompt was replayed.

Read-only Chrome/UIA and History evidence then established the recycled-window chronology:

- exact tagged G227 project URL with owner token `spawn_feeca8762d574810:73fdede2af1f4da6` visited at `2026-08-30T03:05:17.858875+08:00`;
- durable spawn HWND/PID bound as `5770806 / 11060` at about `03:05:21+08:00`;
- the same HWND/PID canonicalized to `https://chatgpt.com/c/6a932d8d-8824-83e8-bcfc-f57112cf66a0`, title `Run Goldbach Task`, visited at `03:05:51.716444+08:00`;
- this new G227 logical session began at about `03:06:03+08:00`;
- no intervening ChatGPT conversation visit occurred between the tagged project visit and that canonical conversation.

A `Too many requests` overlay obscured the underlying accessibility text; its `Got it` acknowledgement was invoked once, but the overlay remained. No navigation, resend, close, or task-content mutation was performed. Given the exact HWND/PID plus owner-token/timing/canonicalization chain, the existing conversation was adopted with official `child-adopt` as worker `worker_9862d6af4faa`. The registry's explicitly allowed `RECONCILE_REQUIRED -> COMPLETED` spawn transition was then applied with asserted child, HWND/PID, canonical conversation, and adopted-worker identities, matching the recovery pattern previously recorded in G219.

After reconciliation, `child-complete` succeeded with:

```text
child_task_id: goldbach-g227-260830
durable_task_status: completed
completion_ref: outputs/G227/RESULT.md#sha256=0FCA9CC76547140DCFFDF2B13C3FEEA0F2BA623DAC5B511A3521CE7DA7A50A98
generation: 1
protocol_revision: 4
legacy_task_state: COMPLETED
```

`RESULT.md` remained frozen throughout this recovery.
