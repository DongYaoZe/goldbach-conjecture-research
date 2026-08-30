# G236 TRACE — constructive beta-sieve/Möbius-BV attack

Date: 2026-08-30  
Durable child: `goldbach-g236-260830`  
Logical session: `s_95bdc288023cf6766c445255`  
Active run: `r_520cdb7ccc0ff78d6092aca2`  
Goal plan: `e2554b1313634e70983132f510f19bef`

## T00 — protocol, durable session, binding, isolation

Started a **new** Local Shell MCP durable logical session and a Goal-mode plan before substantive work.

Bound the child from

`D:\Documents\tools\localshell-web-supervisor`

with the required command

```text
$env:PYTHONPATH='src'; python -m lws child-bind-session goldbach-g236-260830 --session-id s_95bdc288023cf6766c445255
```

which returned

```text
goldbach-g236-260830 session=s_95bdc288023cf6766c445255
```

All persistent Goldbach-workspace writes are restricted to `outputs/G236/`.  No Lean/lake command was run.  No push or destructive git operation was used.

Read `00_RESEARCH_PROTOCOL.md` and `tasks/G236.md` in full before analysis.

Task target: attack Route109's fixed-`N` signed nonboundary correlation by a genuine roughness sieve + Möbius-BV argument, especially the two Route108 nonzero classes; prove `o(N/log N)` on a nontrivial sector if possible, otherwise locate the exact parity/dispersion obstruction.

## T01 — mandated project sources

Read in full:

- `synthesis/PARENT_ROUTE_082_subpower_rough_Mobius_Davenport_candidate.md`
  - SHA-256 `2217BAAD4F125E9146A816C48CDA363E046691EBB2468A26F8A2936F4EE235E6`
- `synthesis/PARENT_ROUTE_100_low_boundary_union_physical_parity_candidate.md`
  - SHA-256 `91C0448B3447AA8A3D3CB367A470A5A2F592809C5DB8C93FB8FCA1339DC6BE87`
- `synthesis/PARENT_ROUTE_108_negative_support_forced_to_boundary.md`
  - SHA-256 `22B099742A7C088B954EBD118BE9D9ADCC34EC0B924B17411490EC03531F18F7`
- `synthesis/PARENT_ROUTE_109_nonboundary_Mobius_selector.md`
  - SHA-256 `0E4FCADDD895ED0D49B4C2DF9FF66E07E4DE72F95A8354E16D7E677543149FE5`
- `outputs/G153/RESULT.md` + TRACE
  - RESULT SHA-256 `3406D9A798AF48C243791806597DF4896F5F37B9DC4621980F4269E60C51EEAD`
- `outputs/G219/RESULT.md` + TRACE
  - RESULT SHA-256 `E3013B29FA2E0FE2D7855051DB71C64854DED5D812760A9EFFE3DF7F88A9D198`
- `outputs/G227/RESULT.md` + TRACE
  - RESULT SHA-256 `0FCA9CC76547140DCFFDF2B13C3FEEA0F2BA623DAC5B511A3521CE7DA7A50A98`
- `outputs/G228/RESULT.md` + TRACE
  - RESULT SHA-256 `20FD7B15670D2FB62246E5874516B564AD26130A2CDA8F8C9E785DA2719DCB96`

Also read supplementary `G234` and `G235` results to avoid accidentally rediscovering a completed-face identity as a new estimate.  Their relevant warning is that full short-divisor completion returns the Route107 scalar; a new result must act before the missing prime face is recombined.

## T02 — exact structural inputs independently checked

Retained only the following exact facts.

1. Route109:
   `nu_R=b_R*a_R`, with `b_R(s)=mu(s)1_{s<=R}` and `a_R(u)=mu(u)1_{P^-(u)>R}`.
2. Route082/G153:
   `a_R=h_R*mu`, `h_R(h)=1_{P^+(h)<=R}`.
3. Therefore
   `nu_R(n)=sum_{s h m=n, s<=R, h R-smooth} mu(s)mu(m)` exactly.
4. Route108, on `s_R(x)<=R`:
   - `x` R-rough: `Q_R(x)=Lambda(x)-log x`;
   - exactly one distinct small prime `ell`, `x=ell^e u`, `u>1` R-rough: `Q_R(x)=-log ell`;
   - at least two distinct small primes: `Q_R(x)=0`.

The proof below attacks only the first two nonzero classes and never projects `nu_R` to a positive-parity subset.

## T03 — primary Möbius-BV source

Read cached primary PDF

`literature/murty_vatwani_chowla.pdf`

SHA-256 `8C24673584E4BF71975467B39B33B48806A1DCE410510A262D4B81D102E6257E`.

Directly extracted journal p.115 / PDF p.5.  Proposition 3 states the Siebert--Wolke Bombieri--Vinogradov analogue for Möbius:

for every fixed `A>0`, some `B(A)>0` gives a sum over `q<=x^(1/2)/(log x)^B` of

`max_{a mod q} max_{y<=x} |sum_{n<=y,n=a mod q} mu(n)|`

bounded by `x/(log x)^A`.

Hostile points checked:

- all residue classes, not only reduced residues;
- maximal endpoint present;
- root modulus level with logarithmic loss;
- no hidden extra modulus sum is allowed after applying the theorem.

## T04 — primary sieve sources

Read cached

`outputs/G128/matomaki_zuniga_2405.19063.txt`

SHA-256 `17A05CCB05624C8E81461C5A172CF12F3616C35C2C692EF7F54DD6C8A13CC407`, especially lines 230--300.

It states the dimension-one linear-sieve functions and Lemma 2.5.  In particular `f(s)=0` for `s<=2`; this is the ordinary parity endpoint.

Read cached Grimmelt--Teräväinen source

`outputs/G155/sources/gt2026/main.tex`

SHA-256 `0571022706107A8FAD40FF890E9B6F9315FB17530FB522F07EB7523157684C81`.

Key regions independently read:

- sieve definitions around lines 340--390;
- beta-sieve Fundamental-Lemma lemma around lines 1552 onward.

The source defines normalized beta upper/lower sieves with coefficients `lambda^±(d)=mu(d)1_{d in D^±}` and pointwise sandwich around the normalized rough indicator.  Its Fundamental-Lemma lemma bounds the pointwise defect by

`V(P)^(-1) tau(n)^2 sum_{r>(s-beta-1)/2} 4^{-r} 1_{(n,P_r)=1}`,

where `s=log D/log P`.  Dropping the last indicator and undoing the normalization gives an unnormalized divisor-sum approximant `W_D` with bounded coefficients and

`|W_D(n)-1_{P^-(n)>P}| << tau(n)^2 exp(-c logD/logP)`.

This is stronger than needed here because `logD/logR` tends to infinity like `L/ell^3`.

Important interpretation: the signed-correlation use is **not** a lower-bound sieve argument.  The sieve is used only to replace the rough indicator with an absolutely close divisor sum; the Möbius sign remains in the main term.

## T05 — partner smooth-factor truncation

Set

`H=N^(1/8)`.

Define `a_{R,H}` by restricting the smooth divisor `h` in `a_R=h_R*mu` to `h<=H`, and `nu_{R,H}=b_R*a_{R,H}`.

Direct L1 estimate:

`sum_{v<=X}|a_R(v)-a_{R,H}(v)|`
`<= X sum_{h>H, P^+(h)<=R} 1/h`.

Applied the same Rankin inequality independently audited in G153:

`sum_{h>H,smooth}1/h << logR exp(-c logH/logR)`.

Since `logH=L/8`, `logR=ell^3`, the tail is `exp(-cL/ell^3)` up to poly-ell factors.  Convolving with `b_R` costs only `sum_{s<=R}1/s<<logR`, so

`||nu_R-nu_{R,H}||_1 << N(logR)^2 exp(-cL/ell^3)`.

Also `|nu_{R,H}(n)|<=tau(n)^2` by counting the `(s,h)` divisor pairs.

This truncation is done **before** applying the beta approximation, so the truncation error is measured against the original bounded rough indicator.

## T06 — beta approximation with a signed truncated partner

Potential issue noticed and repaired: after truncation, `nu_{R,H}` need not be bounded by 1.  Therefore an `L1` roughness error times `sup|nu_{R,H}|` would be illegal.

Instead use the source's pointwise beta error

`|W_D(u)-rho_R(u)| << tau(u)^2 exp(-c logD/logR)`

and `|nu_{R,H}(n)|<=tau(n)^2`.  For each affine reflection `n=N-qu`, Cauchy and the standard fourth divisor moment imply

`sum_u tau(u)^2 tau(N-qu)^2 << N polylog(N)`

(cruder than the true `N/q` scale, but sufficient because the beta defect is exponentially small in `L/ell^3`).

Thus the beta replacement remains arbitrary-log small even after summing the subpower family of prime powers.  No sign assumption is made.

## T07 — scale choice and BV corridor

Set

`Q=N^(1/16)`

and, after choosing the requested Murty--Vatwani saving and its `B`, take

`D=N^(3/8)/(sqrt(R) L^{B_*})`

with fixed spare logarithms/constants.

For `s<=R`, `h<=H=N^(1/8)`, define `X=N/(sh)`.  Then

`sqrt(X)>=N^(7/16)/sqrt(R)`

and

`QD<=N^(7/16)/(sqrt(R)L^{B_*})`.

Therefore every modulus `<=QD` lies in the source theorem's allowed range for every `(s,h)`.

Meanwhile

`logD/logR=(3/8+o(1))L/ell^3 -> infinity`,

so the beta-sieve approximation has overwhelming depth.  This explicitly shows that the classical `f(2)=0` parity endpoint is not where G236 fails.

## T08 — one-small-prime class, large q tail

For `x=q u`, `q=ell^e`, `ell<=R`, `u>1` R-rough, Route108 gives `Q_R(x)=-log ell`.

For `q>Q`, used only `|nu_R|<=1` and `u<=N/q`:

`tail <= N sum_{ell<=R} logell sum_{e:ell^e>Q} ell^{-e}`.

Each geometric tail is `<<1/Q`; even the crude `sum_{ell<=R}logell<<RlogR` gives

`tail << NRlogR/Q=N^(15/16+o(1))`,

hence `O_A(N/L^A)` for every fixed A.

## T09 — one-small-prime class, exact small-q expansion

After the `nu_H` truncation and beta replacement, the main term is exactly

`sum_{q=ell^e<=Q} logell sum_{s<=R}mu(s) sum_{h<=H,smooth} sum_{d<=O(D)}lambda_d`
`    sum_{q d k+s h m=N} mu(m)`

(up to the global minus sign from `Q_R=-logell`).

The forbidden `u=1` endpoint contributes only `N^{o(1)}` and is removed explicitly; Route108's coefficient is zero there.

For fixed variables set `t=sh`, `g=(qd,t)`.  If `g∤N`, no solution.  Otherwise

`A=qd/g`, `B=t/g`, `C=N/g`, `(A,B)=1`,

and `m` occupies one residue class modulo `A`, with endpoint `<=N/t`.

The class can be nonprimitive.  Murty--Vatwani is legal because it maximizes over all residues.

## T10 — crucial modulus grouping and multiplicity bound

Applying Möbius-BV separately for every `(q,d)` would introduce an illicit subpower cardinality.  Instead group pairs giving the same actual modulus

`A=qd/(qd,t)`.

For fixed `A,t`, define grouped coefficient

`c_A(t)=sum_{q,d: qd/(qd,t)=A} log(base(q)) lambda_d`.

Derived

`|c_A(t)| << L tau(t)`.

Proof: set `g0=(qd,t)`, so `g0|t` and `z=A g0=qd`.  For fixed `z`, a decomposition into a prime power `p^e` and squarefree `d` has at most two exponent choices per base prime `p|z`; total log weight is `<=2 log z<<L`.  Sum over at most `tau(t)` choices of `g0`.

Thus one single BV modulus sum controls all `(q,d)` simultaneously.

## T11 — reciprocal aggregation

After BV, fixed `(s,h)` costs

`<< L tau(sh) * [N/(sh L^C)]`.

Use `tau(sh)<=tau(s)tau(h)` and Euler products:

`sum_{s<=R}|mu(s)|tau(s)/s <= prod_{p<=R}(1+2/p) <<(logR)^2`,

`sum_{P^+(h)<=R}tau(h)/h = prod_{p<=R}(1-1/p)^(-2) <<(logR)^2`.

Hence the whole class is

`<<N (logR)^4/L^{C-1}`,

with all approximation/tail terms still smaller.  Spare powers prove `O_A(N/L^A)` for every fixed A.

This is the main positive G236 result.

## T12 — R-rough class: control the logarithmic completion

Defined

`J_R(N)=sum_{x+y=N}rho_R(x) logx nu_R(y)`.

The same partner truncation and beta replacement reduce to

`sum_{s,h,d}mu(s)lambda_d sum_{d k+s h m=N}mu(m) log(dk)`.

For fixed `s,h,d`, actual modulus is `A=d/(d,sh)`.  Abel summation in the Möbius progression costs `O(L)` because the physical weight `log(N-shm)` has total variation `O(L)` down to its endpoint.

For fixed `A,t=sh`, the number of `d` with `d/(d,t)=A` is at most `tau(t)` (`d=A g0`, `g0|t`).  The same BV and reciprocal Euler products therefore prove

`J_R(N)<<_A N/L^A`.

No one-variable Davenport input is used.

## T13 — exact surviving prime face

For the R-rough Route108 class,

`C0=sum rho_R(x)(Lambda(x)-logx)nu_R(N-x)`.

T12 removes the log term, so

`C0=sum rho_R Lambda * nu_R + O_A(N/L^A)`.

Since Lambda is supported on prime powers, `rho_R Lambda` differs from full Lambda only for prime powers whose base is `<=R`.  Their total von-Mangoldt mass is `O(RL)=N^{o(1)}`.  Therefore

`C0=(Lambda oplus nu_R)(N)+O_A(N/L^A)`.

Proper prime powers have total contribution `O(N^(1/2)L^2)=o(N/L)`, so the obstruction is equivalently the genuine-prime correlation

`sum_{p<N} logp nu_R(N-p)`.

This is the exact G228-style missing face: completing the rough class to the tractable logarithmic packet leaves the `k=1` von-Mangoldt term.

## T14 — minimal missing theorem

Expanding the truncated partner in the missing face gives terms

`sum_m mu(m)Lambda(N-qm)`, `q=sh<=RH=N^(1/8+o(1))`.

Neither theorem checked here applies:

- Möbius-BV allows an unweighted residue restriction on `m`, not a prime quotient `N-qm`;
- prime BV allows a prime progression, not a Möbius quotient weight.

A sufficient reusable theorem would be, with arbitrary fixed log saving,

`sum_m mu(m)Lambda(N-qm) << N/(q L^A)`

for this subpower/polynomial `q` family, or an averaged divisor-weighted version.  Reciprocal aggregation over `s,h` would then cost only `(logR)^2`.

The literally minimal theorem is `(Lambda oplus nu_R)(N)=o(N/L)`.

## T15 — finite diagnostic

Ran an independent in-memory Python check through Local Shell MCP.  It used arbitrary bounded squarefree small-prime divisor coefficients (not a theorem-dependent beta construction) and compared:

1. the direct weighted class-II correlation with `nu_{R,H}`;
2. the fully expanded `(q,s,h,d,k,m)` sum;
3. the sum regrouped by the actual modulus/residue/endpoint after dividing `gcd(qd,sh)`.

For sample `N=20,25,...,60`, all three were exactly equal.

Output:

```text
G236 finite expansion diagnostic: PASS
```

This is corroboration only; the proof is the algebra and source theorem interface above.

## T16 — interpretation of parity

The ordinary beta-sieve parity obstruction is **not** what blocks the one-small-prime class.  The sieve depth here is `~L/ell^3`, far beyond 2, and upper/lower beta weights are absolutely close to the rough indicator.  That absolute approximation is compatible with a signed partner.

The parity-sensitive difficulty survives instead as the explicit prime face in T13.  Once the first class is completed enough for Möbius-BV to act, the omitted `k=1` term is a fixed-target reflected prime--Möbius/selector correlation.  This localizes the obstruction much more precisely than “sieve parity” alone.

## T17 — files written before final freeze

Task-owned persistent files:

- `outputs/G236/RESULT.md`
- `outputs/G236/TRACE.md`

No shared synthesis, source, task, or predecessor output was modified.

Final RESULT hash, scoped checks, LWS durable completion reference, and Goal/session closure are appended below after `RESULT.md` is frozen.

## T18 — frozen hash and verification

Frozen `RESULT.md` SHA-256:

```text
F40C0CB053D23F5C98220D06E64B41283381DA8FA7B7DC663C48BF454C75CD99
```

Final artifact validation passed:

```text
G236 artifact validation: PASS; files= ['RESULT.md', 'TRACE.md']
```

`secret_scan` on `outputs/G236/*`: no findings.

Scoped `git status --short -- outputs/G236` showed only the task-owned untracked directory.  The only whitespace scan hits were the intentional two-space Markdown hard breaks in the header metadata lines.

## T19 — stale pre-send spawn recovery and durable completion

The first `child-complete` call was correctly rejected because an old LWS child-spawn record `spawn_3bc90298ece04c17` was still `WINDOW_BOUND`.  Its durable record had no `conversation_url` and no `worker_id`; read-only `child-spawn-reconcile` moved it to `RECONCILE_REQUIRED` because exact URL observation remained ambiguous.

No prompt replay was attempted.  Because the attempt had been durably pre-send (`WINDOW_BOUND`, never `PROMPT_SUBMITTED`), recovery used only LWS's own typed state transitions and its exact HWND/PID/expected-URL owned-project closer.  The closer returned:

```text
exact child window already absent
```

with no possible external side effect, so the stale pre-send spawn was terminalized `FAILED`.  This was cleanup of an absent LWS-owned pre-send page, not evidence of prompt delivery.

The same frozen RESULT hash was then accepted by LWS:

```text
child_task_id: goldbach-g236-260830
durable_task_status: completed
completion_ref: sha256:F40C0CB053D23F5C98220D06E64B41283381DA8FA7B7DC663C48BF454C75CD99
legacy_task_state: COMPLETED
```

`RESULT.md` was not modified after hashing.
