# G718 TRACE — strict-blind/source audit of M2 composite-state collapse

Date: 2026-09-01 (+08:00)  
Durable child: `goldbach-g718-260831`  
Logical session: `s_17024a9373fafd362830ce71`  
Write scope: `outputs/G718/` only

## T00 — protocol, task, durable session

Read first:

- `00_RESEARCH_PROTOCOL.md`, SHA-256 `67fac6d6ac80dd8ba8158a0b240474d182701bcbe4b7fbc4e40ee5d4687e7ad3`;
- `tasks/G718.md`, SHA-256 `9f6615b7fa32750373b0caae8de708331055df8bb7abd01895c03bc27dd3083f`.

Started a fresh Local Shell logical session in Goal mode and bound

`goldbach-g718-260831 session=s_17024a9373fafd362830ce71`.

Hard constraints retained:

- fixed adversarial even target `N`; no target averaging;
- preserve physical Möbius/kappa/root-number signs and one-count structure;
- strict blind before PROVISIONAL against `outputs/G696`, `outputs/G712`, and Route365;
- unfinished sibling output may be planning evidence only after blind freeze;
- no Lean/lake; no push;
- all writes confined to `outputs/G718/`.

## T01 — blind source fence

Before freezing the provisional, read only pre-G696/G712 hostile-certified ancestry and older independent benchmark material. Controlling files included:

- Route194, SHA `e7565d430c0b32ffcaec57a0212ba554d604c8e875ac080107af9b6567b54a58`;
- Route206, SHA `3c015cc956e009b8cb7852cc600ff182b1cf0b99812c08384e75121709f40fc1`;
- Route249, SHA `11564b68aa26e732550cb61da477218d66d9da610653be02f657848afc59e099`;
- G490 RESULT, SHA `dfc0676b6cab2534877ea67aac7798892b560c020e7d64a7a16017928396917d`;
- G491 RESULT, SHA `9cbec6c9b849400b344666cbee62516d2bc7d70f36d5f816c28bc869e61a8a8e`;
- G571 RESULT, SHA `b559886fcb9b9b5b479f0961633e08ca2e9b5ab56bdc440225fb666b1ad69624`;
- G679 RESULT, SHA `db61c69482a754fbf5b57434be75a56b50973a11f6d571d60d8ab848e7ef20d3`.

The G696/G712 task packets themselves were read only to understand the requested comparison target; their output contents were not read before freeze.

The decisive inherited fact is that Route206/G490/G491 retains the exact inducing-lift mask

\[
(h,s)=1,
\]

and G491 explicitly classifies it as essential. The exact lift coefficient after conductor decomposition is `chi*(s)/phi(s)`; there is no surviving old lift Möbius sign.

## T02 — independent mask-aware Poisson derivation

On the clean squarefree conductor/projector state write

\[
q=sr,\qquad r=vd,\qquad (s,r)=1,
\]

with `v|r` the primitive Gauss-projector divisor, `d=r/v`, and `u=p_1p_2`.

The literal h-sum is

\[
\sum_{(h,s)=1}W(h/H)e_d(Ah),
\qquad A\equiv N\overline{suv}\pmod d.
\]

Because the coprimality mask is present, the periodicity is `ds`, not merely `d`. Exact CRT Fourier transform gives

\[
\sum_{x\bmod ds,(x,s)=1}e_d(Ax)e_{ds}(-kx)
=d\,1_{k\equiv As\ (d)}c_s(k).
\]

Since `A s == N overline{uv} (mod d)`, the dual congruence is

\[
k\equiv N\overline{uv}\pmod d,
\qquad d\mid N-vku.
\]

The Poisson factor is

\[
(H/s)c_s(k)\widehat W(Hk/(ds)).
\]

Define

\[
j=vk.
\]

Then, because `q=svd`,

\[
Hk/(ds)=Hj/q,
\]

so `j~Q/H` remains the common physical scale but the lift `s` is not multiplied into `j`.

This is the first central blind finding:

\[
\boxed{j=vk\text{ on the clean lift/conductor state, not }svk.}
\]

For the corrected Route249/G571 descendants the same mechanism leaves the inherited no-lift common variable `j=amk`; the inducing lift enters as a Ramanujan/gcd state.

## T03 — all gcd states at fixed physical `(q,j)`

Set

\[
G=(q,j),\qquad R_0=q/G.
\]

For squarefree `q`, every exact clean lift/projector state is uniquely parameterized by

\[
v\mid G,\qquad w\mid R_0
\]

through

\[
s=(G/v)w,\qquad d=R_0/w,\qquad r=vd,\qquad k=j/v.
\]

The lift gcd is

\[
(s,k)=G/v,
\]

and the passive lift cofactor is

\[
w=s/(s,k).
\]

Therefore

\[
q/(q,j)=R_0=wd,
\]

while the actual divisibility incidence is only

\[
d\mid N-ju.
\]

Thus the physical reduced modulus and the true incidence modulus differ by the passive lift factor `w`.

For squarefree `s`, exact Ramanujan algebra gives

\[
c_s(k)=\mu(w)\phi(G/v),
\qquad
c_s(k)/\phi(s)=\mu(w)/\phi(w).
\]

After factoring out the common Poisson amplitude `H`, the exact state weight is

\[
\omega_{v,w}
=\frac{\mu(r)c_s(k)}{s\phi(s)\phi(v)}
=\frac{\mu(R_0)}G\frac{\mu(v)v}{w\phi(v)\phi(w)}.
\]

No old lift Möbius sign is reintroduced: `mu(w)` is a new Ramanujan-state sign produced by the exact mask.

## T04 — exact principal baseline and centering

The true multiplicative detection modulus is `d=R_0/w`, not `q/(q,j)=wd`. On the unit support the exact principal density is

\[
1/\phi(d).
\]

Hence the literal centered projector is

\[
\Pi_d^\circ(N;j,u)=1_{d\mid N-ju}-1/\phi(d),
\]

and the exact centered state contribution is

\[
\omega_{v,w}\Pi_d^\circ(N;j,u).
\]

This is the independent answer to the task's requested “principal baseline + centered divisor projector.”

## T05 — blind provisional freeze

Before opening G696/G712/Route365, wrote `outputs/G718/PROVISIONAL.md` and made it read-only.

Frozen SHA-256:

`587034ba84aaa5c72ccd6aaacdda390e3602a19d551f87e55f8827e16e738c6a`.

`PROVISIONAL.sha256` records the same hash.

Only after this fence was the comparison phase started.

## T06 — post-freeze evidence classification

Validated comparison artifacts:

- frozen G712 RESULT SHA `8298700637e4c7f304dfab5b03a73ecb580f293074c209b90b190b281dd58dca`; its sidecar matches and RESULT is read-only;
- Route365 read-time SHA `a13699640281876b5007f1b7dc4e3709bb004f24d61100e559fd782012f3c75c`; writable candidate synthesis;
- G696 read-time SHA `a5d822b476709932cdcc3124f8b50b38bed3b67ed347f8c34589a9c82d3fc814`; RESULT/TRACE writable and no `RESULT.sha256` at comparison time.

A later continuation-stage recheck on 2026-09-01 found G696 unchanged: RESULT/TRACE still writable, same RESULT hash, still no sidecar. Therefore G696-only statements remain provisional planning evidence under the G718 task rule.

## T07 — comparison defect: both G696 and G712 dropped `(h,s)=1` in h-Poisson

G696/G712 write the clean h-Poisson congruence as

\[
d\mid N-svku
\]

and define

\[
j=svk.
\]

Their derivations do not retain the exact `(h,s)=1` mask while performing Poisson, despite the fact that G696 explicitly cites G478/G490 as input. No compensating Ramanujan factor is present in their formulas.

Exact masked Fourier algebra from T02 instead gives

\[
d\mid N-vku,
\qquad j=vk,
\qquad (H/s)c_s(k).
\]

Thus G696/G712 keep only the special `w=1` geometry and also mis-normalize even that state by omitting the mask density.

## T08 — exact counterexample to frozen G712 / Route365 collapse

G712's new Theorem 4.1 relies on its fixed-`(q,j)` states being indexed by `s|G` with a common denominator, and claims exact cancellation whenever `G>1` and `q/G` is composite.

Take

\[
q=105=3\cdot5\cdot7,\qquad j=3.
\]

Then `G=3`, `R0=35`. Two legal fixed-small-lift states with composite true primitive conductor and `w=1` are:

- `(s,r,v,d,k)=(1,105,3,35,1)`, weight `-1/2`;
- `(s,r,v,d,k)=(3,35,1,35,3)`, weight `+1/3` because `c_3(3)=2`.

Their sum is

\[
-1/2+1/3=-1/6\ne0,
\]

while G712/Route365 predicts zero.

The construction persists for arbitrarily large `q=3p_1p_2`, taking a legal top-frequency `j` divisible by `3` and coprime to `p_1p_2`. The lift `s=3` is fixed, hence never belongs to Route206's large-lift tail.

Therefore the central G712/Route365 exact cancellation is refuted, not merely unsupported.

## T09 — corrected state reassembly

At fixed `(q,j)` and fixed `w|R0`, put `d=R0/w`. Reassembling the `v|G` states whose primitive conductor `r=vd` is composite gives the exact inner coefficient

\[
S_G(d)=\sum_{v|G,\,vd\,composite}\frac{\mu(v)v}{\phi(v)}.
\]

With

\[
F(G)=\sum_{v|G}\frac{\mu(v)v}{\phi(v)}=\mu(G)/\phi(G),
\]

one gets

\[
S_G(d)=
\begin{cases}
F(G),&d\text{ composite},\\
F(G)-1,&d\text{ prime},\\
F(G)-1+\sum_{p|G}p/(p-1),&d=1.
\end{cases}
\]

In particular, for composite incidence modulus

\[
S_G(d)=\mu(G)/\phi(G)\ne0.
\]

So the corrected composite family does not collapse to only gcd-one physical composites plus a prime boundary. Nontrivial-gcd composite incidence moduli remain with explicit Ramanujan/inverse-totient weights.

The literal lift truncation `s<=Y=L^B` imposes `(G/v)w<=Y`; Route206 allows extension to the full state selector only after paying its certified arbitrary-log tail, never pointwise for free.

## T10 — impact on G696 and remaining theorem

The exact conductor decomposition and `s=1` prime-conductor specialization remain useful. G679's prime `N/log N` boundary is unaffected because `(h,1)=1` is vacuous.

However G696's statewise baseline `mu(r)/phi(q)` is derived from the incorrect `j=svk`, `q/(q,j)=d` packet. On the literal corrected state the baseline is

\[
\omega_{v,w}/\phi(d).
\]

G696's Mertens lemma itself is not refuted, but its claimed attachment to the full fixed-small-lift principal baseline is not established. Because G696 remained unfinished at the comparison and continuation checks, this is recorded as provisional/non-attached rather than as a hostile-certified theorem.

The analytic wall therefore remains: obtain an extra fixed negative logarithm in the signed centered mask-aware family before positivity, uniformly through the legal lift and Route249/G571 descendants. No such theorem is proved by G718.

M2 remains OPEN. Binary Goldbach remains OPEN.

## T11 — exact diagnostic checker

Created `outputs/G718/CHECKER.py`. The first diagnostic version was too broad for the 30-second shell limit; it was reduced to a representative exact finite sample without changing the identities under test.

Final preserved output in `checker.txt`:

```text
crt_fourier_cases 66 PASS
fixed_qj_state_cases 23138 PASS
G712_counterexample_weights [Fraction(-1, 2), Fraction(1, 3)] sum -1/6
G712_claimed_composite_interior_sum 0
G712_composite_cancellation REFUTED
v_reassembly_formula PASS
centered_true_incidence_modulus PASS
G718 EXACT DIAGNOSTICS PASS
finite checks are diagnostic only
```

The checker is diagnostic only; the infinite Fourier identity, state bijection, reassembly formula, and counterexample family are proved algebraically in RESULT.

## T12 — continuation-stage text integrity repair

The initial RESULT draft contained two form-feed control characters generated by a TeX escaping mistake in two instances of `\frac`. Before freeze they were replaced by literal `\frac`. A byte-level scan then found zero non-whitespace control bytes. No mathematical statement changed.

After the repair the exact checker was rerun and still passed.

Pre-freeze corrected RESULT SHA-256 at this checkpoint:

`56c500ef238421da614bbec9b87ca2ec7d64a234fab2dffc4d6e2f09a53df485`.

## T13 — finalization

Final checks and freeze completed successfully.

Before freeze:

- `git diff --check -- outputs/G718` returned clean (`exit=0`);
- `git status --short -- outputs/G718` showed only the owned untracked directory `?? outputs/G718/`;
- byte-level scans found zero non-whitespace control bytes in RESULT and TRACE;
- Local Shell secret scan over `outputs/G718/**` returned no findings;
- exact checker remained `G718 EXACT DIAGNOSTICS PASS`.

`RESULT.md` was then frozen read-only and `RESULT.sha256` written from the frozen bytes.

Final frozen RESULT SHA-256:

`56c500ef238421da614bbec9b87ca2ec7d64a234fab2dffc4d6e2f09a53df485`.

Frozen blind PROVISIONAL SHA-256 remains:

`587034ba84aaa5c72ccd6aaacdda390e3602a19d551f87e55f8827e16e738c6a`.

Durable completion command returned:

- `child_task_id = goldbach-g718-260831`;
- `durable_task_status = completed`;
- `completion_ref = sha256:56c500ef238421da614bbec9b87ca2ec7d64a234fab2dffc4d6e2f09a53df485`;
- `generation = 0`;
- `protocol_revision = 1`;
- `legacy_task_state = COMPLETED`.

No Lean/lake. No push. Goldbach remains OPEN.
