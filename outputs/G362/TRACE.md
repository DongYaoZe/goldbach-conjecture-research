# G362 TRACE — hostile falsification of Route143

Date: 2026-08-30
Durable child task: `goldbach-g362-260830`
Logical session: `s_d6634f6c4b46ac7519e01269`
Active run: `r_7a9868e743a0e13c80f436cf`
Workspace: `D:\Documents\董耀择\dyz电子资料\2.1数学\5数论\Goldbach conjecture`
Write boundary: **only `outputs/G362/`**.

## T00 — session, registry repair, Goal mode, binding

A fresh Local Shell MCP logical session was started in Goal mode before substantive work. The requested durable child id initially existed only as an orphan legacy task row (`QUEUED`) and had neither a `child_dispatches` row nor a `worker_protocol_tasks` row, so the first typed bind returned `unknown child dispatch`. I did not bypass the fence. I inspected the recent sibling registry records, identified the existing parent `goldbach-main-260828`, repaired only this incomplete LWS registry record (no project workspace file was touched), and then bound successfully:

```text
$env:PYTHONPATH='src'; python -m lws child-bind-session goldbach-g362-260830 --session-id s_d6634f6c4b46ac7519e01269
goldbach-g362-260830 session=s_d6634f6c4b46ac7519e01269
```

No Lean/lake command is used. No push is used.

## T01 — independence fence

Task G362 explicitly requires a blind hostile attack before reading G355/G361/G363 results. I have **not read `outputs/G355/RESULT.md`, `outputs/G355/TRACE.md`, `outputs/G361/*`, or `outputs/G363/*`**. The ledger below is frozen from Route143, prior certified routes, and the primary Fouvry–Shparlinski paper only.

Allowed background read independently:

- `00_RESEARCH_PROTOCOL.md`;
- `tasks/G362.md`;
- `synthesis/PARENT_ROUTE_125_log_lift_BC_central_offzero_candidate.md`;
- `synthesis/PARENT_ROUTE_135_complete_log_lift_BC_smooth_box_theorem.md`;
- `synthesis/PARENT_ROUTE_139_kappa_prime_peel_Baker_component_candidate.md`;
- `synthesis/PARENT_ROUTE_140_dual_Mobius_prime_peel_Baker_nearprime_modulus_candidate.md`;
- `synthesis/PARENT_ROUTE_141_dual_SW_Maynard_loglift_candidate.md`;
- `synthesis/PARENT_ROUTE_142_universal_reduced_principal_kappa_cancellation.md`;
- `synthesis/PARENT_ROUTE_143_Fouvry_Shparlinski_giant_prime_peel_candidate.md`;
- prior non-sibling hostile sources `outputs/G301/{RESULT,TRACE}.md` for the certified Route125 Poisson/gcd normalization and `outputs/G353/{RESULT,TRACE}.md` for the already-certified Route139 cube-free/gcd anatomy.

G353 is not one of G362's independent duplicates; it certifies the common arithmetic decomposition on which Route143 starts.

## T02 — independently fetched primary theorem

Primary source independently fetched from the publisher into the owned directory:

`outputs/G362/sources/fouvry_shparlinski_2011.pdf`

Étienne Fouvry and Igor E. Shparlinski, *On a ternary quadratic form over primes*, Acta Arithmetica 150.3 (2011), 285–314, DOI `10.4064/aa150-3-5`.

SHA-256:

`DFF49B00D5E506A73ECFEAB2FD4AB3CCFDC8ED6F5774C939538EBFEDAE707CFF`

Definition in §3.1, printed p.296:

\[
S_q(a;x)=\sum_{x<p\le 2x\atop(p,q)=1} e_q(a\bar p),
\]
with integer `q>=2`, not necessarily prime. The same page explicitly notes that changing the prime interval to a prefix `2<=p<=x` leaves the upper bounds unchanged up to a constant factor; this is enough for partial summation / bounded-variation smooth weights.

Theorem 3.3, printed p.301, states for every `epsilon>0`

\[
\boxed{
\sum_{q\sim Q}\max_{(a,q)=1}|S_q(a;x)|
\ll_\epsilon
\big(Q^{13/10}x^{3/5}+Q^{13/12}x^{5/6}\big)Q^\epsilon,
}
\]
uniformly for
\[
1\le x\le Q^{3/2}.
\]
The proof begins by observing that `x<Q^(3/4)` is trivial; this is not an extra hypothesis. The theorem average is over the modulus `q`, while the numerator is protected by a maximum over primitive residue classes. It contains no target/shift average.

## T03 — exact Route143 arithmetic normalization re-derived

Use Route139's certified decomposition on `kappa(m)=mu*mu` support:

\[
g=(a,m),\qquad g=h g_1,\qquad
m=h^2g_1uv^2=g h u v^2,
\]
with `h,g_1,u,v,a_0` pairwise coprime and `a=g a_0`. For `u>1`, use the exact squarefree prime peel

\[
\kappa(u)=-\frac{2}{\log u}\sum_{p\mid u}\kappa(u/p)\log p,
\qquad u=r p.
\]

For a nonzero Poisson frequency `j`, the phase has the form

\[
e_{a_0}\!\left(K_0\overline{h r v^2 p}\right),
\qquad K_0=(N/g)j.
\]
Since `(h r v^2,a_0)=1`, absorb its inverse into the numerator without changing the gcd with `a_0`. Put

\[
D=(K_0,a_0),\qquad q'=a_0/D.
\]
Then

\[
e_{a_0}(K\bar p)=e_{q'}(K'\bar p),
\qquad (K',q')=1.
\]
Moreover `D|K_0=(N/g)j`; for fixed `(g,j)`, the number of possible `D` is `tau(K_0)=N^{o(1)}` because the material frequency satisfies `j<=N^{O(1)}`. No average over the fixed target `N` is introduced.

Power notation:

\[
A=N^\alpha,\ M=N^\beta,\ g=N^\delta,\ h=N^\eta,
\ v=N^\nu,\ r=N^\rho,\ p=N^\tau,\ D=N^\sigma.
\]
The exact physical relation is

\[
\boxed{\beta=\delta+\eta+2\nu+\rho+\tau,}
\]
and the original reduced modulus scale is `Q=A/g=N^(alpha-delta)`, while after primitive descent

\[
Q'=Q/D=N^{\alpha-\delta-\sigma}.
\]

The giant component is defined by

\[
P\ge Q,
\qquad\text{i.e.}\qquad \tau\ge\alpha-\delta.
\]
This implies

\[
\boxed{\rho\le\beta-\alpha-\eta-2\nu.}
\]

## T04 — Fouvry–Shparlinski branch with full D-aware exponent ledger

Fix `(g,h,g_1,v,r,j,D)` and consider the modulus subfamily having exact descent gcd `D`. The map `a_0=Dq'` is one-to-one; because `a_0` is dyadic of length `Q`, the descended moduli lie in one dyadic interval `q'~Q/D`. The extra conditions inherited from squarefreeness/copimality only select a subset, so the nonnegative FS modulus sum over all `q'~Q/D` legally majorizes it.

If

\[
P\le (Q')^{3/2},
\]
Theorem 3.3 applies. Restoring the free `v` family by cardinality `V=N^nu` and the residual squarefree `r` family by

\[
\sum_{r\sim R}|\kappa(r)|\ll R\log R=N^{\rho+o(1)},
\]
gives

\[
E_{FS,1}(\sigma)
=\frac{13}{10}(\alpha-\delta-\sigma)+\frac35\tau+\nu+\rho,
\]
\[
E_{FS,2}(\sigma)
=\frac{13}{12}(\alpha-\delta-\sigma)+\frac56\tau+\nu+\rho.
\]

Thus positive descent exponent `sigma` strictly improves both terms. The worst descended layer is `sigma=0`, so it is enough to test the undiscounted modulus `Q`.

Eliminating `tau` by the physical relation gives, at `sigma=0`,

\[
E_{FS,1}
=\frac{13}{10}\alpha+\frac35\beta-rac{19}{10}\delta-rac35\eta-rac15\nu+rac25\rho,
\]
\[
E_{FS,2}
=\frac{13}{12}\alpha+\frac56\beta-rac{23}{12}\delta-rac56\eta-rac23\nu+rac16\rho.
\]
Both **increase** with `rho`, equivalently both **decrease** as the peeled prime gets larger. Since the entire Route143 component has `P>=Q`, the largest permitted `rho` occurs at the *smallest* giant prime, `P~Q`, not at a specially favorable top block. Inserting the giant constraint yields

\[
\boxed{E_{FS,1}\le \beta+\frac9{10}\alpha-rac{19}{10}\delta-\eta-\nu,}
\]
\[
\boxed{E_{FS,2}\le \beta+\frac{11}{12}\alpha-rac{23}{12}\delta-\eta-\nu.}
\]

Therefore the primitive squarefree layer `delta=eta=nu=sigma=0` is genuinely worst. At `alpha=1/2`,

\[
E_{FS,1}\le\beta+\frac9{20},
\qquad
E_{FS,2}\le\beta+\frac{11}{24}.
\]
The second term binds, giving

\[
\boxed{\beta<13/24}
\]
with fixed margin. Exact rational check at the boundary:

\[
E_{FS,1}=119/120<1,
\qquad E_{FS,2}=1.
\]

This is the opposite monotonicity pattern from the earlier Baker whole-window mistake. Here `P~Q` is the **worst** block of the whole giant component, so `13/24` is not a best-block extrapolation.

## T05 — primitive descent theorem-interface details

1. **Primitive numerator:** by construction `(K_0/D,q')=1`; multiplication by the unit `(hrv^2)^{-1}` preserves this gcd.
2. **Prime coprimality:** the original decomposition has `(p,a_0)=1`, hence `(p,q')=1`. FS sums all primes coprime only to `q'`. If a prime dividing `D` would be newly admitted after descent, subtracting these extras costs at most `omega(D)` per modulus. Summed over `q'`, and after `r,v`, this error has exponent at most
   \[
   (\alpha-\delta-\sigma)+\rho+\nu
   \le \beta-\delta-\sigma-\eta-\nu<1
   \]
   in the active collar, hence is harmless.
3. **Modulus subset:** for fixed `D`, all exact-gcd and squarefree restrictions only remove moduli from the dyadic `q'` family. The theorem already contains an absolute value and maximum, so enlarging to all `q'~Q/D` is legal.
4. **Fixed target:** the target-dependent numerator is covered by `max_{(a,q')=1}`. No target averaging is substituted.
5. **Degenerate `q'=1`:** this is never fed into Theorem 3.3; it lies automatically in the direct too-giant treatment when `P>1` and is smaller still because only divisor-many original `a_0` can descend fully.

## T06 — prime interval / smooth-weight interface

The literal theorem uses an unweighted dyadic prime interval. The Route143 block carries smooth dyadic weights and the peel factor `(log p)/(log(rp))`. This is a derived, not literal, theorem interface. It is nevertheless legal:

- the primary paper explicitly states immediately after the definition of `S_q(a;x)` that all the same upper bounds hold, up to a constant factor, for prefix prime sums `2<=p<=x`;
- an interval `P<p<=t<=2P` is the difference of two such prefixes at comparable scales;
- Abel/partial summation therefore inserts any fixed smooth dyadic weight of bounded total variation, and `(log p)/(log(rp))` has only logarithmic-size/variation cost on a dyadic block.

All resulting losses are `L^{O(1)}` or `N^{o(1)}` and are swallowed by the fixed power margin. It would be inaccurate to quote the arbitrary smooth-weight statement as the literal text of Theorem 3.3, but it is a valid corollary.

## T07 — Poisson frequency and gcd family restoration

The certified Route125 normalization gives material nonzero frequency length

\[
J\asymp \frac{AM}{gN}L^{O(1)}
\]
and Poisson prefactor

\[
J^{-1}\asymp\frac{gN}{AM}L^{O(1)}.
\]
For each fixed nonzero `j`, first apply FS (or the direct too-giant estimate), then sum `j` absolutely. The frequency cardinality cancels the prefactor; no sign is discarded before theorem use.

The remaining outer families do not hide polynomial counts:

- `g|N` because `g|(a,m)` and `ab+mf=N`, so `g` is divisor-many;
- `g=h g_1`, and reversing the repeated-prime split gives
  \[
  \sum_{h g_1\mid N,(h,g_1)=1}|\kappa(g_1)|\le4^{\omega(N)}=N^{o(1)};
  \]
- `D|(N/g)j` is divisor-many for fixed `(g,j)`;
- `v` costs exactly `N^{nu+o(1)}`;
- `r` costs exactly `N^{rho+o(1)}` via the divisor first moment above;
- dyadic/Mellin/smooth partitions are polylogarithmic.

Thus there is no missing `N^delta`, `N^eta`, or `N^sigma` family cardinality. The negative powers of these exponents in T04 come from actual shorter theorem lengths, not from silently omitting free families.

## T08 — too-giant descended branch

When

\[
P>(Q')^{3/2},
\]
we have `Q'<P^(2/3)`. For fixed `D`, the descended modulus subset has at most `O(Q'+1)` elements, and each reciprocal-prime sum is trivially `O(P)`. Hence

\[
\sum_{q'}|S_{q'}|\ll (Q'+1)P\ll P^{5/3}+P.
\]
After restoring `r,v` and the divisor/subpower families, the main direct exponent is

\[
E_{bad}=\frac53\tau+\nu+\rho.
\]
Using the exact physical relation,

\[
E_{bad}
=\frac53\beta-rac53\delta-rac53\eta-rac73\nu-rac23\rho
\le\frac53\beta.
\]
At the proposed endpoint `beta=13/24`,

\[
\frac53\beta=\frac{65}{72}=1-\frac7{72},
\]
so this branch has a large fixed power saving even before moving inside the endpoint. The `+P` term is smaller.

## T09 — FROZEN INDEPENDENT PASS/FAIL LEDGER (before sibling unblinding)

This ledger is frozen **before reading any G355/G361/G363 result or trace**.

| Item | Verdict | Hostile finding |
|---|---|---|
| FS Theorem 3.3 statement/range | **PASS** | Exact publisher source: printed p.301; composite moduli; primitive numerator max; `x<=Q^(3/2)`; no target average. |
| Definition of prime sum | **PASS** | Printed p.296: `x<p<=2x`, `(p,q)=1`, reciprocal prime phase. |
| Primitive descent | **PASS with explicit repair** | Partition by `D=(K,a0)`; `D|(N/g)j`; descended numerator primitive. Handle `q'=1` directly. |
| Descended modulus subset | **PASS** | For fixed `D`, `q'=a0/D` lies in one dyadic interval; exact-gcd/squarefree restrictions only form a subset of theorem moduli. |
| Lost `(p,D)=1` after descent | **PASS, omitted minor error in Route143 prose** | Subtract at most `omega(D)` primes per modulus; total power is harmless. |
| Smooth prime interval / `log p/log u` | **PASS as derived corollary, not literal theorem** | Primary paper's prefix-sum remark plus partial summation gives bounded-variation dyadic weights at polylog cost. |
| Nonzero Poisson frequency family | **PASS** | Apply theorem per `j`, then `J` cancels the certified Route125 `J^{-1}` prefactor; `D` remains divisor-many per `j`. |
| `g,h,g1` family restoration | **PASS** | `g|N`; `h,g1` jointly divisor/subpower, not free polynomial families. |
| `r,v` restoration | **PASS** | Costs `R log R` and `V`; these are exactly the `+rho,+nu` terms in T04. |
| Positive nonprimitive descent size | **PASS** | D-aware theorem exponents have `-13 sigma/10`, `-13 sigma/12`; descent improves the FS branch. |
| Worst giant-prime block | **PASS** | FS exponents decrease with `tau`; the worst block is the **smallest** giant prime `P~Q`, unlike the Baker best-block error. |
| `13/24` boundary at `alpha=1/2` | **PASS for the whole `P>=Q` component** | Boundary values `119/120` and `1`; fixed margin below `13/24` gives a genuine power saving. |
| Too-giant `P>(Q')^(3/2)` branch | **PASS** | Direct modulus×prime bound gives exponent `<=5 beta/3`; at `13/24` this is `65/72`. |
| Whole H5 / whole Route125 exterior | **FAIL if claimed** | Route143 itself correctly does **not** claim this: lower peeled-prime `P<Q`, all-small peel, and other anatomy remain. |
| Goldbach | **OPEN** | No global proof follows. |

**Blind verdict:** Route143 survives the hostile normalization audit as a genuine component lemma. `13/24` is **not** another best-block overclaim for the stated `P>=Q` peeled-prime component. The only corrections found are theorem-interface prose that should explicitly (i) treat the primes dividing the descent factor `D`, and (ii) label smooth weighting as a partial-summation corollary rather than literal Theorem 3.3. Neither changes the exponent or scope.

## T10 — final artifact validation / RESULT freeze

Validated before durable completion:

- all child-created project files are under `outputs/G362/` only;
- owned artifacts are `RESULT.md`, `TRACE.md`, and the independently fetched primary-source PDF/text under `outputs/G362/sources/`;
- `git status --short -- outputs/G362` reports only the owned untracked directory;
- `RESULT.md` explicitly limits the PASS to the `P>=Q` component and states Goldbach remains OPEN;
- the independent ledger was frozen before sibling unblinding, and G355/G361/G363 RESULT/TRACE were never read;
- no Lean/lake command was run;
- no Git push was performed.

Frozen RESULT.md SHA-256:

`EDBEE5B00EEE9C5993A11E56AA458F98938BA907E701E4A886167341B50590C8`

`RESULT.md` will not be modified after this freeze.

## T11 — durable completion

The frozen RESULT hash was accepted directly by LWS; no stale spawn or prompt-replay reconciliation was required:

```text
child_task_id: goldbach-g362-260830
durable_task_status: completed
legacy_task_state: COMPLETED
completion_ref: sha256:EDBEE5B00EEE9C5993A11E56AA458F98938BA907E701E4A886167341B50590C8
```

`RESULT.md` was not modified after hashing. No sibling unblinding was performed after the freeze either; G355/G361/G363 RESULT/TRACE remain unread by this child.
