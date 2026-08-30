# G105 TRACE — independent duplicate audit of Route059 foundations

Date: 2026-08-31

Durable child: `goldbach-g105-260829`

Durable session: `s_bbd274c11f6c7a7c98971146`

Mode: Goal

Scope rule obeyed: workspace writes confined to `outputs/G105`.

No Lean/lake commands were run. No git push was run. G97/G98 were not read.

## 1. Session bootstrap

Started a new Local Shell MCP durable logical session with objective to execute the G105 hostile audit independently and preserve `TRACE.md` + `RESULT.md`.

Created a Goal plan with five stages:

1. bind and inspect protocol/task;
2. read required routes/audits/primary sources;
3. independently attack the fixed-power claims;
4. write G105 artifacts;
5. hash, mark complete, and finish.

Bound the session from the LWS repo using exactly:

```powershell
$env:PYTHONPATH='src'; python -m lws child-bind-session goldbach-g105-260829 --session-id s_bbd274c11f6c7a7c98971146
```

Binding succeeded:

```text
goldbach-g105-260829 session=s_bbd274c11f6c7a7c98971146
```

## 2. Protocol and task read

Read:

- `00_RESEARCH_PROTOCOL.md`, SHA-256 `67fac6d6ac80dd8ba8158a0b240474d182701bcbe4b7fbc4e40ee5d4687e7ad3`;
- `tasks/G105.md`, SHA-256 `b96feba5e20a6c392827adc30695bfe8a989a2160393a1e3668bd6023cf4d107`.

Extracted G105 attack targets:

- fixed-positive-power uniformity of Huang–Li low-divisor main term and coefficient Euler product;
- arbitrary-log mean error after splitting `x_m` at `N^delta`;
- repaired Route011 coprime AP main term when the lower `d` endpoint is `N^eta`;
- exact rough-composite zero;
- counterexample prime-complement bookkeeping;
- sharp assumptions on `eta`.

## 3. Route/source material read

Read parent route:

- `synthesis/PARENT_ROUTE_059_variable_alpha_rough_composite_reduction.md`, SHA-256 `bb1a393faf9c021abeabc1d28bfe7afd3d6d8eb20801c0880e31dc7693f10b5d`.

Read repaired high-`k` route:

- `synthesis/PARENT_ROUTE_011_high_k_BV_wedge.md`, SHA-256 `56c910cee7b10da3cf75c4914817d32ed3beb73878b788d5b01aa1aef37e260c`.

Read contextual exact-triangle / Huang–Li repair routes:

- `synthesis/PARENT_ROUTE_006_exact_triangular_signed_criterion.md`, SHA-256 `6bcffb24af24b915d092c036db7788ac6fba077b092f6ed3f1b73ec0a5ccb63e`;
- `synthesis/PARENT_ROUTE_005_huang_li_eq18_repair.md`, SHA-256 `ed07dcdb9acf5482583f44d4cf41e8e8588567d7d18deddac271af6f4e8855ee`.

Read the prior Route011 hostile repair audit because Route059 explicitly imports that corrected mechanism:

- `outputs/G44/RESULT.md`, SHA-256 `8606edbafc69f3c77f0a08d79c367fdc06fee3a208b315279c064bf8f668ae4f`.

Did not read G97 or G98.

## 4. Primary Huang–Li source inspection

Located and read the primary arXiv TeX:

- `outputs/G35/hl_v2_src/Huang-Li_CANT_2019_updated.tex`, SHA-256 `9b9a204484ea053eac27eca53ff515075fb6c48bf29f7550711cfb2983f8ee4f`.

Source-level checks performed:

### Lemma 1 / Goldston–Yıldırım

The source states for positive integer `N` and real `R` satisfying

```text
log N << log R
```

that

```text
sum_{d<=R,(d,N)=1} mu(d)/phi(d) log(R/d)
= S(N) + O(exp(-c sqrt(log R)))
```

and

```text
sum_{d<=R,(d,N)=1} mu(d)/phi(d)
= O(exp(-c sqrt(log R))).
```

This is the exact input needed for the triangular mean.

### Lemma 2 / `serieslemma`

The source states, again under `log N << log R`,

```text
A(N) sum_{d<=R,(d,N)=1} mu(d) log(1/d) g_N(d)/phi(d)
= S(N) + O(exp(-c sqrt(log R))).
```

It defines

```text
g_N(d)=prod_{p|d,p not| N} (p-1)^2/(p^2-p-1).
```

I inspected the proof rather than relying only on the statement. It writes

```text
f_N(s)=zeta(s+1)^(-1) h_N(s)
```

and obtains `N`-dependent bounds roughly

```text
|h_N(s)| << exp((log N)^(1/4)),
|h_N'(s)| << exp((log N)^(1/4)) log N,
```

then absorbs these into the zero-free-region contour estimate using `log N << log R`.

Consequence recorded: at `R=N^eta`, arbitrary-log saving is valid for every **fixed** `eta>0`, but constants/thresholds depend on eta. This is not a single uniform estimate as `eta->0`.

### Lemma `S11`

The source explicitly states for fixed `A>0`, `0<theta<1`, and `B=(log N)^(A+4)`:

```text
sum_{d<=N^theta} mu(d)log(1/d)
  sum_{b<=B,(bd,N)=1} mu(b)/phi([b^2,d])
= S(N)+O(log^{-A} N).
```

The proof extends `b` to infinity, obtains the `A(N) g_N(d)` Euler product, and invokes Lemma 2. This directly supports the fixed-positive-power low coefficient.

### Section 3.1 / `S_1(alpha)`

Checked the actual error geometry:

- `b>B` tail: `O(N log^4 N/B)`;
- noncoprime `(bd,N)>1`: `O(alpha B log^2 N)`;
- moduli: `q=[b^2,d] <= alpha B^2`;
- multiplicity: bounded by `tau_3(q)`;
- Cauchy–Schwarz reduces the AP error to maximal prime-distribution input.

For `alpha=N^eta`, fixed `eta<1/2`, the fixed power gap below `sqrt N` absorbs every fixed logarithmic loss required by maximal Bombieri–Vinogradov.

## 5. Independent low-side adversarial derivation

Derived:

```text
q <= N^eta log^{O_A}(N).
```

For any requested final `A`, maximal BV is available up to

```text
sqrt(N)/log^{C(A)}(N).
```

If fixed `eta<1/2`, then eventually

```text
N^eta log^{O_A}(N) <= sqrt(N)/log^{C(A)}(N).
```

Thus the AP error is arbitrary-log-small.

The Euler-product coefficient needs fixed `eta>0` from Huang–Li Lemma 2.

Edge attacks:

- `eta=0`: fails genuinely; `alpha=1`, and the low logarithmic divisor coefficient is zero rather than `S(N)`.
- `eta=1/2`: classical BV proof does not close because the worst truncated modulus is `sqrt(N)` times a positive log power.

Conclusion: full low side is supported for exactly fixed `0<eta<1/2` by this mechanism.

## 6. Independent triangular-mean derivation

Set

```text
x_m=ceil(m/alpha)-1,
alpha=N^eta.
```

Choose any fixed

```text
0<delta<1-eta.
```

Large range:

```text
x_m>=N^delta
```

implies `log N <<_delta log x_m`, so Lemma 1 gives

```text
J_N(m)=-S(N)+O_delta(log N exp(-c_delta sqrt(log N))).
```

Summing against `Lambda(N-m)` preserves arbitrary-log saving.

Small range:

```text
x_m<N^delta
```

implies

```text
m < alpha(N^delta+1) << N^(eta+delta).
```

Using `J_N(m)<<log^2 N`, the actual mean costs at most

```text
N^(eta+delta) log^3 N.
```

The corresponding omitted part of `S(N) C_mu(N)` and the `m<=alpha` range are also power-negligible. Because `eta+delta<1`, each is `O_A(N/log^A N)` for all fixed `A`.

Conclusion: no arbitrary-log failure. The mean alone only needs fixed `eta<1` and a fixed `delta<1-eta`.

## 7. Independent repaired Route011 endpoint audit

Used the corrected coprime main term

```text
-A(N) sum_{alpha<d<D,(d,N)=1}
 mu(d)h(d)log d * W_H(d)/d,
D=N/H.
```

Defined

```text
U_N(R)=A(N) sum mu(d)h(d)log d,
V_N(R)=A(N) sum mu(d)h(d)log d/d.
```

Checked the local coefficient identity

```text
h(p)/p=(p-1)/(p^2-p-1)=g_N(p)/phi(p).
```

Therefore Huang–Li Lemma 2 gives

```text
V_N(R)=-S(N)+O(exp(-c sqrt(log R))).
```

For a nonempty high-`k` block, `D>alpha=N^eta`. Thus every endpoint among `alpha`, `D/2`, `D` that is actually used is at least a constant multiple of `N^eta`. Fixed eta therefore keeps every endpoint inside the Huang–Li fixed-power regime.

Checked both interval formulas:

```text
D>=2alpha:
H(U(D/2)-U(alpha))
+N(V(D)-V(D/2))
-H(U(D)-U(D/2)).
```

```text
alpha<D<2alpha:
N(V(D)-V(alpha))
-H(U(D)-U(alpha)).
```

The common `-S(N)` in each `V` difference cancels exactly.

Also independently recovered the required `U_N` estimate by partial summation from `V_N`, splitting its integral at `R^(1/2)`. The constant term cancels up to the `R^(1/2)` boundary, and the zero-free-region error supplies arbitrary-log saving. Thus lowering the lower endpoint from root/polylog to a fixed `N^eta` creates no main-term defect.

The BV/truncation geometry is unchanged because after truncating `g,c` the modulus is `q<=DGC^2`, controlled by the same high-`H` condition; alpha only changes the lower `d` endpoint.

## 8. Exact rough-composite algebra

For squarefree `m`, checked algebraically:

```text
W_low(m)+W_high(m)=Lambda(m).
```

If `m` is squarefree composite and `P^-(m)>alpha`, only `d=1` occurs in the low divisor range and `log 1=0`, so

```text
W_low=0,
Lambda(m)=0,
W_high=0.
```

This is exact and does not depend on any distribution theorem.

Also checked prime behavior:

```text
m=p<=alpha  => W_high(p)=0,
m=p>alpha   => W_high(p)=log p.
```

## 9. Finite corroboration

First attempted a small exact checker with `sympy`; Local Shell's workbuddy Python did not have `sympy`, so this run failed before executing any mathematical test:

```text
ModuleNotFoundError: No module named 'sympy'
```

Rewrote the checker in pure Python with elementary factorization/Möbius/divisor routines. Tested multiple cutoffs `alpha` and squarefree `m<1000` for:

- complete low+high divisor identity;
- rough-composite zero;
- prime-complement high coefficient.

Result:

```text
PASS exact divisor split, rough-composite zero, and prime-complement coefficient on finite test grid
```

This was used only as finite corroboration, not as proof.

## 10. Counterexample prime-complement audit

Separated two issues.

1. Proper-prime-power **complements** are omitted by the squarefree `mu^2` reduction. Huang–Li's source bounds the resulting Goldbach-convolution error by `O(sqrt N log^3 N)`.

2. A **prime complement** `m=p>alpha` has high coefficient `log p`. If `N` is a Goldbach counterexample and `Lambda(N-p) != 0`, then `N-p` cannot be prime, so it must be a proper prime power (or `1`, which has zero Lambda). There are `O(sqrt N)` proper prime powers and each term has size `O(log^2 N)`. Therefore the total is `O(sqrt N log^2 N)`.

Conclusion: after power-negligible prime-power bookkeeping, nonzero physical high mass on a counterexample is supported on squarefree composite `m` with

```text
P^-(m)<=N^eta.
```

Repeated warning: this is physical support, not centered-discrepancy annihilation.

## 11. Final eta map

Independent conclusion by component:

- coefficient Euler product: each fixed `0<eta<1` in the source setup; not eta-uniform down to zero;
- classical-BV low AP error: fixed `eta<1/2`;
- full low side: fixed `0<eta<1/2`;
- triangular mean: fixed `eta<1`, with fixed `delta<1-eta`;
- repaired high-`k` endpoint asymptotics: fixed `eta>0`, and a nonempty high-`k` wedge is relevant in the Route059 geometry for `eta<1/2`;
- rough-composite zero: exact for any cutoff `alpha>=1`;
- combined Route059 architecture: fixed `0<eta<1/2`.

If simultaneous uniformity over eta is desired, it is safe on any compact interval

```text
eta_0 <= eta <= eta_1 < 1/2
```

with fixed `eta_0>0`; nothing checked here supports `eta_0=eta_0(N)->0`.

## 12. Artifact written

Wrote `outputs/G105/RESULT.md` with the final hostile verdict and detailed derivations.

Initial file-write SHA-256 reported by Local Shell:

```text
3df0c8175c3ecdb708166623766c3b6c49f6df163e7ba4e1df7657132099e7a0
```

Final independent `Get-FileHash -Algorithm SHA256` confirmed the same RESULT hash:

```text
3df0c8175c3ecdb708166623766c3b6c49f6df163e7ba4e1df7657132099e7a0
```

This SHA-256 is the completion reference/hash of record.
