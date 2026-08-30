# G241 TRACE — hostile audit of G236 beta-sieve/Möbius-BV closure

Date: 2026-08-30  
Durable child: `goldbach-g241-260830`  
Logical session: `s_3fb57cd4bb1c2ec05cce858e`  
Active run: `r_5d7fdaabd3c143cd12c03397`  
Goal plan: `52c4ed157cad4be195aa77a2d6464cb7`

## T00 — session, Goal mode, binding, and isolation

Started a NEW Local Shell MCP durable logical session before substantive work and created a Goal-mode plan.

Bound the requested child from

`D:\Documents\tools\localshell-web-supervisor`

using the Windows-equivalent command

```text
set PYTHONPATH=src&& python -m lws child-bind-session goldbach-g241-260830 --session-id s_3fb57cd4bb1c2ec05cce858e
```

which returned

```text
goldbach-g241-260830 session=s_3fb57cd4bb1c2ec05cce858e
```

The first attempt used a nested PowerShell environment assignment and failed before binding because the wrapper stripped `$env:`; it made no project mutation. The `cmd` form above succeeded.

All persistent Goldbach-workspace writes are confined to `outputs/G241/`. No Lean/lake command is used. No push or destructive git operation is used.

## T01 — governing task and project chain read independently

Read in full:

- `00_RESEARCH_PROTOCOL.md`;
- `tasks/G241.md`;
- `synthesis/PARENT_ROUTE_082_subpower_rough_Mobius_Davenport_candidate.md`;
- `synthesis/PARENT_ROUTE_108_negative_support_forced_to_boundary.md`;
- `synthesis/PARENT_ROUTE_109_nonboundary_Mobius_selector.md`;
- `synthesis/PARENT_ROUTE_116_centered_nonboundary_prime_selector_candidate.md`;
- `tasks/G153.md`, `outputs/G153/RESULT.md`, `outputs/G153/TRACE.md`;
- `tasks/G233.md`, `outputs/G233/RESULT.md`, `outputs/G233/TRACE.md`;
- `tasks/G236.md`, `outputs/G236/RESULT.md`, `outputs/G236/TRACE.md`.

Relevant inherited exact facts were rederived rather than merely accepted from executive summaries:

1. `nu_R=b_R*a_R`, `a_R=h_R*mu`;
2. on `s_R(x)<=R`, the only nonzero `Q_R` classes are the fully rough class and the one-small-prime class;
3. in the latter `x=ell^e u`, `u>1` rough, `Q_R(x)=-log ell`;
4. G153's smooth-divisor reciprocal tail at `R=e^{ell^3}` is exponentially small in `L/ell^3`.

## T02 — source fingerprints

```text
67FAC6D6AC80DD8BA8158A0B240474D182701BCBE4B7FBC4E40EE5D4687E7AD3  00_RESEARCH_PROTOCOL.md
B31862D8FA53D88BAF8AD5D80A5317DF31D28F84EC845922D022D317E52A8484  tasks/G241.md
2217BAAD4F125E9146A816C48CDA363E046691EBB2468A26F8A2936F4EE235E6  Route082
22B099742A7C088B954EBD118BE9D9ADCC34EC0B924B17411490EC03531F18F7  Route108
0E4FCADDD895ED0D49B4C2DF9FF66E07E4DE72F95A8354E16D7E677543149FE5  Route109
7C0264BA8AC45FB4E87CCD2A1E8BADBE88C23C64C4CCA7AFC5B14A62D3769387  Route116
3406D9A798AF48C243791806597DF4896F5F37B9DC4621980F4269E60C51EEAD  G153 RESULT
11A8B184E20FDAAFD755B1AC36D26995638420840818D1AD7220F4370E9253AC  G233 RESULT
F40C0CB053D23F5C98220D06E64B41283381DA8FA7B7DC663C48BF454C75CD99  G236 RESULT
8C24673584E4BF71975467B39B33B48806A1DCE410510A262D4B81D102E6257E  Murty--Vatwani PDF
0571022706107A8FAD40FF890E9B6F9315FB17530FB522F07EB7523157684C81  Grimmelt--Teräväinen cached primary TeX
```

## T03 — Murty--Vatwani Proposition 3 read from primary PDF

Read the cached primary PDF directly with PyMuPDF, journal pp.114--116 / PDF pp.4--6.

Proposition 3 states the Siebert--Wolke Möbius Bombieri--Vinogradov theorem:

for every fixed `A>0` there is `B(A)>0` such that

`sum_{q<=x^(1/2)/(log x)^B} max_{a mod q} max_{y<=x} |sum_{n<=y,n=a mod q} mu(n)| << x/(log x)^A`.

Hostile checks passed:

- the source says `max_{a (mod q)}`, with no coprimality restriction;
- the maximal endpoint `max_{y<=x}` is present;
- the modulus level is exactly root level with logarithmic loss.

Thus nonprimitive residue classes after the gcd reduction are legal.

## T04 — exact beta-sieve/fundamental-lemma primary source read

Read the exact cached source used by G236:

`outputs/G155/sources/gt2026/main.tex`

Title/authors in the file: Lasse Grimmelt and Joni Teräväinen, *The exceptional set in Goldbach's problem with two Chen primes*.

Read the sieve definitions around cached lines 342--374 and the fundamental-lemma proof around lines 1552--1579.

The source defines normalized pre-sieves

`omega(n), Omega(n) = 1_(n,6)=1 * V(P)^(-1) * sum_{d|n} lambda^-/+(d)`

with beta `200`, coefficients

`lambda^±(d)=mu(d) 1_{d | prod_{5<=p<P}p} 1_{d in D^±}`,

and explicitly treats the pre-sieve coefficient as bounded and supported on `P`-smooth `d<=D` (line 1151 also states this support property).

The fundamental-lemma statement is pointwise:

`|f(n)-r_P(n)| <= V(P)^(-1) tau(n)^2 sum_{r>(s-beta-1)/2}4^-r 1_(n,P_r)=1`,

with `s=logD/logP>beta+2`.

After multiplying out the normalization, the Mertens factor cancels exactly. Dropping the final indicator gives an absolute defect `tau(n)^2 exp(-c logD/logP)`.

To match the exact cutoff `p<=R`, choose `P` so that primes `<P` are exactly primes `<=R`. Treat `2,3` exactly as in the source and expand `1_(n,6)=1` into its divisor sum. This produces one unnormalized divisor sum with coefficients still bounded by one and support `<=6D` on squarefree divisors made of primes `<=R`.

Conclusion: G236's challenged pointwise roughness approximation is source-faithful after this normalization/support spelling. It is not a heuristic linear-sieve main-term assertion.

## T05 — beta depth

For

`R=exp(ell^3)` and `D asymp N^(3/8)/(sqrt(R)L^B)`,

`logD/logR=(3/8+o(1))L/ell^3 -> infinity`.

Hence the source condition `s>beta+2=202` holds for sufficiently large N, and the pointwise geometric defect is

`E_beta=exp(-cL/ell^3)`.

This dominates every fixed logarithmic saving even after multiplying by `R L`, divisor moments, or powers of `log R`, because `log R=ell^3` and `L/ell^3 >> ell^3 + log L`.

## T06 — partner smooth-factor truncation and divisor moments

Independently repeated the G153 Rankin estimate with `H=N^(1/8)`:

`sum_{h>H,P^+(h)<=R}1/h << logR exp(-cL/ell^3)`.

After convolution with `b_R`,

`||nu_R-nu_{R,H}||_1 << N(logR)^2 exp(-cL/ell^3)`.

Also `|nu_{R,H}(n)|<=tau(n)^2` by counting divisor pairs; no false `<=1` truncation bound is used.

For the beta error, Cauchy and the ordinary fourth divisor moment give the sufficient crude estimate

`sum_u tau(u)^2 tau(N-qu)^2 << N log^C N`.

The total small-prime-power weight is at most `pi(R)logQ << R L=N^{o(1)}`, so the beta error is still arbitrary-log negligible.

## T07 — large prime powers and u=1

For `q=p^e>Q=N^(1/16)`,

`sum_{e:p^e>Q}p^-e << 1/Q`.

Therefore the complete large-q class is

`<< N R logR/Q=N^(15/16+o(1))`,

which is `O_A(N/L^A)` for every fixed A.

The forbidden `u=1` endpoint in Route108 has coefficient zero. Removing the corresponding beta-expanded term costs only the total prime-power weight `O(RL)=N^{o(1)}`.

## T08 — actual BV corridor for each (s,h)

Set `t=sh`, `s<=R`, `h<=H`. Then

`X_t=N/t >= N^(7/8)/R`, so `sqrt(X_t)>=N^(7/16)/sqrt(R)`.

For class II, actual modulus

`A=qd/(qd,t) <= qd <= 6QD`.

Choose the fixed prefactor in `D` small enough to absorb `6` and choose the logarithmic exponent `B_*` larger than the one returned by Murty--Vatwani for the requested saving. Then

`A <= sqrt(X_t)/(log X_t)^B`

uniformly for all `s,h,q,d`, because `log X_t asymp L`.

For the rough log packet the modulus is `d/(d,t)`, hence smaller.

This verifies the corridor at the theorem's own inner scale, not only at global N.

## T09 — first concrete defect found: A-only grouping is too coarse

G236.32 defines

`c_A(t)=sum_{q,d: qd/(qd,t)=A} log(base(q)) lambda_d`.

The original inner progression, however, has endpoint determined by `g=(qd,t)`:

`Y=(N-qd)/t=(N-Ag)/t`.

Thus pairs with the same A but different g do not multiply one common partial Möbius sum. The displayed use of `|c_A(t)|` as if all those terms had already been combined is not literally justified.

This is not fatal. Define instead

`c_{A,g}(t)=sum_{q,d: qd=Ag, (Ag,t)=g} log(base(q)) lambda_d`.

Now product `qd=Ag`, residue, and endpoint are fixed within each group.

## T10 — exact multiplicity enumeration, including overlaps

For fixed `z=Ag`, decompose `z=q d` with `q=p^e` a prime power and `d` squarefree.

For each possible base prime `p|z`, the squarefree condition on d forces

`e=v_p(z)` or `e=v_p(z)-1`.

The second case is exactly the overlap `p|d`; no coprimality between q and d is assumed. Hence at most two q-exponents occur for each base p, and

`sum |log p lambda_d| <= 2 sum_{p|z}logp <=2logz`.

Summing over `g|t` gives the required total-variation bound

`sum_{g|t}|c_{A,g}(t)| << L tau(t)`.

This stronger l1 statement is exactly what maximal Möbius-BV needs, and it has the same numerical size as G236's intended coefficient bound.

## T11 — independent finite checker

Created from scratch under the owned directory:

- `outputs/G241/audit_check.py`
- `outputs/G241/audit_check.txt`

It enumerates small prime powers and squarefree sieve divisors without importing G236 code. It checks:

1. the l1 multiplicity bound for every tested `(t,A)`;
2. the overlap of the prime-power base with d;
3. that same A can have several g and hence several endpoints;
4. exact equality of the direct toy main sum and the repaired `(A,g)` regrouping.

Preserved output:

```text
multiplicity L1 bound: PASS (3841 (t,A) groups; max ratio 0.5000)
same-A endpoint variation witness: [(1, 5, 0, 9.166666666666666), (2, 10, 0, 8.333333333333334), (3, 15, 0, 7.5), (6, 30, 0, 5.0)]
direct vs repaired (A,g) regrouping: PASS
overlap example z=12, base p=2 decompositions: [(2, 6), (4, 3)]
```

Finite computation is diagnostic only; the proof is the valuation enumeration in T10.

## T12 — reciprocal aggregation

After repaired grouping, fixed `t=sh` contributes

`<< L tau(t) * [N/(t L^C)]`.

Use

`sum_{s<=R}|mu(s)|tau(s)/s <= prod_{p<=R}(1+2/p) <<(logR)^2`

and

`sum_{P^+(h)<=R}tau(h)/h = prod_{p<=R}(1-1/p)^(-2) <<(logR)^2`.

Hence the complete one-small-prime main term is

`<< N(logR)^4/L^(C-1) = N ell^12/L^(C-1)`.

Spare powers in the requested Murty--Vatwani exponent make this `O_A(N/L^A)`.

No cardinality factor R, Q, or number of smooth h survives.

## T13 — rough logarithmic packet

Repeated the same audit for

`J_R(N)=sum rho_R(x)logx nu_R(N-x)`.

After truncation and beta replacement, the main equation is

`d k+t m=N`.

For fixed `(A,g)`, `d=Ag` is unique. Different g again give different endpoints, so the repaired grouping is the same conceptual fix. There are at most `tau(t)` g-values.

Abel summation against `log(N-tm)` costs `O(L)` because its sup norm plus total variation on the physical interval is O(L). Murty--Vatwani plus the same reciprocal sums therefore gives

`J_R(N)<< N(logR)^4/L^(C-1)`

plus exponentially small truncation/beta errors. Thus `J_R(N)=O_A(N/L^A)`.

## T14 — rho_R Lambda replacement and proper prime powers

`rho_R Lambda` differs from `Lambda` only at prime powers with base `p<=R`. Their total von-Mangoldt mass is at most

`sum_{p<=R} L << R L=N^{o(1)}`.

Since `|nu_R|<=1`, the same bound applies to the correlation error and is `O_A(N/L^A)` for every fixed A.

Proper prime powers with exponent at least two contribute at most the crude `O(N^(1/2)L^2)=o(N/L)`.

Therefore the rough class is exactly

`(Lambda oplus nu_R)(N)+O_A(N/L^A)`

and is equivalent at target scale to the genuine-prime reflection `sum_{p<N}logp nu_R(N-p)`.

## T15 — final hostile verdict before freeze

Survives:

- source-faithful beta pointwise approximation;
- beta depth and support;
- all-residue/maximal Möbius-BV use;
- modulus corridor for every inner length;
- large prime powers, u=1, h-tail and divisor moments;
- reciprocal/polylog main aggregation;
- one-small-prime class arbitrary-log bound;
- rough logarithmic packet arbitrary-log bound;
- rho_R Lambda replacement and proper-prime-power negligibility.

Repair required:

- do not combine different gcd values into one literal `c_A(t)` progression sum; group by `(A,g)` or use the corresponding total variation. The same `L tau(t)` bound holds.

Still open:

`(Lambda oplus nu_R)(N)` and the reflected affine prime--Möbius sums `sum_m mu(m)Lambda(N-qm)`.

Goldbach remains OPEN.

## T16 — files written before final freeze

Task-owned files at this stage:

- `outputs/G241/RESULT.md`
- `outputs/G241/TRACE.md`
- `outputs/G241/audit_check.py`
- `outputs/G241/audit_check.txt`

Final RESULT hash, artifact validation, scoped workspace checks, and durable child completion are appended below after `RESULT.md` is frozen.


## T17 — frozen RESULT hash and final artifact verification

`RESULT.md` was frozen before hashing. Final SHA-256:

```text
19AACAF6BB2BB7AF105C9A1F8B2659D517C29C24CA0EC2CE3672CB722AF6B7A5
```

Final independent checker rerun: PASS.

UTF-8 validation over all four task-owned files passed with zero U+FFFD replacement characters:

- `RESULT.md`
- `TRACE.md`
- `audit_check.py`
- `audit_check.txt`

Scoped Git status showed only:

```text
?? outputs/G241/
```

`git diff --check -- outputs/G241` reported no tracked-file whitespace errors. `secret_scan` on `outputs/G241/*` returned no findings.

`RESULT.md` was not modified after the hash above was computed. No Lean/lake command was run. No push was performed.


## T18 — stale spawn reconciliation and durable completion

The first official `child-complete` call was blocked by a stale child-spawn record:

```text
spawn_9e69f2f4b7b6471b  state=WINDOW_BOUND
```

No prompt was replayed.

Read-only

```text
python -m lws inspect goldbach-g241-260830 --uia --json
```

showed that the G241 durable Local Shell session was active and bound, while no current browser binding was available. Official

```text
python -m lws child-spawn-reconcile spawn_9e69f2f4b7b6471b --json
```

therefore moved the stale spawn to `RECONCILE_REQUIRED` with the explicit warning not to open/send again.

Inspection of LWS's public `Registry.update_child_spawn_attempt` transition table confirmed that

```text
RECONCILE_REQUIRED -> COMPLETED
```

is a legal transition. Because G241 was already executing in the bound durable session, the obsolete spawn fence was terminalized through that API with durable metadata

```text
prompt_replayed=false
reconcile_source=bound-durable-session-current-child-execution
reconciled_existing_execution=true
lsm_session_id=s_3fb57cd4bb1c2ec05cce858e
```

and no browser send/open action.

The official completion command was then retried with the unchanged frozen RESULT hash and succeeded:

```text
child_task_id: goldbach-g241-260830
durable_task_status: completed
completion_ref: outputs/G241/RESULT.md#sha256=19AACAF6BB2BB7AF105C9A1F8B2659D517C29C24CA0EC2CE3672CB722AF6B7A5
generation: 0
protocol_revision: 1
legacy_task_state: COMPLETED
```

`RESULT.md` remained unchanged after hashing. No Lean/lake command was run. No push was performed.
