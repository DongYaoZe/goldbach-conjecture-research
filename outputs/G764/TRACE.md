# G764 TRACE

Date: 2026-09-01
Task: exact support-level bridge from Li–Liu semiprimes to Route135/BC components.
Durable label: `goldbach-g764-260901`
Logical session: `s_984b0643bd02e1e3fbbcff74`

## T00 — protocol and task intake

Read `tasks/G764.md` and `00_RESEARCH_PROTOCOL.md` before substantive mathematics. Enforced throughout:

- fixed adversarial even `N`;
- no target averaging;
- preserve physical Möbius/kappa signs and one-count structure;
- no Lean/lake;
- no push;
- write only under `outputs/G764`;
- unfinished siblings may be read only as provisional evidence and cannot support a positive claim.

Started a durable Goal-mode logical session and a four-step plan: source audit; literal support/weight map; hostile theorem-interface stress test; output/freeze/hash/completion.

## T01 — Li–Liu primary source

Read directly:

`outputs/G751/primary/v2/1+1.9v2.tex`

SHA-256:

`819995667a2bd1246bf489b11f398b4694323ea6fdd400c83d51a497c0e33283`.

Primary facts extracted:

1. `D_{1,a}(N)` counts `N=p+rq`, with `p,q` prime and `r=1` or prime, `r<=q^(a-1)`.
2. Theorem 1.1: `D_{1,1.9}(N)>0.0004 C(N)N/log^2N` for sufficiently large even `N`.
3. `A={N-p:p<(1-eps)N}`, so every complement used in the certificate is `>eps N`.
4. Proposition 4.1 pointwise weight
   `1_{P^->=N^alpha} - 1_{Omega=2,P^->=N^tau} + 1_{Omega>=3,P^->=N^tau} - 1_{Omega>=3,P^->=N^alpha}`.
5. It equals `+1` exactly on prime complements and on semiprimes with `N^alpha<=r<N^tau`.
6. At `a=1.9`, optimized values are `alpha=4/53`, `beta=4/33`, `gamma=3/11`, `tau=9/19-eps`.
7. Proposition 4.3 final one-sided certificate:
   `4D >= 3G1+G2-4G3-G4-G5+G6+G7-2G8-G9-G10-G11-G12+O(N^(1-alpha))`.
8. Positive `G_i` require lower-sieve direction; negative `G_i` require upper-sieve/switching direction.
9. `G3` begins exactly at the physical extracted-prime threshold `N^(9/19-eps)` and its main integral is `8 int_{9/19}^{1/2}du/[u(1-u)]`.

No sibling result was needed for these facts.

## T02 — project coordinate chain

Read and independently hashed:

- Route116 — `b0715d4554c9390c11117c47ca9dffd92c1b09c20881475ea467eb0667e0a952`.
- Route118 — `39d2753d51674a508fdf45cc87417fda1809d127184a74589e9663020730401f`.
- Route121 — `821b316fb705ba603c24aab7bad33fd54ee7635d54fbe5ac47df1e783866e871`.
- Route125 — `353b9bb5db297026a632df367fc4c7d6c4829ac9a7f8602ca799938e681ba085`.
- Route135 — `024cd34b8d0c0bffa2161c9d5b1d18cc1ae04ae22444fe38c212a4cfdd38c153`.

Exact chain reconstructed:

`Route116:`
`P_R(N)=(Lambda oplus nu_R)(N)`, `nu_R(y)=mu(y)1_{s_R(y)<=R}`.

`Route118:` after selector compression and expanding `Lambda=mu*log`, the q=1 affine core is of the form `sum_{dk+y=N}mu(d)mu(y)log k`.

`Route121:` renaming gives `sum_{ab+y=N}mu(a)mu(y)log b`.

`Route125:` exact log lift
`mu(y)=-(1/log y) sum_{mf=y}(mu*mu)(m)log f`, hence
`-sum_{ab+mf=N}mu(a)kappa(m) log b log f/log(mf) W`.
After `g=(a,m)`, Poisson produces a reciprocal Kloosterman-fraction phase and frequency length `H~AM/(gN)`.

`Route135:` complete smooth-box deletion only in central/macroscopic first-share geometry, including condition `A>=sqrt(N)L^{-B0}`, and only inside strict BC polygon. At `A~sqrt N`, complete deletion reaches `M<N^(10/19-delta)`; boundary and large-M/short-f exterior remain outside the theorem.

## T03 — Bettin–Chandee primary theorem check

Read directly:

`outputs/G55/bettin_chandee_primary.tex`

SHA-256:

`6df1439b3e777a73d62134b432490b55bb6210cdfecc280fd6c07d09803c039e`.

Theorem 1 (`thm:boundTri`) is a trilinear Kloosterman-fraction bound for arbitrary dyadic coefficient sequences in

`B(M,N,A)=sum alpha_m beta_n nu_a e(theta a bar(m)/n)`, `theta !=0`.

This primary check confirms it is a transformed signed exponential-sum engine, not a theorem about a positive semiprime subset.

## T04 — physical Li–Liu corridor algebra

For genuine semiprime `y=rq`, `r<q`, `a=1.9` gives

`r<=q^(9/10)`.

Algebra:

`r^10<=q^9`
iff `r^19<=(rq)^9`
iff `r<=y^(9/19)`;
then `q=y/r>=y^(10/19)`.

Since the source complement is `y>eps N`, this gives the macroscopic N-scale corridor up to `N^{o(1)}` factors.

Important distinction recorded: Proposition 4.1's positively certified semiprime branch further imposes `r>=N^(4/53)`.

## T05 — exact overlap with Route116

On the Proposition-4.1 semiprime branch, both `r,q` exceed the subpower `R`. Hence `s_R(rq)=1` and `nu_R(rq)=mu(rq)=+1`.

Therefore each such Li–Liu physical semiprime tuple contributes positively to the Route116 hard face after inserting `Lambda(p)`:

`Lambda(p)nu_R(rq)=log p`.

This is an exact pre-transform support bridge.

## T06 — first-share tuplewise map

Specialize Route121/125 first additive share `ab` to the physical Li–Liu prime `p`.

`Lambda(p)=sum_{ab=p}mu(a)log b`.

Since `p` is prime:

- `(a,b)=(1,p)` gives `+log p`;
- `(a,b)=(p,1)` gives zero.

Hence the only nonzero tuplewise project placement is `a=1`, i.e. `A=1`.

Route135 requires central `A>=sqrt(N)L^{-B0}`. Thus central Route135 boxes are not positive sub-boxes of Li–Liu prime representations. This is a literal support obstruction, not an exponent comparison.

Additional diagnostic: `H~AM/(gN)` becomes `H~M/N<1` on the literal `A=1,g=1` specialization, so the nonzero BC frequency mechanism responsible for the central `10/19` frontier does not arise there. No claim was made that the remaining endpoint/zero object is small.

## T07 — exact semiprime log-lift map

Let `kappa=mu*mu`. For distinct primes `r,q`:

`kappa(1)=1`, `kappa(r)=kappa(q)=-2`, `kappa(rq)=4`.

Apply Route125 exactly:

`mu(rq)=-(1/log(rq)) sum_{mf=rq} kappa(m)log f`.

Nonzero placements:

- `(m,f)=(1,rq)`: `-1`;
- `(m,f)=(r,q)`: `+2log q/log(rq)`;
- `(m,f)=(q,r)`: `+2log r/log(rq)`;
- `(rq,1)`: zero.

The three nonzero weights sum to `+1` exactly. Multiplication by prime-side `log p` preserves the same decomposition of the physical `+log p` atom.

This establishes that the log lift is one-to-many. There is no legal variable rename `M=q` or `M=r` for the physical semiprime as a whole.

## T08 — hostile Route135 scope test

Map the three second-share placements to Li–Liu exponent geometry:

- `m=r` is below `N^(9/19+o)`;
- `m=q` is above `N^(10/19+o)`;
- `m=1` is its own negative placement.

Route135 at central `A~sqrt N` only closes strict `M<N^(10/19-delta)`. Thus the mandatory `m=q,f=r` placement lies in the theorem's named exterior.

Its coefficient `2log r/log(rq)` is not power-small. At the boundary exponents `(9/19,10/19)` it tends to `18/19`.

Therefore deleting/estimating only `m=r` changes the exact physical semiprime weight.

## T09 — Li–Liu sieve-weight compatibility test

Reconstructed the later `G1...G12` certificate and recorded the coefficient vector

`(+3,+1,-4,-1,-1,+1,+1,-2,-1,-1,-1,-1)`.

Checked from the primary source that positive terms are used with lower-sieve estimates and negative terms with upper/switching estimates. This gives a second theorem-interface obstruction: a small signed Route135 box cannot be substituted after the branch merge unless an exact identity or correctly oriented inequality is proved for the named Li–Liu term.

No physical project sign was reused after an absolute-value/positive-sieve step.

## T10 — provisional sibling comparison after independent derivation

Only after T01–T09 were complete, inspected `outputs/G759/RESULT.md` and `outputs/G760/RESULT.md`.

At inspection time neither had `RESULT.sha256`/read-only frozen status, so both were classified **PROVISIONAL** under the task protocol. Their conclusions independently agreed with the already-derived G764 facts (non-identical `10/19` variables, three log-lift placements, first-share central mismatch, branch merge), but no G764 proof claim depends on them.

G761–G763 had no usable finalized result at that point and were not used.

## T11 — final mathematical verdict

The exact literal map is:

`(p,r,q) -> (a,b)=(1,p)` and second-share placements
`(m,f)=(1,rq),(r,q),(q,r)`
with weights
`log p * (-1, 2log q/log(rq), 2log r/log(rq))`.

This gives a precise obstruction certificate:

1. first-share central support absent;
2. second-share M coordinate non-unique;
3. mandatory large-M exterior term survives with fixed-proportion coefficient;
4. Route135 is signed whole-box control, not positive sector control;
5. Li–Liu's final sieve is one-sided after branch labels merge;
6. log-weight/count normalization and endpoints would still have to be restored.

Hence no theorem-level Route135/BC deletion of the Li–Liu positive semiprime branch exists from current certified results. Goldbach remains OPEN.

## T12 — completion checklist before freeze

Planned terminal checks after final file write:

- strict UTF-8/control/trailing-whitespace scan;
- `git diff --check -- outputs/G764`;
- scoped `git status --short -- outputs/G764`;
- Local Shell MCP secret scan over `outputs/G764/**`;
- freeze `RESULT.md` read-only;
- write `RESULT.sha256` and reverify the digest;
- finish Goal plan and durable session.

No Lean/lake command was run. No push or commit was performed.


## T13 — validation, freeze, and hash

Pre-freeze validation results:

- strict UTF-8 decode: PASS;
- NUL/replacement-character scan: PASS;
- tab/trailing-whitespace scan: PASS;
- display-math delimiter balance: PASS;
- scoped `git status --short -- outputs/G764`: only `?? outputs/G764/`;
- scoped `git diff --check -- outputs/G764`: PASS;
- Local Shell MCP `secret_scan` on `outputs/G764/**`: zero findings.

The first invocation of the local validation helper had a Python f-string syntax error inside the helper itself; it wrote no project file. The corrected validator immediately reran and passed both `RESULT.md` and `TRACE.md`.

`RESULT.md` was then finalized and marked Windows read-only. Its SHA-256 is

`f30e14866d09c0f956ac5256424cbee862a1b1ec7fb8ae9ba6dc574b429e55df`.

`RESULT.sha256` was written as the matching sidecar. `RESULT.md` is not modified after this checkpoint.

Final hash/read-only/scope/secret verification and durable completion follow without changing the mathematical result.


## T14 — durable completion

Bound LWS child task `goldbach-g764-260901` to logical session `s_984b0643bd02e1e3fbbcff74`.

Executed durable completion with

`completion_ref = sha256:f30e14866d09c0f956ac5256424cbee862a1b1ec7fb8ae9ba6dc574b429e55df`.

LWS returned:

- `durable_task_status: completed`;
- `legacy_task_state: COMPLETED`;
- generation `0`, protocol revision `1`.

Frozen `RESULT.md` was not modified. Goldbach remains OPEN.
