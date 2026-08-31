# G527 TRACE — blind hostile duplicate of G509 transition anatomy / polylog collar

Date: 2026-08-31  
Durable child: `goldbach-g527-260831`  
Logical session: `s_0ecc89f7aaff8fd920f3228b`  
Active run: `r_ba7d9cd5c936e0d848d6622e`

## T01 — durable setup

User continuation key: `G527`.

Started a fresh Local Shell durable logical session in Goal mode.

The first guessed batch id `goldbach-g527-260830` was absent. The current-date durable child existed and was bound successfully:

```powershell
$env:PYTHONPATH='src'; python -m lws child-bind-session goldbach-g527-260831 --session-id s_0ecc89f7aaff8fd920f3228b
```

Binding returned:

`goldbach-g527-260831 session=s_0ecc89f7aaff8fd920f3228b`.

Write scope: only `outputs/G527`.

Hard constraints retained:

- no Lean/lake;
- no push;
- fixed adversarial Goldbach target `N`;
- preserve signed Mobius / one-count structure;
- keep zero/principal bookkeeping separate;
- freeze blind provisional before unblinding;
- freeze final RESULT read-only, write `RESULT.sha256`, validate scope, durable-complete.

## T02 — task packet and blindness fence

`tasks/G527.md` was classified as binary by the generic file reader because of its encoding/control bytes. It was decoded read-only from raw bytes using PowerShell encoding detection.

Task goal:

- do **not** read G509 RESULT/TRACE, Route223, Route227, or G509-derived synthesis before a frozen provisional;
- start from hostile-certified Route205/216 and Irving's primary proof;
- independently classify endpoint-collar moduli;
- test whether a unique near-giant prime and arbitrary near-lambda cofactor are forced;
- determine whether prime density + average divisor moments reduce printed `N^epsilon` to fixed polylog and delete `r>=N^lambda log^C N`;
- keep equality and bounded-polylog inner collar separate.

`00_RESEARCH_PROTOCOL.md` was read first.

## T03 — blind sources

Before provisional freeze, read only the permitted core sources:

1. `synthesis/PARENT_ROUTE_205_factorable_modulus_Irving_candidate.md`;
2. `synthesis/PARENT_ROUTE_216_integrated_residual_free_U1_after_Route205.md`;
3. Route200/Route125 only for inherited exponent/frequency normalization;
4. primary Irving TeX:
   `outputs/G506/sources/irving_kloost_paper2.tex`.

Also read G471 only as the already-promoted Route205 candidate source to recover the exact exponent algebra; no G509-derived file was touched.

The primary Irving proof audited was the no-maximum bilinear lemma corresponding to Route205's `L=A, M=B, R=P` orientation.

## T04 — blind collar anatomy

Put

\[
\lambda=2\beta-1,
\qquad
\nu=\frac32-2\beta=\frac12-\lambda.
\]
On a compact strict beta substrip,

\[
2\lambda<\nu.
\]

Independent first-crossing proof:

- assume no divisor exponent occurs in a shrinking central interval `(lambda+Delta,nu-Delta)`;
- if every prime factor were below the upper collar, any prime factor above `lambda+Delta` would itself be central;
- hence all remaining prime factors are at most `lambda+Delta`;
- multiplying them until first crossing `lambda+Delta` gives a divisor exponent at most `2lambda+2Delta<nu-Delta`, contradiction.

Thus a near-`nu` prime factor is forced and unique. Its complement lies on the near-`lambda` scale.

A more exact blind proof was then recorded in `PROVISIONAL.md`: for genuine transition moduli, after choosing a lower-collar divisor and classifying prime factors of its complement as small/large, exactly one large prime occurs; the residual small-prime product can be absorbed into an arbitrary near-lambda cofactor.

Key blind conclusion:

\[
q=pr,
\qquad
p\text{ unique prime near }N^\nu,
\qquad
r\text{ arbitrary near }N^\lambda.
\]

No primality/smoothness/second-divisor structure is forced on `r`.

## T05 — blind exact endpoint algebra

Write

\[
r=N^\lambda T,
\qquad
p\asymp N^\nu T^{-1}.
\]

Substitution into Route205's two Irving branches gave exactly

\[
P r p^{1/2}
\asymp
N^{2\beta-1/4}T^{1/2},
\]

\[
P^{1/2}r^{5/4}p^{3/2}
\asymp
N T^{-1/4}.
\]

Hence at equality

\[
E_2(\lambda)=1,
\]
while

\[
E_1(\lambda)=2\beta-1/4<1
\]
with fixed power margin.

Thus the only endpoint-critical branch has exact multiplicative gain

\[
T^{-1/4}.
\]

## T06 — blind proof-level polylog audit

Irving's printed epsilon losses were traced to:

- divisor/phi losses in the incomplete Kloosterman bound;
- `sum_h(h,n)<=H tau(n)` followed by pointwise `tau(n)<=n^epsilon`;
- numerator common-factor decomposition;
- Route216's pointwise `eta_n=N^{o(1)}` shorthand;
- finitely many smooth/dyadic/frequency families.

Blind provisional reasoning:

1. the large reciprocal variable is a forced prime, so retain prime density rather than enlarge to all integers;
2. all fixed-order divisor factors on freely summed variables can be paid by fixed divisor moments;
3. grouped Vaughan coefficient has fixed divisor/log complexity and therefore fixed second moments;
4. the critical endpoint branch can therefore be bounded with a fixed polylog overhead.

This yielded the blind provisional form

\[
\mathcal T(T)
\ll
(\log N)^{K_*}
\left(
N^{2\beta-1/4}T^{1/2}
+NT^{-1/4}
\right).
\]

Consequently `T>=log^C N` is deleted for large enough fixed `C`, while equality and bounded-polylog `T` remain.

## T07 — finite sanity check

A Python exponent-grid stress test was run before unblinding at

`beta=0.565,0.575,0.58`.

It enumerated thousands of central-free exponent partitions. Printed results:

- beta `0.565`: 3029 central-free, 427 transition, 0 violations;
- beta `0.575`: 5326 central-free, 674 transition, 0 violations;
- beta `0.58`: 6905 central-free, 831 transition, 0 violations.

It also printed exact endpoint checks:

- `E2(lambda)=1`;
- first-branch gaps approximately `0.115`, `0.10`, `0.0933` for representative strict beta values;
- `T` dependence `+1/2` and `-1/4` on the two branches.

The tool marked the call timed out after about 64 seconds despite printing the completed requested counts. No file was written and this finite computation is not used as proof.

## T08 — blind provisional freeze

Created

`outputs/G527/PROVISIONAL.md`

containing the independent blind anatomy, endpoint algebra, proof-level divisor-moment argument, polylog deletion, and survivor split.

Before opening any blinded sibling/synthesis, marked it read-only:

`Attributes = ReadOnly, Archive`.

Frozen SHA-256:

`193DD9465BBCF6AE49D26E524AE9E211DFE05246D94B120B19DFE4E2DCA2730F`.

The frozen file was not modified after unblinding.

## T09 — unblind comparison

Only after T08, opened:

- `outputs/G509/RESULT.md`;
- `outputs/G509/TRACE.md`;
- `synthesis/PARENT_ROUTE_223_candidate_U1_transition_polylog_collar.md`;
- `synthesis/PARENT_ROUTE_227_reopened_wave19_live_frontier.md`.

The core blind results matched:

- exact near-giant prime anatomy;
- arbitrary near-lambda cofactor;
- critical `Z^(-1/4)` slope;
- fixed-polylog proof overhead;
- deletion above `N^lambda log^C N`;
- equality and bounded-polylog inner collar remain.

Route227 explicitly listed G509 transition polylog collar as awaiting a dedicated blind/source duplicate. G527 is that gate.

## T10 — source-level prime-density check

G509's stronger prime-sensitive branch was independently checked from Irving's proof.

After fixing the small reciprocal variable and applying Cauchy:

- diagonal prime count is `O(G/log G)`, yielding `1/sqrt(log G)` after square root;
- the square-root Kloosterman contribution uses a pair of giant primes, giving pair count `O(G^2/log^2 G)` and hence a full `1/log G` in the critical branch.

This reproduces G509's prime-sensitive skeleton

\[
\frac{P R G^{1/2}}{(\log G)^{1/2}}
+
\frac{P^{1/2}R^{5/4}G^{3/2}}{\log G}.
\]

The positive Route125 lift logarithm cancels the forced giant-prime density logarithm on the critical branch; any residual finite logarithms are absorbed in `(log N)^C0`.

## T11 — grouped Vaughan moment check

Opened `outputs/G484/RESULT.md` post-freeze.

It gives the exact grouped coefficient

\[
\eta_n
=\sum_{d\ell k=n}\mu(d)\Lambda(\ell)c(k)
\]
with

\[
|\eta_n|\ll\tau_3(n)(\log N)^{O(1)}.
\]

Therefore standard fixed divisor moments give

\[
\sum_{n\sim P}|\eta_n|^2
\ll P(\log N)^K
\]
for fixed `K`. This validates the weighted outer-Cauchy replacement needed for a fixed-polylog Irving reproof.

## T12 — numerator-gcd hostile repair

This is the only substantive wording difference with G509.

G509 says the final numerator-coprimality epsilon source disappears on the primitive packet. But Route216/G484 Section 6.2 explicitly says nonzero material frequencies have arbitrary numerator `K=Nh`, and Irving's common-factor decomposition remains part of the legal proof. Hence “disappears” is too strong.

The positive theorem survives more robustly.

Irving's common-factor removal writes

\[
(l,K)=u,
\qquad
(m,K/u)=v,
\]
so the critical second branch becomes

\[
Q^{1/2}(L/u)^{5/4}(M/v)^{3/2}
=
Q^{1/2}L^{5/4}M^{3/2}u^{-5/4}v^{-3/2}.
\]

Therefore all numerator-gcd states on the critical branch cost at most

\[
\sum_{u\ge1}u^{-5/4}
\sum_{v\ge1}v^{-3/2}
=
\zeta(5/4)\zeta(3/2),
\]
a finite absolute constant, uniformly in adversarial `K=Nh`.

The first branch has weaker gcd decay but already carries a fixed power saving, so an inherited subpower loss is harmless there.

Thus arbitrary numerator layers do not reintroduce a superpolylog critical loss. This repairs G509's wording without changing its collar conclusion.

## T13 — final theorem and survivor

For some fixed `C0,c_beta>0`, the complete selected Route205/216 transition nonzero-frequency packet satisfies

\[
\mathcal T_{crit}(Z)
\ll
N Z^{-1/4}(\log N)^{C_0}
+N^{1-c_\beta}.
\]

Hence, for

\[
C_1=4(C_0+2),
\]
all transition moduli with

\[
r\ge N^\lambda(\log N)^{C_1}
\]
are `o(N/log N)`.

The live transition nucleus is

\[
q=pr,
\quad
p=N^{\nu+O((\log\log N)/\log N)}\text{ prime},
\quad
1\le r/N^\lambda\le(\log N)^{C_1},
\]
plus exact equality.

The strict structural core `p>=N^nu, r<=N^lambda` remains separate.

A sufficient next theorem is

\[
\mathcal T_{inner}(Z)
\ll
\frac{N Z^{-1/4}}{(\log N)^{1+\eta}}
\]
uniformly on the bounded-polylog inner collar.

## T14 — claim classification

- exact shrinking-collar `q=pr` anatomy: **proved_lemma / blind duplicated**;
- unique giant prime: **proved_lemma**;
- arbitrary cofactor internal structure: **proved_lemma via exact converse**;
- critical endpoint exponent `1-delta/4`: **proved algebraic identity**;
- prime-density `1/log G` on critical branch: **proved by source-level Cauchy pair count**;
- grouped Vaughan fixed polylog moment: **proved from fixed divisor/log complexity + standard divisor moments**;
- numerator-gcd layers disappear: **refuted as wording; unnecessary**;
- numerator-gcd critical total is bounded via `u^-5/4 v^-3/2`: **proved_lemma**;
- polylog collar deletion: **hostile duplicate PASS**;
- exact equality deletion: **open**;
- bounded-polylog inner collar: **open**;
- whole U1 / Goldbach: **open**.

## T15 — final write discipline

Mathematical files created only under `outputs/G527`:

- `PROVISIONAL.md` — read-only blind freeze;
- `RESULT.md` — final hostile duplicate result;
- `TRACE.md` — this trace;
- `RESULT.sha256` — to be created after final RESULT freeze.

No shared synthesis file was edited. No Lean/lake command was run. No push was performed.

Final RESULT hash, read-only status, scope validation, and LWS durable completion are recorded after the immutable result freeze.

## T16 — immutable result freeze and scope validation

Final `RESULT.md` is read-only. `PROVISIONAL.md` remains read-only from the blind freeze.

Final immutable `RESULT.md` SHA-256:

`782B1549D5A37C38FE7FD8E9E8C186A3BC43CD4E6A8843BEC8F2D9AA3159F0BD`

`RESULT.sha256` contains the same digest and filename.

Scoped `git status --short -- outputs/G527` reports only the new untracked child directory. The workspace also contains unrelated sibling/parent untracked output directories (`G522`, `G523`, `G524`, `G525`, `G526`, `G528`, `G530`, `G532`, `G535`, `G536`, `G538`, `G539`, `G541`, `PARENT`); G527 did not write or modify those paths.

The final result hash was rechecked after the scope audit and remained unchanged. No shared synthesis/source file was modified. No Lean/lake command was run. No push was performed.

## T17 — durable completion verification

LWS `child-complete` returned `durable_task_status=completed` for `goldbach-g527-260831`, generation `0`, with completion reference

`outputs/G527/RESULT.md#sha256=782B1549D5A37C38FE7FD8E9E8C186A3BC43CD4E6A8843BEC8F2D9AA3159F0BD`.

A post-completion SHA-256 recheck of the immutable `RESULT.md` is recorded below and must equal the completion reference.

Post-completion `RESULT.md` SHA-256 recheck:

`782B1549D5A37C38FE7FD8E9E8C186A3BC43CD4E6A8843BEC8F2D9AA3159F0BD`

Hash matches the durable completion reference exactly.
