# G772 TRACE — explicit beta=4/7 logarithmic Vaughan–Irving endpoint audit

Date: 2026-09-01  
Durable child: `goldbach-g772-260901`  
Logical session: `s_8c6415388a5c9128fc932dd0`

## T00 — protocol, task, durable session

Read directly:

- `00_RESEARCH_PROTOCOL.md`, SHA-256 `67fac6d6ac80dd8ba8158a0b240474d182701bcbe4b7fbc4e40ee5d4687e7ad3`;
- `tasks/G772.md`, SHA-256 `991c85295be00b7fec45b978163d314fc87f8b4b251e9ee0f53c17b75d6b7139`.

Write fence: only `outputs/G772/`. No Lean/lake. No push. Fixed adversarial even `N` throughout.

Created Local Shell durable logical session `s_8c6415388a5c9128fc932dd0`, enabled Goal mode, and bound the LWS child record `goldbach-g772-260901` to that session.

G721 is explicitly treated as **candidate only**, per the G772 task.

## T01 — candidate and frozen context

Read and hash-validated:

- G721 candidate `RESULT.md`, hash `921b216b9b0b68bca7a15799c535db3a338041b9f7cdac729deb9d73d75d80f4`; stored `RESULT.sha256` matches;
- Route370 candidate synthesis;
- Route291 hostile-certified prescribed-window density hierarchy, hash `d6eba859159655b9aef5df38c9c175a18a751f3367aa1fc9422dc906f17a18e2`;
- Route301 hostile-certified restoration ledger, hash `a4ab7bbfc7d9932fccb6975177ac4d176247ec023b1a7c6227792cc0123ebf38`;
- Route315 hostile-certified positivity-only J=8/J=7 boundary;
- Route335 hostile-certified signed-linear target;
- G673 exact root-number/centered reciprocal kernel, hash `d6d3512db4b8eee38a91c421b6ba19d92fbe327687a1edaf0e4a7bfefaac376e`.

Critical frozen inputs:

\[
W_{\mathcal R_7}\ll R L^{-7+o(1)},
\]

\[
B_{\rm lin,eq}\le3,
\]

and

\[
K_n(x)=e_n(-Nx)+\frac1{n-1}.
\]

Route301 explicitly says the concrete smooth/material/frequency/gcd restoration has no additional fixed logarithmic exponent beyond its stated budget.

## T02 — primary Irving source

Read directly:

`outputs/G483/sources/irving-src/kloost_paper2.tex`,

SHA-256 `23b836b587bc53733baa04a97f37615cf9c96ad5095e58e7e00642f9ca2f4c8e`.

Inspected source lines covering:

- the short incomplete Kloosterman lemma;
- Cayley/divisor estimates;
- fixed-numerator Type-II lemma `typeiinomax` and its proof;
- Type-I lemma `typei`;
- Vaughan reduction;
- fixed-numerator theorem proof.

Key adversarial finding: Irving's displayed `(aQ)^epsilon` is not usable as a black box at a power-critical endpoint. The proof shows where it comes from: divisor factors in the incomplete Kloosterman completion, the gcd sum `sum_h (h,n)`, and a crude factorisation count for the numerator `a`.

Therefore G772 must replay the source proof in the log-critical collar.

## T03 — primary Fouvry–Shparlinski source

Read directly:

`outputs/G687/fs2011.txt`,

SHA-256 `ee518550a217e35647e0a74e8b1dcc57aca96c1b70573013e2d4626e420f9bf6`.

Checked:

- Lemma 2.1: explicit incomplete Kloosterman–Ramanujan bound, with `tau(q)`, gcd divisor and `log(2q)` factors displayed;
- Vaughan decomposition (their equation (3.4));
- explicit `|beta_m|<=tau(m)` statement;
- §3.3 W4 calculation, where Cauchy plus `sum tau(m)^2 << M L^3` produces a displayed amplitude loss `L^{5/2}`.

This is used as primary-source proof-level bookkeeping, not as a final black-box theorem for the G772 geometry.

## T04 — exact endpoint powers

At `beta=4/7`:

\[
\lambda=2\beta-1=1/7,
\qquad
\nu=3/2-2\beta=5/14,
\]

\[
P=N^{4/7},\quad R=N^{1/7},\quad G=N^{5/14},\quad H=N^{1/14}.
\]

The Type-I dangerous power is exactly

\[
P^{3/2}R=N.
\]

For Type II with `theta=lambda+delta`,

\[
1-E_1=(\nu-\theta)/2,
\qquad
1-E_2=\delta/4.
\]

At the largest allowed smaller factor `delta=nu/2`, the first branch still has fixed margin `1/56`; only `E2` is critical as `delta->0`.

These identities were independently checked in `CHECKER.py`.

## T05 — logarithmic Vaughan choice

Choose the balanced logarithmic parameter

\[
U=V=L^{14/5}.
\]

This is legal because `U<G^{1/3}` for sufficiently large `N`.

A fixed-power `U=N^eta` cannot close the endpoint: Type I becomes `N^{1+eta}`. Thus an exact endpoint theorem necessarily uses a logarithmic/subpower Vaughan parameter and must re-audit the lower Type-II edge.

## T06 — Type-I source replay

After overlap promotion, genuine Type-I pieces have a small synthetic factor `d<=U`; group `ell=rd`.

Endpoint inequalities:

\[
\ell\ll R U<P,
\qquad
m\asymp G/d<P.
\]

Therefore every active hard prime `n~P` is automatically coprime to `ell*m`.

The numerator is `a=Nh`. Since `n>>h`, an active `n` cannot divide `h`; if `n|N`, G673 makes the nonprincipal centered reciprocal component exactly zero. Hence `(a,n)=1` on the active Type-I family.

For prime hard modulus, Fouvry–Shparlinski Lemma 2.1 gives incomplete Kloosterman remainder `<<n^(1/2) log n`. Summing over hard primes uses `pi(2P)-pi(P)<<P/log P`, so the source completion log cancels the hard-prime counting log and the total critical source scale is `P^(3/2)` with no fixed positive log.

Prescribed-seven-window one-count is kept in `l1`:

\[
\sum_r|a_r|\ll R L^{-7+o(1)}.
\]

Deterministic one-count gives

\[
\sum_\ell|A_\ell|
\le\sum_r|a_r|\sum_{d\le U}|c_d|.
\]

Worst small-factor mass is `U L^{o(1)}`. In W3, `log m~log G` cancels the outside `1/log G`; W2 is better because its small log is only `log U`.

Raw Type I:

\[
N U L^{-7+o(1)}.
\]

After Route301 `L^3` restoration and `U=L^(14/5)`:

\[
N L^{-6/5+o(1)}.
\]

## T07 — Type-II lower edge must be re-opened

With logarithmic U, one cannot cite G721's fixed-power Type-II conclusion unchanged.

Let `s` be the smaller synthetic factor, `s>=U`, and group `ell=rs`. The dangerous Irving branch saves exactly

\[
s^{-1/4}.
\]

At the lower edge:

\[
s^{-1/4}\le U^{-1/4}=L^{-7/10}.
\]

The companion Irving branch has fixed `N^{-1/56}` margin.

## T08 — explicit Type-II divisor/gcd bookkeeping

The printed Irving epsilon was expanded only where needed.

Edge structural facts:

- `r` is squarefree with exactly seven prime factors, so `tau(r)=128`;
- for `s<=L^B`, `tau(rs)=L^{o(1)}`;
- the Vaughan coefficient obeys `|beta_m|<=tau(m)`;
- primary Fouvry–Shparlinski explicitly uses `sum tau(m)^2 << M L^3` and obtains an amplitude `L^(5/2)` divisor/Vaughan cost in the analogous W4 calculation;
- `sum tau(m^2) << M L^2` controls the Irving gcd average after divisor expansion.

For the fixed numerator `a=Nh`, avoid Irving's crude `O(a^epsilon)` factorisation count. Expand common divisors by incidence. Reciprocal divisor sums satisfy

\[
\sum_{d|a}1/d
\le\prod_{p|a}(1-1/p)^{-1}
=L^{o(1)},
\]

so fixed-target numerator divisibility does not force a positive fixed log exponent.

A second adversarial pass keeps both the Vaughan coefficient `|beta_m|<=tau(m)` and the incomplete-Kloosterman completion factor explicit. The two m-variables contribute `L^{6+o(1)}` inside `W1(l)^2` via `sum tau(m)^2 << M L^3`; the single completion logarithm raises this to `L^{7+o(1)}`. The common-gcd divisor layers are summable without another fixed logarithmic exponent, and on the critical second Irving branch the numerator factorisation layers carry convergent weights `u^{-5/4}v^{-3/2}`. Therefore the conservative amplitude-level budget is

\[
L^{7/2+o(1)}.
\]

This is deliberately one full logarithm more conservative than the explicit `L^(5/2)` Fouvry–Shparlinski comparison. No `N^epsilon` remains in the critical collar.

For larger `s`, the exact `s^{-1/4}` gain absorbs the residual `s^{o(1)}` divisor growth; once `s` is a fixed power of N, the original fixed-epsilon G721 Type-II argument becomes legal again.

## T09 — Type-II final log ledger

Prescribed residual density stays visible as `L^{-7+o(1)}` in the outer `l1` coefficient. The `Lambda/log G` normalization creates no positive fixed log exponent.

Worst restored lower edge:

\[
N\cdot L^{-7}\cdot L^3\cdot L^{7/2}\cdot L^{-7/10+o(1)}
=
N L^{-6/5+o(1)}.
\]

This is strictly below `N/L`.

Near the lower edge there are only `O(log log N)=L^{o(1)}` synthetic-factor dyadic cells. Above a large fixed polylog threshold, the `s^{-1/4}` gain absorbs ordinary scale entropy; fixed-power cells are already safe. Thus no extra fixed `+1` dyadic exponent is charged to the critical collar.

## T10 — centering and prime powers

Principal-centering correction `1/(n-1)` remains fixed-power small, at most `N^(1/2)L^O(1)` on the inherited packet.

Proper powers introduced by `Lambda/log` have exponent

\[
\beta+\lambda+\nu/2=25/28<1.
\]

Both are negligible compared with `N/L`.

No Möbius/kappa/root-number sign is reused after a positive norm. No target average is introduced.

## T11 — diagnostic checker

Created and ran:

- `outputs/G772/CHECKER.py`;
- `outputs/G772/CHECKER.txt`.

It verifies with exact rational arithmetic:

- `lambda=1/7`, `nu=5/14`;
- Type-I endpoint exponent `1`;
- Type-II `E1(0)=25/28`, `E2(0)=1`;
- worst E1 deficit `1/56`;
- `U=L^(14/5)` gives Type-II lower-edge log gain `-7/10`;
- restored Type-I log exponent `-6/5`;
- restored Type-II log exponent `-6/5`;
- proper-power exponent `25/28`.

Current output ends with `ALL_G772_LEDGER_CHECKS_PASSED`.

## T12 — final classification

Endpoint result inside the G721 architecture:

\[
|\mathcal U^{eq}_{J=7,\beta=4/7}(N)|
\ll N L^{-6/5+o(1)}+N^{1-c}L^{O(1)}
=o(N/L).
\]

This deletes the exact boundary line `beta=4/7` at **candidate** level and changes the Route370 survivor from

\[
4/7\le\beta<7/12
\]

to

\[
4/7<\beta<7/12.
\]

The result is not hostile-certified because:

1. G721 remains a candidate architecture rather than an independently audited theorem;
2. G772's `L^{7/2+o(1)}` weighted Irving edge replay is a new proof-level lemma and should receive an independent hostile/source audit before promotion.

For any fixed `beta>4/7`, the G721 Type-I branch is supercritical by the positive N-power `(7 beta-4)/2`; G772 provides no extension there.

Goldbach remains OPEN.

## T13 — final pre-freeze validation

After the second adversarial correction, the final maintained ledger is `U=V=L^(14/5)`, Type-II source/divisor/completion budget `L^(7/2+o(1))`, and restored exponent `-6/5` on both critical branches.

Final pre-freeze checks passed:

- `python outputs/G772/CHECKER.py`: `ALL_G772_LEDGER_CHECKS_PASSED`;
- `python -m py_compile outputs/G772/CHECKER.py`: PASS;
- `RESULT.md` and `TRACE.md`: valid UTF-8 with no replacement characters;
- placeholder scan: zero findings;
- stale old-ledger scan: zero findings;
- `git diff --check -- outputs/G772`: PASS;
- task-scoped secret scan: zero findings;
- claim guard scan: no hostile-certified/Goldbach-proof overclaim.

The final RESULT hash/read-only freeze and durable child completion are recorded below after they occur.

## T14 — freeze record

Final `RESULT.md` SHA-256:

`df7d0a61edba703fde1f6449c13092e317f1447d671d70e05d6155f723d0df4b`

`RESULT.sha256` was written with exactly this value. `RESULT.md` was then frozen read-only; the verified attributes are `ReadOnly, Archive`, and a post-freeze SHA-256 recomputation matched the sidecar exactly.

## T15 — durable completion

Post-freeze validation re-ran the exact checker, hash/sidecar check, read-only check, scoped `git diff --check`, task-scoped secret scan and artifact inventory; all passed.

LWS durable child `goldbach-g772-260901` was completed with completion reference

`df7d0a61edba703fde1f6449c13092e317f1447d671d70e05d6155f723d0df4b`.

LWS returned `durable_task_status: completed` and legacy state `COMPLETED`.
