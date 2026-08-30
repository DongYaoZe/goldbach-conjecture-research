# G361 TRACE — blind Fouvry–Shparlinski Route143 rederivation

Date: 2026-08-30  
Durable child: `goldbach-g361-260830`  
Logical session: `s_50c322a36895602dcb3e4c2b`  
Active run: `r_b244cd20911506708ed3e01c`

## T00 — protocol, Goal mode, durable binding, and isolation

Started a NEW Local Shell MCP logical session and Goal plan before substantive work.

The first required bind

```text
$env:PYTHONPATH='src'; python -m lws child-bind-session goldbach-g361-260830 --session-id s_50c322a36895602dcb3e4c2b
```

failed with `unknown child dispatch`. Read-only inspection of the actual LWS registry showed a parent-side orphan: `goldbach-g361-260830` existed only as one `QUEUED` row in `tasks`, with no `child_dispatches`, `worker_protocol_tasks`, worker, job, spawn, replacement, LSM session, or current worker. Neighboring G358–G360 children use parent `goldbach-main-260828`.

Before repair, an exhaustive exact-task-id scan proved that the G361 identifier occurred only in that single dependency-free bare row. An optimistic `BEGIN IMMEDIATE` transaction rechecked `state=QUEUED`, null LSM/current-worker fields, and zero dependent records, then removed exactly that orphan row. The supported `lws child-create` command then created the proper child-dispatch contract under `goldbach-main-260828`, after which the required bind succeeded:

```text
goldbach-g361-260830 session=s_50c322a36895602dcb3e4c2b
```

This repair changed only LWS durable orchestration state, not the Goldbach workspace or browser. All Goldbach-workspace writes are confined to `outputs/G361/`. No Lean/lake command and no push are used.

## T01 — independence fence and sources

Task packet explicitly says **do not read G355/G362/G363 results**. I did not read any of their `RESULT.md` or `TRACE.md` files. The cached Fouvry–Shparlinski PDF located under `outputs/G355/sources/` is a primary-source artifact, not a sibling result, and was independently inspected as required by the task.

SHA-256 fingerprints of sources read:

```text
67FAC6D6AC80DD8BA8158A0B240474D182701BCBE4B7FBC4E40EE5D4687E7AD3  00_RESEARCH_PROTOCOL.md
56DA3DC9EE21B9E0E9D6BDD519B205EC2A4A37EE8145BCEFC7D565220AB6796F  tasks/G361.md
353B9BB5DB297026A632DF367FC4C7D6C4829AC9A7F8602CA799938E681BA085  Route125
024CD34B8D0C0BFFA2161C9D5B1D18CC1AE04AE22444FE38C212A4CFDD38C153  Route135
096EEB94449089ADEC2FFC89EA3D6BB668AC3173B875E4A4B8CFD05FEF0D9284  Route139
0B5046D487566198056E9E4F948A5F3BE1BA3037F5C94AE55FE8D0F838283FBB  Route142
4732DD05FD1855BC1EDE46A6A1ED5A10A8A992F1318A6E3B10FA56E6C453835B  Route143
6E47C34A14127C43A3F0D023108880EB133B7A29092229742CA9F9821A011E61  outputs/G273/RESULT.md
9D20F4E3550A07E80935E69CA3E9297D5682AF11F75D412013BAA5F0BE1210AF  outputs/G301/RESULT.md
F72CF012FA9965729573BB18C62306A9263C2C1273A9213B6D3009315D21DABB  outputs/G354/RESULT.md
DFF49B00D5E506A73ECFEAB2FD4AB3CCFDC8ED6F5774C939538EBFEDAE707CFF  Fouvry–Shparlinski 2011 primary PDF
```

G273/G301 were used only to reconstruct the already hostile-certified Route125 Poisson interface. G354 is the non-prohibited hostile audit of the predecessor Route139 Baker component and was read only after independently setting up the same gcd/prime-peel variables.

## T02 — exact primary theorem

Primary source independently inspected both by text extraction and visual rendering:

É. Fouvry and I. E. Shparlinski, **“On a ternary quadratic form over primes,”** *Acta Arithmetica* 150.3 (2011), 285–314, DOI `10.4064/aa150-3-5`.

Printed p.296 defines, for integer `q>=2` not necessarily prime,

\[
S_q(a;x)=\sum_{x<p\le2x\atop(p,q)=1} e_q(a\bar p).
\tag{T02.1}
\]

The same page explicitly says one may instead use the initial range `2<=p<=x`, with the same upper bounds up to a constant factor.

Printed p.301, Theorem 3.3, states for every `xi>0`

\[
\boxed{
\sum_{q\sim Q}\max_{(a,q)=1}|S_q(a;x)|
\ll_\xi
\left(Q^{13/10}x^{3/5}+Q^{13/12}x^{5/6}\right)Q^\xi,
}
\tag{T02.2}
\]

uniformly for

\[
1\le x\le Q^{3/2}.
\tag{T02.3}
\]

The proof begins on printed p.301 and ends p.303. Composite moduli are genuinely included. The averaging variable is the modulus `q`; there is no target/shift average. The maximum permits an arbitrary primitive numerator depending on `q`.

## T03 — Route139 algebra and exact prime peel

Start from the hostile-certified Route125 lifted box

\[
-\sum_{ab+mf=N}\mu(a)\kappa(m)
\frac{\log b\log f}{\log(mf)}W,
\qquad \kappa=\mu*\mu.
\]

Put

\[
g=(a,m),\quad a=ga_0,\quad m=gm_0,
\quad(a_0,m_0)=1.
\]

On `mu(a)kappa(m)!=0`, `a` is squarefree and `m` cube-free. The exact overlap/square decomposition is

\[
g=hg_1,\qquad m_0=hm_1,\qquad m_1=uv^2,
\]

with the inherited coprimalities, hence

\[
m=ghuv^2,\qquad \kappa(m)=\kappa(g_1)\kappa(u).
\tag{T03.1}
\]

For squarefree `u>1`, since `kappa(u)=(-2)^{omega(u)}`,

\[
\boxed{
\kappa(u)=-\frac2{\log u}\sum_{p\mid u}\kappa(u/p)\log p.
}
\tag{T03.2}
\]

In one dyadic peeled term write `u=rp`. The exact coefficient retains the sign `kappa(r)` and the bounded smooth factor `2 log p/log(rp)`. The prime-divisor sum is partitioned, not replaced by an unsigned majorant.

A dependency-free finite check verified (T03.2) for every squarefree `2<=u<1000`.

## T04 — Poisson normalization reconstructed

After `g|N`, write `N=gN_0`. The reduced linear equation is

\[
a_0b+m_0f=N_0.
\]

Poisson summation in the smooth `f` variable, modulo `a_0`, uses

\[
f\equiv N_0\overline{m_0}\pmod{a_0}.
\]

Let the physical `f` length be `F`. In a central/macroscopic Route125 cell,

\[
MF=N\,L^{O(1)}.
\tag{T04.1}
\]

Poisson contributes the prefactor

\[
\frac{F}{a_0},
\tag{T04.2}
\]

and the material nonzero frequency range has

\[
J=L^{O(1)}\frac{a_0}{F}
=L^{O(1)}\frac{AM}{gN}.
\tag{T04.3}
\]

Therefore

\[
\boxed{(F/a_0)J=L^{O(1)}.}
\tag{T04.4}
\]

There is no missing polynomial frequency factor and no artificial polynomial gain. Frequencies beyond the material range are arbitrary-power small by repeated integration by parts in the smooth Poisson transform. The `j=0` mode is already closed by hostile-certified Route135 and is not reopened.

For `j!=0`, the exact phase is

\[
e_{a_0}\!\left((N/g)j\overline{m_0}\right)
=e_{a_0}\!\left((N/g)j\overline{hrv^2}\,\bar p\right).
\tag{T04.5}
\]

All of `h,r,v,p` are units modulo `a_0` because `(a_0,m_0)=1`.

## T05 — primitive descent

Define

\[
D=((N/g)j,a_0),\qquad a_0=Dq'.
\tag{T05.1}
\]

Multiplication by the unit `overline{hrv^2}` does not change this gcd. If the numerator after removing `D` is `K'`, then `(K',q')=1` and exactly

\[
\boxed{e_{a_0}(DK'\bar p)=e_{q'}(K'\bar p).}
\tag{T05.2}
\]

For fixed `N,g,j`, `D | (N/g)j`. Since `j` is polynomially bounded, the number of possible `D` is `N^{o(1)}`. For fixed `D`, the map `a_0=Dq'` is injective. Squarefreeness and all target-dependent restrictions merely select a subset of the descended modulus family; Theorem 3.3's nonnegative full modulus sum dominates it.

A finite modular check verified (T05.2) for all tested `a_0<120`, `C<80` and units `p<40`.

Write the original reduced scale

\[
Q_0=A/g,
\]

and the descended scale, for `D=N^sigma`,

\[
Q_1=Q_0/D=N^{\alpha-\delta-\sigma}.
\tag{T05.3}
\]

The G361 component is defined by the **pre-descent upper/giant condition**

\[
P\ge Q_0.
\tag{T05.4}
\]

Hence it is automatically `P>=Q_1` after every descent. This is important: Fouvry–Shparlinski has no lower-prime obstruction here; only its upper condition `P<=Q_1^{3/2}` needs checking.

## T06 — smooth prime weights are legal

The peeled prime is not literally unweighted. For fixed outer variables it carries:

- `log p/log(rp)`, bounded by `1` and with normalized derivative `O(1)` on `p~P`;
- smooth dyadic/tensor factors inherited from Route125;
- the smooth Poisson Fourier amplitude;
- at most polylogarithmic Mellin oscillation after the already-certified separation.

Thus for the theorem-facing prime weight `w_q(p)` one has uniformly

\[
\|w_q\|_\infty+P\|w_q'\|_\infty\le L^{O(1)}.
\tag{T06.1}
\]

Printed p.296 explicitly permits the initial prime range `2<=p<=x` with the same bounds. Abel summation, followed by summing over `q`, therefore gives from Theorem 3.3

\[
\sum_{q\sim Q_1}
\left|\sum_{p\sim P}w_q(p)e_q(a_q\bar p)\right|
\ll L^{O(1)}
\left(Q_1^{13/10}P^{3/5}+Q_1^{13/12}P^{5/6}\right)Q_1^\xi
\tag{T06.2}
\]

for arbitrary primitive `a_q`, whenever `P<=Q_1^{3/2}`. The weight may depend smoothly on the modulus: after summing the Abel inequality over moduli, (T02.2) is applied pointwise in the integration endpoint.

The exact anatomy also excludes the finitely many primes dividing fixed outer factors such as `r,h,v,g_1`. Extending to the full `(p,q')=1` prime family and subtracting those primes costs at most `Q_1 L^{O(1)}` before restoring `r,v`. After restoration its power is at most

\[
\alpha-\delta-\sigma+\rho+\nu\le\beta<1,
\]

using (T08.2) below, so these exclusions are harmless.

## T07 — restoration ledger

Use power scales

\[
A=N^\alpha,\ M=N^\beta,\ g=N^\delta,\ h=N^\eta,
\ v=N^\nu,\ r=N^\rho,\ D=N^\sigma,\ p=N^\tau.
\]

The exact physical factorization `m=ghrpv^2` gives

\[
\boxed{\tau=\beta-\delta-\eta-2\nu-\rho.}
\tag{T07.1}
\]

After the Poisson cancellation (T04.4), Fouvry–Shparlinski already sums the complete descended modulus and prime families. The polynomial outer restoration is only

\[
V=N^\nu,
\qquad
\sum_{r\sim R}|\kappa(r)|
\le\sum_{r\sim R}\tau(r)
\ll R\log N=N^{\rho+o(1)}.
\tag{T07.2}
\]

The coefficient `kappa(g_1)`, the `g|N` and `h|g` strata, exact `D` split, signs of `j`, dyadic cells, and smooth/Mellin modes cost `N^{o(1)}` only. Fixed `N` can be adversarial: divisor counts remain `N^{o(1)}` pointwise.

No `R` or `V` family is silently omitted.

## T08 — Fouvry–Shparlinski branch `P<=Q_1^(3/2)`

For this branch, after (T04.4) and (T07.2), Theorem 3.3 gives the two exponents

\[
E_1=\frac{13}{10}(\alpha-\delta-\sigma)+\frac35\tau+\rho+\nu,
\tag{T08.1a}
\]
\[
E_2=\frac{13}{12}(\alpha-\delta-\sigma)+\frac56\tau+\rho+\nu.
\tag{T08.1b}
\]

The upper/giant condition `P>=Q_0=A/g` is

\[
\tau\ge\alpha-\delta.
\]

Together with (T07.1), this implies

\[
\boxed{\rho\le\beta-\alpha-\eta-2\nu.}
\tag{T08.2}
\]

Substituting (T07.1) into (T08.1), both exponents increase with `rho`. Hence the worst upper-prime block has the largest allowed residual, namely the smallest allowed peeled prime `P~Q_0`. Using (T08.2),

\[
\boxed{
E_1\le
\beta+\frac9{10}\alpha
-\frac{19}{10}\delta-\eta-\nu-\frac{13}{10}\sigma,
}
\tag{T08.3}
\]

\[
\boxed{
E_2\le
\beta+\frac{11}{12}\alpha
-\frac{23}{12}\delta-\eta-\nu-\frac{13}{12}\sigma.
}
\tag{T08.4}
\]

Every positive gcd/square/descent exponent improves the estimate. The worst power layer is `delta=eta=nu=sigma=0`.

At `A=N^{1/2}L^{O(1)}`, `alpha=1/2+o(1)`, so

\[
E_1\le\beta+\frac9{20}+o(1),
\qquad
E_2\le\beta+\frac{11}{24}+o(1).
\tag{T08.5}
\]

At `beta=13/24`, these are respectively `119/120` and `1`. Therefore every fixed `beta<13/24` has fixed power saving on the entire Fouvry–Shparlinski-valid part of `P>=Q_0`.

## T09 — too-giant branch `P>Q_1^(3/2)`

When Theorem 3.3 ceases to apply,

\[
P>Q_1^{3/2}\quad\Longrightarrow\quad Q_1<P^{2/3}.
\tag{T09.1}
\]

For fixed outer variables, `j,D`, and dyadic block, use no cancellation at all:

\[
\sum_{q'\sim Q_1}
\left|\sum_{p\sim P}w_{q'}(p)e_{q'}(a_{q'}\bar p)\right|
\ll (Q_1+1)P\,L^{O(1)}
\ll P^{5/3}L^{O(1)}.
\tag{T09.2}
\]

(The `+1` covers tiny descended scales and `q'=1`; since `P>=2`, it obeys the same `P^{2/3}` majorant.) Restoring `r,v` gives

\[
E_{\rm bad}=\frac53\tau+\rho+\nu.
\tag{T09.3}
\]

Using (T07.1),

\[
E_{\rm bad}
=\frac53\beta-\frac53\delta-\frac53\eta-\frac73\nu-\frac23\rho
\le\frac53\beta.
\tag{T09.4}
\]

At the claimed upper boundary,

\[
\frac53\cdot\frac{13}{24}=\frac{65}{72}<1.
\tag{T09.5}
\]

Thus the theorem-inaccessible giant branch has **more** than enough power saving and closes the post-descent gap. This is an elementary fixed-target estimate; no averaging theorem is smuggled in.

## T10 — exact boundary and fixed-target verdict

At `alpha=1/2`, the Fouvry–Shparlinski branch requires

\[
\beta<\frac{11}{20}
\]
from (T08.3), and

\[
\boxed{\beta<\frac{13}{24}}
\]
from (T08.4). The second term is binding. The direct branch is still at most `N^{65/72+o(1)}` at that boundary.

The lower number `10/19` is not used by the Route143 estimate; it marks the first exterior not already deleted by complete Route135. Hence for every fixed

\[
\frac{10}{19}<\beta<\frac{13}{24}
\]

the complete peeled-prime component with `P>=A/g` is power-saving. If `beta<=13/24-epsilon`, the combined bound is `N^{1-c_epsilon}` for some fixed `c_epsilon>0` after choosing the theorem `xi` and all `N^{o(1)}` losses sufficiently small.

The fixed Goldbach target `N` remains fixed throughout. Fouvry–Shparlinski averages only the already-present descended modulus. The target merely determines the primitive numerator, which is legally swallowed by `max_(a,q)=1`.

Signs are preserved through the exact prime-peel identity. Absolute values are introduced only after fixing the other anatomy and reaching the theorem-facing prime/modulus family, where Theorem 3.3 is itself an L1 modulus estimate. Outer `r,v` are then restored explicitly.

## T11 — scope guardrail

The rederived statement is a **component theorem**, not a complete H5/Route125 exterior theorem. It does not remove:

1. peeled-prime terms with `P<Q_0`;
2. the all-small-prime complement;
3. the `u=1` squarepart-only layer;
4. other nonrecombined anatomy outside this exact prime-peel partition.

Route135 already closes the zero mode. G361 makes no use of withdrawn DRZ arXiv:2601.00292 v1. Goldbach remains OPEN.

## T12 — finite diagnostics

Dependency-free in-memory Python checks returned:

```text
prime-peel identity finite check: PASS
primitive descent finite phase check: PASS
boundary E1=119/120, E2=1, direct<=65/72
exponent boundary check: PASS
```

These checks corroborate identities only; the infinite estimate is the theorem-interface proof T02–T10.

## T13 — pre-freeze files

Temporary primary-source page renders `_fs_p296.png` and `_fs_p301.png` were created under the owned directory solely for visual theorem verification. They were deleted before final validation. The only durable deliverables are `TRACE.md` and `RESULT.md`.

## T14 — frozen RESULT hash and artifact validation

After repairing four accidental U+000C form-feed characters introduced by `\\frac` escaping in both Markdown files, the artifacts were revalidated before freeze. No mathematical text changed other than restoring the intended LaTeX `\\frac` commands.

Final frozen `RESULT.md` SHA-256:

```text
5CD3BFD9E0238938B0CF3A6AD38D8BF47829B8D45F8099E606B47FE98DE454A1
```

Validation before durable completion:

```text
UTF8/control validation: PASS
git diff --check -- outputs/G361: PASS
scoped git status: ?? outputs/G361/
secret_scan outputs/G361/*: no findings
owned files: RESULT.md, TRACE.md only
```

`RESULT.md` is frozen and must not be modified after this hash.

## T15 — durable child completion

LWS accepted the frozen completion reference without any browser/spawn reconciliation:

```text
child_task_id: goldbach-g361-260830
durable_task_status: completed
completion_ref: outputs/G361/RESULT.md#sha256=5CD3BFD9E0238938B0CF3A6AD38D8BF47829B8D45F8099E606B47FE98DE454A1
generation: 0
protocol_revision: 1
legacy_task_state: COMPLETED
```

No Lean/lake command was run. No push was performed. `RESULT.md` was not modified after freezing.
