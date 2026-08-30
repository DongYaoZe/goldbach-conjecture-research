# G409 TRACE

## Assignment

Task packet: `tasks/G409.md`.

Goal: integrate the exact H4 Route127 Type-II survivor after certified Route159 higher-pivotal-prime-power deletion and Route163 coprime complementary-modulus deletion; audit Route164/G398 as conditional scope; produce the smallest explicit residual map; preserve Goldbach OPEN.

Write scope: only `outputs/G409`.

Constraints honored: no Lean/lake, no push, no shared synthesis edits.

## Durable session

Fresh Local Shell logical session:

- session: `s_f2b044b100046d8559424351`
- run: `r_54ad8fd4d6c795ae93930a7f`
- Goal plan: `7b86db188bb144d195650b1f68625686`

Bound successfully with:

```powershell
$env:PYTHONPATH='src'; python -m lws child-bind-session goldbach-g409-260830 --session-id s_f2b044b100046d8559424351
```

## Sources read

Protocol/task:

- `00_RESEARCH_PROTOCOL.md`
- `tasks/G409.md`

Parent synthesis:

- Route127 — actual-modulus Type-I deletion
- Route144 — pivotal long rough-diagonal deletion
- Route159 — certified higher pivotal prime powers
- Route163 — certified coprime complementary modulus
- Route164 — candidate reduced complementary modulus
- Route165 — Wave9 obstruction map

Child evidence explicitly relevant to the integration:

- `outputs/G344/RESULT.md`
- `outputs/G374/RESULT.md`
- `outputs/G398/RESULT.md`

Primary source:

- Murty--Vatwani, *A remark on a conjecture of Chowla*, workspace PDF `literature/murty_vatwani_chowla.pdf`, SHA-256 `8c24673584e4bf71975467b39b33b48806a1dce410510a262d4b81d102e6257e`.
- Rendered and visually inspected journal pp.114--115 under `outputs/G409/sources/rendered/`.
- p.114 confirms all-residue Möbius PNT in AP for `q <= (log x)^A` with `x exp(-c sqrt(log x))` error and c independent of the particular q in that range.
- p.115 Proposition 3 confirms the all-residue maximal Möbius Bombieri--Vinogradov theorem through `x^(1/2)/(log x)^B`.

All source hashes are recorded in `SOURCE_MANIFEST.txt`.

## G408 status check

The assignment says to upgrade Route164 if G408 independently validates it during the run.

Two checks were made. At the final pre-freeze check:

- `goldbach-g408-260830` durable status: `open`
- task state: `QUEUED`
- logical session exists but no completed worker/result
- `outputs/G408/RESULT.md`: absent

Therefore G409 does not promote Route164 through G408.

## Exact normalization rederived/audited

For one raw pivotal tuple:

```math
q=p^e v h,
\qquad A=p^e h,
```

set

```math
g=(d,m),\quad d=gD,\quad m=gn.
```

Then `g|N` and

```math
Dk+A n v=N/g.
```

Remove forced gcds:

```math
c=(D,A),\quad D=cD_0,\quad A=cA_0,
```

with `c|N/g`, then

```math
r=(D_0,N/(gc)),\quad D_0=rE,
```

and exact solvability forces `r|v`. Write `v=rw`.

Next

```math
a=(g,A_0),\quad g=aG_0,
```

and

```math
s=(G_0,w),\quad w=su,\quad G=G_0/s.
```

Then

```math
v=rsu,
\qquad q=cA_0rsu,
```

and direct gcd calculation gives

```math
\boxed{d/(d,q)=GE}.
```

The reduced theorem-facing complementary modulus is

```math
\boxed{
E=
\frac{D/(D,A)}
{\gcd(D/(D,A),N/(g(D,A)))}.
}
```

The normalized collar variable u has length `X ~ V/(rs)` and lies in a reduced residue class modulo E.

In `(d,q)=1`, `a=c=r=s=1`, `E=D`, and the Route127 actual modulus is `gD=d`.

## Independent finite algebra checker

Created `outputs/G409/checker.py`, stdlib only.

It enumerates small exact solutions and checks:

- forced divisibilities `g|N`, `c|N/g`, `r|v`;
- normalized equation;
- reducedness modulo E;
- exact `d/(d,q)=GE`;
- `E=D` in the coprime sector;
- Route144 sector implies `(d,q)=1`, `D=E=1`, hence is contained in Route163.

Final output:

```text
normalized tuples checked 32291
short 11256 long 21035 coprime 15227 noncoprime 17064
normalization failures 0
Route144 tuples 6225 subset failures 0
PASS: G398/Route164 exact normalization and Route144 subset Route163 algebra verified
```

This is finite algebra evidence only.

## Disjoint certified map

Use the deletion order:

1. Route159: delete `e>=2, v<=R^(1-delta)` for chosen fixed delta. In particular all `e>=2` from `v<sqrt R`.
2. Route163: on the remainder delete `(d,q)=1`, `V>=V_{J,K}`, `D<=(log V)^K`.
3. Route144 is then an overlap only: `P^-(d)>R,d|m,V>=sqrt R` gives `(d,q)=1,D=1`, so it is already within Route163.

Certified literal short residual:

```math
e=1,
\quad p>\sqrt R,
\quad R/p<v<\sqrt R,
```

and either

- `(d,q)>1`, or
- `(d,q)=1` with `V<V_{J,K}` or `D>(log V)^K`.

Certified long residual:

- coprime requires `D>(log V)^K`;
- noncoprime remains uncut by Route163;
- `e>=2` remains only in `V>R^(1-delta)` for any chosen fixed delta;
- `e=1` remains otherwise.

## Conditional Route164 overlay

G409 audited G398's extension but did not treat it as an independent blind duplicate.

No fatal point found in:

- exact reduced E normalization;
- `d/(d,q)=GE`;
- interval nature of the Route127 gate after normalization;
- finite-prime deletion convolution for `(u,H)=1`;
- long/compressed normalized-length split;
- outer family restoration.

Specific family-count concern audited: pointwise `tau(A)` can be large, but the proof does not need `tau(A)<=L^C`. It stays inside the reciprocal A-family and

```math
\sum_{p<=R}(\log p)\sum_{e>=1}\sum_{P^+(h)<=R}
\frac{\tau(p^e h)}{p^e h}
\ll (\log R)^3.
```

Thus no hidden `N^{o(1)}` divisor loss was found there.

Conditional short residual if Route164 is promoted:

```math
e=1,
\quad p>\sqrt R,
\quad R/p<v<\sqrt R,
\quad V<V_{J,K}\ \text{or}\ E>(\log V)^K.
```

Conditional long residual:

- `E>(log V)^K` for all gcd layers;
- higher prime powers only in the Route159 top strip `V>R^(1-delta)`.

## Quantitative ledgers

Raw pivotal reciprocal family:

```math
\sum \frac{(\log p)|\mu(v)|}{p^e v h}
\ll(\log R)^3.
```

Divisor-weighted family:

```math
\sum \frac{(\log p)|\mu(v)|\tau(p^e v h)}{p^e v h}
\ll(\log R)^5.
```

Target-divisor reciprocal mass such as `sum_{g|N}1/g` is `O(loglog N)`; finitely many normalized target gcd layers cost `(loglog N)^O(1)` if reciprocal weights are preserved.

Small E/D range contributes at most `(log V)^K <= (log R)^K = (loglog N)^(3K)`.

Number of dyadic V blocks: `O(log R)=O((loglog N)^3)`.

G398 compressed tail for `rs>sqrt V`:

```math
\ll V^{-1/(2\log(2L))}(\log L)^{O(1)},
```

which beats arbitrary fixed powers of `L^-1` once `log V >= C(log L)^2`.

## New theorem targets identified

1. **Populated large-E:** extend exponential Möbius progression cancellation beyond polylogarithmic E, or obtain a compatible weighted large-E average with saving measured strongly enough in N.
2. **Sparse/compressed E>X:** no u-average remains; need joint cancellation in outer `(E,n,p,h,...)` variables.
3. **Ultra-short e=1 complete packet:** for a representation-stable coefficient `omega_U(q)`, prove

```math
\sum_q\omega_U(q)\sum_m\mu(m)\Lambda(N-qm)
\ll_J NL^{-J}.
```

Then exact `full - Type-I` would delete that ultra-short Type-II packet.

Guardrail: a large-E condition depends on d,m and is not stable under d,k completion, so `mu*log=Lambda` cannot be applied sectorwise to claim large-E cancellation.

## Main conclusion

The smallest useful H4 literal-short target is now an e=1 pivotal-prime core. Certified scope still contains the whole noncoprime layer; conditional Route164 would reduce it to only ultra-short V or large reduced E.

Goldbach OPEN.

## Terminal validation

Completed before durable completion:

- secret scan on `outputs/G409`: no findings;
- `python outputs/G409/checker.py`: PASS, 32,291 normalized tuples, zero normalization failures, zero Route144-subset failures;
- `git diff --check -- outputs/G409`: clean;
- scoped `git status --short -- outputs/G409`: only the untracked G409 output tree;
- all project writes made by this child are under `outputs/G409`;
- no Lean/lake command was run;
- no push was run.

`RESULT.md` was then set read-only and frozen.

Final SHA-256:

`b9c056dafb5f4c380014795a66747ace7be9c6ac3d4808968167bfc396d6de2d`

Post-freeze rehash matched exactly and `IsReadOnly=True`. `RESULT.md` is not edited after this point.

Durable completion succeeded with:

```powershell
$env:PYTHONPATH='src'; python -m lws child-complete goldbach-g409-260830 --completion-ref 'outputs/G409/RESULT.md sha256=b9c056dafb5f4c380014795a66747ace7be9c6ac3d4808968167bfc396d6de2d' --json
```

LWS returned:

- `durable_task_status`: `completed`
- `legacy_task_state`: `COMPLETED`
- `protocol_revision`: `1`
- completion ref exactly matching the frozen RESULT hash/path.
