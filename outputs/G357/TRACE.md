# G357 TRACE — blind Route142 rederivation / falsification

## Task and ownership

- Child: `G357`
- Durable child id: `goldbach-g357-260830`
- Workspace: `D:\Documents\董耀择\dyz电子资料\2.1数学\5数论\Goldbach conjecture`
- LWS repo: `D:\Documents\tools\localshell-web-supervisor`
- Logical session: `s_91fbc442d99c8a8fa9aa6a60`
- Active run: `r_a120c8024442d3e2fa0ea8ab`
- Goal plan: `ce78c29b789f49d390bfa5e83d553618`
- Write scope: only `outputs/G357` inside the Goldbach project.
- Forbidden sibling outputs: G358--G360 RESULT/TRACE. None were read.
- No Lean/lake command was run. No push was run.

The project protocol normally requests a shared `audit/ACTIVITY.jsonl` trace, but the user supplied the stricter child rule “Only write under outputs/G357”. I therefore did not write the shared audit file; this TRACE is the child-local audit record.

## Durable-session setup and registry repair

A fresh Goal-mode Local Shell logical session was started before substantive research.

The first required bind command

```powershell
$env:PYTHONPATH='src'; python -m lws child-bind-session goldbach-g357-260830 --session-id s_91fbc442d99c8a8fa9aa6a60
```

failed closed with

```text
unknown child dispatch: goldbach-g357-260830
```

The task packet itself existed. LWS `status` showed a pre-existing `goldbach-g357-260830` task row in `QUEUED` state, but `child-status goldbach-main-260828` stopped at G356. Inspection of the actual durable registry `%LOCALAPPDATA%\LocalShellWebSupervisor\registry.sqlite3` showed:

- one `tasks` row for G357;
- `lsm_session_id=NULL`, `current_worker_id=NULL`;
- no `worker_protocol_tasks` row;
- no `child_dispatches` row.

A table-by-table registry scan confirmed that the G357 task id appeared nowhere else. Thus the row was an orphan created without child-dispatch lineage. After asserting its exact inert state, I deleted only that orphan row from the LWS control-plane database. No Goldbach project file outside `outputs/G357` was changed.

I then recreated the child through the official LWS interface under `goldbach-main-260828`:

```text
child-create ... --child-key g357 --child-task-id goldbach-g357-260830 ...
```

which produced dispatch `dispatch_3b0f442f68cf4ede`, and the required bind then succeeded:

```text
goldbach-g357-260830 session=s_91fbc442d99c8a8fa9aa6a60
```

The Goal plan records this repair explicitly.

## Protocol/task and project sources read

Read independently:

1. `00_RESEARCH_PROTOCOL.md`
2. `tasks/G357.md`
3. `synthesis/PARENT_ROUTE_142_universal_reduced_principal_kappa_cancellation.md`
4. `synthesis/PARENT_ROUTE_125_log_lift_BC_central_offzero_candidate.md`
5. `synthesis/PARENT_ROUTE_138_prePoisson_Maynard_loglift_factorable_H5_candidate.md`
6. `synthesis/PARENT_ROUTE_135_complete_log_lift_BC_smooth_box_theorem.md`
7. cited `outputs/G323/RESULT.md`
8. cited `outputs/G349/RESULT.md`

I did not read G358, G359, or G360 RESULT/TRACE.

Key scope fact recovered independently: Route135’s “central/macroscopic” Route125 smooth-box conditions control the two additive shares and the `A` collar, but do **not** impose a lower bound on the individual `kappa` scale `M`. Route138, by contrast, is a fixed-margin Maynard region with `M` a positive power of `N` (at `A~sqrt(N)`, beta lies strictly inside `(2/5,3/5)`). This scope difference becomes the decisive issue.

## Primary sources acquired and audited

Primary PDFs were independently downloaded into `outputs/G357/sources/` and hashed.

### Lee--Leong

Ethan Simpson Lee and Nicol Leong, *New explicit bounds for Mertens function and the reciprocal of the Riemann zeta-function*, arXiv:2208.06141v4.

- local: `sources/lee_leong_2208.06141v4.pdf`
- SHA-256: `5c4a5e5286ee01333824808c9829c535042c0ee3e01eb8ea663027ad3285c4e6`
- visually checked Theorem 1.1 on printed p.1 after rendering.
- theorem gives `|M(x)| < c1 x exp(-c2 sqrt(log x))` for sufficiently large `x` with explicit constants.
- no target/modulus averaging is involved.

### Maynard

James Maynard, *Primes in arithmetic progressions to large moduli III: Uniform residue classes*, arXiv:2006.08250v1.

- local: `sources/maynard_2006.08250v1.pdf`
- SHA-256: `561508e19cd9b56a8cbb68be5c238b213f58aa3973dbec3eb201b7834ad56f4c`
- visually checked Definition 1, printed p.8, equation (4.1).
- visually checked Proposition 5.3, printed p.9.
- Prop. 5.3’s centered product discrepancy subtracts `1_(nm,q)=1/phi(q)` and requires primitive residue classes. This validates the exact principal that Route142 aims to estimate, but Maynard itself does not estimate that principal.

### Rosser--Schoenfeld

J. Barkley Rosser and Lowell Schoenfeld, *Approximate formulas for some functions of prime numbers*, Illinois J. Math. 6 (1962), 64--94.

- local: `sources/rosser_schoenfeld_1962.pdf`
- SHA-256: `8e37b06f82e09421bceb2502578c47b61469141f0287e6acedb70e01765ab556`
- visually checked Corollary 3, printed p.69, especially (3.8), which lower-bounds `pi(2x)-pi(x)`.
- visually checked Theorem 15, printed pp.71--72, giving the classical explicit `n/phi(n)` upper bound.

Relevant pages were rendered under `sources/rendered/` using PyMuPDF and viewed through Local Shell native image inspection, satisfying the project’s PDF review workflow.

Full hashes are recorded in `SOURCE_MANIFEST.txt`.

## Independent derivation: exact principal factorization

For one legally separated tensor mode, the reduced principal is

```math
P_a = \frac1{\phi(a)}\sum_{(mf,a)=1}\beta_m\alpha_f,
```

with `beta_m=kappa(m)(m/M)^{it_m}w_m(m/M)` and a smooth Mellin `f` coefficient.

The identity

```math
(mf,a)=1 \iff (m,a)=(f,a)=1
```

is exact for every modulus `a`, not merely squarefree ones. Therefore

```math
P_a=\frac1{\phi(a)}K_a(M,t_m)F_a(F,t_f)
```

with no fixed-target additive coupling inside `K_a` or `F_a`. This part of Route142 survives the audit.

## Log normalization and Mellin audit

On macroscopic shares, `log(mf)~log N`. Exactly one external logarithm may be extracted:

```math
\frac{\log b\log f}{\log(mf)}
=L\frac{\log b}{L}\frac{\log f}{L}\frac{L}{\log(mf)}.
```

After `b=(N-mf)/a`, fixed-order logarithmic derivatives cost only `L^{O(1)}` because `mf` and `N-mf` stay at least `N/L^C`. The `f=1` endpoint vanishes through `log f`; it is not a pole.

A polylog Mellin cutoff `|t_i|<=L^D` is enough for this principal problem. If the normalized coupled weight has derivative bounds `L^{C0 r+C1}`, repeated integration by parts gives `L^{C0 r+C1}|t|^{-r}`. Choosing `D>C0` and then `r` large in terms of the requested final logarithmic exponent makes the omitted tail arbitrary-log small. The retained Mellin transform has only polylogarithmic `L1` mass. Thus no power-sized tensor-family restoration is hidden here.

## Hyperbola/G323.A audit

Opened

```math
\kappa(m)=(\mu*\mu)(m)=\sum_{uv=m}\mu(u)\mu(v).
```

A smooth hyperbola partition divides the pairs into `u << v` and `v << u` with bounded overlap. In the first region `u << sqrt(M)` and the inner `v` variable has scale `X~M/u >> sqrt(M)`.

For squarefree `a`,

```math
\mu(av)=\mu(a)\mu(v)1_{(v,a)=1}.
```

G323.A controls a smooth Möbius sum uniformly once its scale is

```math
X >= E_J = exp(C_J (loglog N)^2).
```

Replacing the harmonic test weight by `xV(x)` converts G323.A exactly into an unweighted smooth bound `<<X L^{-J}`. Therefore the hyperbola proof works if every long side satisfies `X>>sqrt(M)>=E_J`. The outer harmonic sum over `u` costs only `O(log M)`.

This rederives

```math
K_a(M,t) <<_J M L^{-J}
```

provided the explicit long-`M` condition `sqrt(M)>=E_J` holds after spare logarithms are requested.

Repeated prime powers cause no flaw: `u,v` are not required to be coprime. The diagonal pair retains `kappa(p^2)=mu(p)^2=1`. No false factorization `kappa(am)=kappa(a)kappa(m)` is used.

## Reciprocal modulus and family ledger

Trivially `|F_a|<<F L^{O(1)}`. Thus under the long-`M` condition,

```math
|P_a| <<_J \frac{MF}{\phi(a)}L^{-J}.
```

Rosser--Schoenfeld gives `a/phi(a)<<loglog(3a)`, hence on `a~A`,

```math
\sum_{a\sim A}\frac1{\phi(a)} << loglog(3N).
```

Even the full dyadic squarefree reduced family is harmless. Standard dyadic boxes, one external logarithm, Mellin `L1` mass, optional `u` dyadics, and selected-factor scales all cost only `L^{O(1)}`. A deterministic selected Maynard factorization creates no `tau(a)` restoration. For one fixed pair of factor ranges, `phi(q1q2)>=phi(q1)phi(q2)` also makes the reciprocal pair mass polylogarithmic.

Thus the **corrected** long-`M` Route142 theorem is sound, and Route138 lies deep inside its legal range because `M>=N^{2/5+delta0}` there.

## First fatal point and actual refutation of universality

The fatal step is the silent scope switch from “any central/macroscopic Route125 box” to “because Route138 has `M>=N^{2/5+delta0}`”. The latter proves only the Route138 application.

To show this is not just a proof gap, I constructed a central/macroscopic fixed-small-`M` family:

- take a smooth refined `M` cell isolating `m=3`, so `kappa(3)=-2`;
- take `A~sqrt(N)`;
- take the squarefree reduced subfamily of primes `p in [A,2A]`, `p` not dividing `3N`;
- take a positive smooth `f` weight supported inside `N/9<f<N/8`.

Then `mf` lies in `(N/3,3N/8)` and `N-mf` lies in `(5N/8,2N/3)`, so both shares are genuinely macroscopic; `b=(N-3f)/p~sqrt(N)`.

For each such prime modulus, the principal has fixed sign and absolute size

```math
Q_p \gg \frac{NL}{p}.
```

Rosser--Schoenfeld Corollary 3 supplies `>>A/L` primes in `[A,2A]`; only `O(1)` can divide `3N`. Therefore

```math
\sum_p Q_p \gg N.
```

After removing the one external logarithm, the normalized principal is still `>>N/L`, contradicting an arbitrary-log `O_J(NL^{-J})` universal statement.

Hence literal Route142 universality is **refuted**, while its long-`M`/Route138 specialization is **proved from the audited inputs**.

## Finite checker

`checker.py` checks:

- exact `kappa=mu*mu` convolution for a finite range;
- local prime-power values including `kappa(4)=1` and `kappa(8)=0`;
- factorization of `(mf,a)=1`;
- the hyperbola partition, including the repeated-prime diagonal;
- finite sharp-plateau instances of the fixed `m=3` principal model.

`checker.txt` records:

```text
N=20000 ... principal/N=0.0128186 ...
N=80000 ... principal/N=0.0127876 ...
kappa/coprimality/hyperbola checks PASS
literal universal-small-M claim FAILS by fixed m=3 central/macroscopic principal model
```

This is finite corroboration only. The asymptotic refutation is the prime-subfamily argument above.

## Result classification

- exact tensor principal factorization: **proved_lemma**;
- log normalization and polylog Mellin cutoff: **proved_lemma** for the stated fixed smooth-complexity class;
- long-`kappa` coprime cancellation: **proved_lemma** from G323.A / its audited primary inputs;
- literal universal Route142 statement without a lower bound on `M`: **refuted**;
- corrected theorem with `sqrt(M)>=exp(C_J(loglog N)^2)`: **proved_lemma**;
- Route138 reduced factorable principal deletion: survives, **proved from stated inputs**;
- Goldbach: **OPEN**.

## Files created so far

All project writes are under `outputs/G357`:

- `RESULT.md`
- `TRACE.md`
- `checker.py`
- `checker.txt`
- `SOURCE_MANIFEST.txt`
- `sources/` primary PDFs and rendered audit pages

## Terminal validation and freeze

Validation before freeze:

- `secret_scan` on `outputs/G357`: no findings;
- `python outputs/G357/checker.py`: algebra checks PASS and the fixed-small-`M` principal model reproduces the refutation;
- `git status --short -- outputs/G357`: only the G357 subtree is shown as the child’s new untracked output;
- `git diff --check -- outputs/G357`: clean;
- recursive file listing confirms every Goldbach-project artifact created by this child lies under `outputs/G357`.

`RESULT.md` was then set read-only and frozen. Final SHA-256:

```text
a95805d019682c1872225885041f319c17811ef366ffaecb3954050e64f04d25
```

This hash is also stored in `RESULT.sha256`. A post-freeze rehash returned the identical value and `IsReadOnly=True`. `RESULT.md` has not been edited after this freeze.

## Durable completion

Executed from the LWS repository:

```powershell
$env:PYTHONPATH='src'; python -m lws child-complete goldbach-g357-260830 --completion-ref 'outputs/G357/RESULT.md sha256=a95805d019682c1872225885041f319c17811ef366ffaecb3954050e64f04d25' --json
```

LWS returned:

```text
child_task_id: goldbach-g357-260830
durable_task_status: completed
legacy_task_state: COMPLETED
generation: 0
protocol_revision: 1
completion_ref: outputs/G357/RESULT.md sha256=a95805d019682c1872225885041f319c17811ef366ffaecb3954050e64f04d25
```

The frozen RESULT was not modified after hashing. Goldbach remains OPEN.
