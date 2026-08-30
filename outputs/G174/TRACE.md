# G174 TRACE — Banks–Shparlinski 2026 versus Route090

Date: 2026-08-29  
Durable child: `goldbach-g174-260829`  
Logical session: `s_db72f6b720df3b4df54f0908`  
Active run: `r_f62fc6dd6fca89e0722bc7ea`

## 0. Protocol / durable-session actions

Started a **new** Local Shell MCP logical session in Goal mode and bound it from the LWS repository with

```powershell
$env:PYTHONPATH='src'; python -m lws child-bind-session goldbach-g174-260829 --session-id s_db72f6b720df3b4df54f0908
```

Binding returned

```text
goldbach-g174-260829 session=s_db72f6b720df3b4df54f0908
```

A Goal plan was created with five steps: bind, read, audit, write, finalize.

Hard constraints followed:

- project writes confined to `outputs/G174/`;
- no shared synthesis/audit-log edits;
- no Lean/lake invocation;
- no push/reset/rebase/clean;
- primary source theorem text read directly rather than inferred from the abstract.

`outputs/G174/` did not exist before this task and was created explicitly before writing `RESULT.md` and `TRACE.md`.

## 1. Local sources read and hashes

Protocol/task:

- `67fac6d6ac80dd8ba8158a0b240474d182701bcbe4b7fbc4e40ee5d4687e7ad3`  `00_RESEARCH_PROTOCOL.md`
- `c9fd268659c27010a8d546e9def91665f1ec969b778f06fb5dfbf70af879abe3`  `tasks/G174.md`

Required routes:

- `741e96f37a5a77c9107f5be92b237b24f8bf23e248013ada9e54f3c25057c55f`  Route085
- `0d94e1659f8dac15ff571454916a800c0b46fccc340c921f2c9d831caa29d864`  Route086
- `2362b63ac798318b0e6d64761c437e41111e69d5d93c9619b9f44b3e8bb05a9e`  Route089
- `7a01b322984d3dd808ff9b10e51e7f050031274813b412c5ed9716b9a79f0f2b`  Route090
- `128caf4a9645969dd7a3d75da0d3c511c21621f76d4bdf28b82a23435d2419e1`  Route093

Required prior audit results:

- `40558bd359d09337c83da71816cfb6a5f3c5aa03b8841d5bb59d684a7718681d`  G162 RESULT
- `08b85fdca345df4623a34fb1f8c5277822b6f23ce23b4a92d480b608c5e6bf74`  G167 RESULT
- `1e9c7cd4af179a5a2685fa75aafed42f52fee3ac536ad3b349f38fabe040ec77`  G168 RESULT
- `609be6eff28b0e6ba3056bf9b2b75dba28d99ea7a5101ab34607059db59ab92a`  G169 RESULT

The corresponding G162/G167/G168/G169 `TRACE.md` files were also read in full.

## 2. Primary Banks–Shparlinski source verification

Primary source:

William D. Banks and Igor E. Shparlinski, *Multiple sums with the Möbius function*.

### Current publication metadata

Crossref DOI metadata was queried directly and returned:

- journal: *The Quarterly Journal of Mathematics*;
- volume: 77;
- issue: 1;
- pages: 109–127;
- published: 2026-01-16;
- DOI: `10.1093/qmath/haaf049`.

The Oxford DOI landing page redirected to the expected QJM article but was protected by a browser challenge. I did not treat the challenge page as theorem evidence.

### Primary theorem text

Read the complete arXiv HTML primary text at

`https://arxiv.org/html/2506.08787`

which identifies `arXiv:2506.08787v1 [math.NT] 10 Jun 2025` and contains the full theorem statements, proofs and applications. The fetched UTF-8 HTML body had SHA-256

`1625cf8c7f0fd39e5e39d397a3fa3ae3acfef19bf25eef747074d886d910dfd3`

at this audit.

The specific primary portions read were:

- setup (1.4)–(1.6);
- Theorem 2.1;
- Theorem 2.2;
- Conjecture 2.3;
- Theorem 2.4;
- Conjecture 2.5;
- Lemmas 3.1, 3.3, 3.4, 3.6;
- proofs in §§4–6 sufficiently to identify where the first-two-variable Parseval/L1 cost enters and where the third Möbius Fourier estimate supplies the cancellation;
- §7.6, “Sums with one small variable”.

## 3. Exact theorem facts extracted

I rewrote the paper's overloaded variable notation internally as `(U,V,H)` for first two interval endpoints and third-variable length.

### Theorem 2.1

For

`A=[1,U]`, `B=[1,V]`, `N=[1,H]`,

with

`log H >= (log max(U,V))^epsilon`

for one fixed `epsilon>0`, arbitrary bracket-polynomial complexity, arbitrary 1-bounded first-two-variable weights, and injective integer-valued `f,g`, the fixed-target sum

`S_mu(D;M)`

obeys

`S_mu << (U+V) H (log H)^(-C)`

for every `C>0`, uniformly in integer `M`.

### Theorem 2.2

Same long-interval setup, but `P` linear.

- no Siegel zeros: `(U+V) H exp(-c sqrt(log H))`;
- zero-free half-plane `sigma>=sigma_*<1`: `(U+V) H^{c(sigma_*)+o(1)}`;
- the displayed `c(sigma_*)` is at least `7/8` on the allowed range;
- GRH gives the best stated exponent `7/8`.

Exact-rational evaluation of the piecewise formula was checked with Local Shell Python:

- `c(1/2)=7/8`;
- `c(4/7)=9/10`;
- `c(3/5)=9/10`;
- `c(3/4)=15/16`;
- `c(9/10)=39/40`.

### Lemma 3.4

The stronger raw Möbius Fourier exponent under the same zero-free condition is `b(sigma_*)`; under GRH this is `3/4+o(1)`. This is stronger than the final Theorem 2.2 exponent because the latter pays for the product-coprimality decomposition. I retained `3/4` as an *optimistic technology-level grant* in one comparison; even it fails Route090.

### Theorem 2.4

Third variable in `(X,X+H]`, with `H>=X^{5/8+epsilon}` and ordinary polynomial `P`, gives again

`(U+V) H (log X)^(-C)`.

### §7.6

For

`S_mu(H,N)=sum_{n1+n2+n3=N,n3<=H} mu(n1 n2 n3)`,

the paper obtains arbitrary-log cancellation when

`H >= exp((log N)^epsilon)`,

plus the analogous no-Siegel and zero-free-plane refinements. The source explicitly states that `H=1` remains out of reach and is a variant of the Chowla problem.

## 4. Route090 normalization independently retained

For a fixed high-high dyadic box,

`AB~CD~N`, `AC=N^(1+delta)`, `BD=N^(1-delta)`.

For fixed `(b,d)`, with `g=(b,d)`,

`b=gb0`, `d=gd0`, `(b0,d0)=1`, `g|N`,

all solutions are

`a=a_*+d0 t`, `c=c_*-b0 t`.

The active lattice length is

`T_{b,d}~Ng/(BD)`.

For `g=1`,

`T=N/(BD)=N^delta`.

From Route090/G169:

- diagonal summed over `(b,d)` is `N log^{O(1)}N`;
- trivial full second moment is `N^2/(BD) N^{o(1)} = N^{1+delta+o(1)}`;
- therefore a genuine power box needs a full factor `T=N^delta` beyond trivial.

This remained the primary normalization filter for G174.

## 5. Exact binary `q=(a,c)` decomposition

This is the strongest exact map to the paper's binary endpoint.

On a nonzero Route term, `a,c` are squarefree. Let

`q=(a,c)`, `a=qx`, `c=qy`.

Then

`(q,x)=(q,y)=(x,y)=1`

and

`mu(a)mu(c)=mu(qx)mu(qy)=mu(xy)`.

After dividing the original equation by `g=(b,d)`,

`b0 x+d0 y=N/(gq)`,

so `q|N/g`.

I checked this algebra exhaustively for all small tested solutions (`20<=N<=80`, `1<=b,d<=7`) with Local Shell Python. The script verified for every nonzero Möbius solution:

- `q|N/g`;
- the reduced linear equation;
- pairwise coprimality of `q,x,y`;
- `mu(a)mu(c)=mu(xy)`.

Thus each `q` layer is exactly a Banks–Shparlinski **binary** sum with

`f(x)=b0 x`, `g(y)=d0 y`, third variable frozen at `1`.

The paper has no theorem at this endpoint and §7.6 explicitly labels `H=1` out of reach.

## 6. Exact ternary cross-pair embedding of the second-moment off-diagonal

For two lattice points indexed by `t,s`, put `h=t-s`. Then

`a_t-a_s=d0 h`.

I independently verified the lattice relations numerically in Local Shell Python; the same script also checked the mixed relation

`b0 a_t+d0 c_s-b0 d0 h=N/g`.

The simplest theorem embedding is

- `n1=a_t`;
- `n2=a_s`;
- `n3=h`;
- `f(n1)=n1`;
- `g(n2)=-n2`;
- `P(h)=-d0 h`;
- `M=0`.

This is a valid linear-polynomial/fixed-target Banks–Shparlinski geometry after splitting `h>0`/`h<0`.

The first-two-variable weights can absorb the missing same-point Möbius factors:

`u_{a_t}=mu(c_t)*smooth`,
`v_{a_s}=mu(c_s)*smooth`.

On a pairwise-coprime squarefree `(a_t,a_s,h)` subfamily the paper's coefficient is then

`desired_four_Mobius * mu(h)`.

Thus the direct theorem has an extra third Möbius sign. Outside that clean subfamily, `mu(a_t a_s h)` also imposes extra cross-coprimality not present in a product of four separate Möbius values.

Important hostile corrections:

- negative slope is **not** a mismatch: `g` may map into `Z` and is injective;
- fixed target is **not** a mismatch: the theorem is uniform in all integer `M`;
- a power third length `T=N^delta` is **not** too short for Theorem 2.1: for fixed `delta>0`, choose any fixed `epsilon<1`, and `log T` eventually dominates `(log U)^epsilon` for polynomial `U`;
- the linear polynomial hypothesis of Theorem 2.2 is exactly satisfied.

The coefficient class and quantitative strength are the real problems.

## 7. Constructive attempt to remove the extra `mu(h)`

I did not stop at the coefficient mismatch.

Used the exact Dirichlet-convolution identity

`mu * tau = 1`.

Local Shell Python verified `(mu*tau)(n)=1` for `1<=n<=20` as a sanity check.

Pointwise,

`1(h)=sum_{kd=h} tau(k) mu(d)`.

Therefore

`sum_h C(h)=sum_k tau(k) sum_d mu(d) C(kd)`.

For fixed `k`, the lattice relation is

`a_t-a_s-d0 k d=0`,

so `d` is again a legitimate third Möbius variable with linear polynomial coefficient `d0 k` and constant complexity.

This shows that the extra `mu(h)` is not an absolutely rigid algebraic obstruction.

However, suppose optimistically the inner length `H=T/k` estimate were

`T H^theta`.

Then absolute summation over `k` gives for `theta<1`

`T T^theta sum_{k<=T} tau(k) k^{-theta}`

which is

`T^2 log^{O(1)}T`.

For `theta=1` with only log savings, it is again `T^2` up to logarithms. Thus this natural de-twisting spends the one-dimensional power saving completely.

No Banks–Shparlinski theorem supplies cancellation across the new outer `k` family.

## 8. Technology-level exponent test

To avoid over-relying on literal endpoint losses, I granted an unrealistically favorable support-sensitive form.

If the two endpoint supports have cardinality `T`, their first-two-variable orthogonality/Parseval L1 cost is naturally `T`. If the third Möbius variable has length `T` and estimate `T^theta`, the block bound is

`T^(1+theta)`.

There are `BD~N/T` dominant short-factor pairs, so aggregation gives

`N T^theta`.

Route090 needs `N log^{O(1)}N`; for `T=N^delta`, `delta>0`, this requires `theta=0` up to logs.

Exact Local Shell rational checks produced:

- unconditional/log model `theta=1`: exponent `1+delta`;
- published GRH Theorem 2.2 `theta=7/8`: exponent `1+7delta/8`;
- optimistic raw clean-coprime GRH Lemma 3.4 `theta=3/4`: exponent `1+3delta/4`.

At selected `delta`:

- `delta=1/33`: `34/33`, `271/264`, `45/44` respectively;
- `delta=1/20`: `21/20`, `167/160`, `83/80`;
- `delta=1/10`: `11/10`, `87/80`, `43/40`;
- `delta=1/5`: `6/5`, `47/40`, `23/20`.

All exceed exponent `1` by a fixed positive amount.

## 9. Literal theorem exponent test

Let

`A=N^alpha`, `C=N^gamma`, `delta=alpha+gamma-1`, `m=min(alpha,gamma)`.

There are two same-coordinate embeddings: `(a_t,a_s)` at ambient endpoint `A` and `(c_t,c_s)` at ambient endpoint `C`. To give Banks–Shparlinski the strongest possible literal application, choose the shorter side, so the endpoint is `N^m` with `m=min(alpha,gamma)`, even though only `T=N^delta` lattice values are populated.

Literal Theorem 2.1 per `(b,d)` is at best

`N^m T log^{-C}`.

Multiplying by `BD=N/T` gives

`N^(1+m) log^{-C}`.

Literal GRH Theorem 2.2 gives

`N^m T^(7/8+o(1))`

per pair and

`N^(1+m-delta/8+o(1))`

after `(b,d)`.

To reach exponent `1` would require

`m<=delta/8`.

This is impossible in high-high because `m>=1/2` while `delta<=1`.

Local Shell exact-rational spot checks:

- `(alpha,gamma)=(17/33,17/33)`: `delta=1/33`, literal GRH exponent `133/88`;
- `(3/5,3/5)`: `delta=1/5`, literal GRH exponent `63/40`;
- `(3/4,1/2)`: `delta=1/4`, choose the `c`-side with `m=1/2`, giving literal GRH exponent `47/32`.

The literal theorem therefore fails much more strongly than the support-sensitive idealization.

## 10. First post-BC collar calibration

G168's direct BC endpoint on the symmetric line is

`t=17/33`.

At that calibration

`delta=2t-1=1/33`.

The strongest optimistic G174 transfers give:

- unconditional: `N^(34/33)/log^C`;
- published GRH theorem: `N^(271/264+o(1))`;
- raw clean-coprime GRH Fourier input: `N^(45/44+o(1))`.

So Banks–Shparlinski does not fill even the first post-BC collar.

## 11. Theorem 2.4 audit

The short-interval theorem can attach to a dyadic displacement packet only when its width satisfies the stated `5/8+epsilon` condition relative to the packet's location. The Route polynomial remains linear and the target remains fixed.

But its conclusion is still `(U+V)H log^{-C}`. Partitioning the full displacement range into such windows and adding the estimates gives no full lattice-length gain. Therefore Theorem 2.4 improves localization flexibility, not Route090 normalization.

## 12. §7.6 audit

The §7.6 result is especially relevant because it explicitly approaches a binary problem by shrinking a third Möbius variable.

Constructive mapping:

- the exact fixed-`(b,d)`, fixed-`q=(a,c)` Route sum is the `H=1` endpoint;
- a power displacement `h<=T=N^delta` is comfortably above the paper's `exp((log N)^epsilon)` lower threshold and can serve as a third variable after the cross-pair reparameterization;
- however this inserts the wrong `mu(h)` coefficient, and the natural convolution removal loses the one-variable saving;
- even if coefficient-perfect, the theorem is only log-relative to a `T^2` correlation volume.

Thus the strongest restricted-third-variable result is a near-match but not a covered Route090 box.

## 13. Why no `(b,d)` family average is hidden in the theorem

Before fixing `(b,d)`, Route090 has

`ba+dc=N`.

Banks–Shparlinski has

`f(n1)+g(n2)+P(n3)=M`

with a **single** natural-number variable per slot and injective `f,g`.

Potential encodings were checked conceptually:

- using `(b,a)` as one slot and `f=ba` violates injectivity because products have multiple factorizations;
- replacing `(b,a)` by the product `ba` recombines the divisor structure and returns toward the original Goldbach convolution, not the Route090 two-Möbius lattice;
- using `b` or `d` as the paper's third variable would introduce an unwanted Möbius coefficient on a dense logarithmic short factor.

Therefore a valid direct application fixes the slope pair `(b,d)` first. The theorem supplies no cancellation over the resulting `BD` family, so the aggregation cost cannot be omitted.

## 14. Relation to prior audits

- G162: exact binary/fixed-odd-strip diagnostics; confirms that one must not confuse a formal four-factor expansion with a new theorem.
- G167/G168: modern Kloosterman technology fails to extend the certified Route088 BC bridge through the first strict high-high collar after normalization.
- G169: standard averaged Chowla/Elliott gives only log-relative savings and is quantitatively short by one full lattice length.

G174 adds a genuinely different theorem family. Banks–Shparlinski is fixed-target and has a true third Möbius variable, so it avoids several G169 interface complaints. The audit nevertheless ends at the same quantitative wall in a stronger form: one-variable Möbius cancellation leaves `N T^theta` with `theta>0`.

## 15. Transient computation note

One Local Shell Python sanity-check attempt imported `sympy.mobius`; the hardened workbuddy Python environment did not have `sympy`, so that check failed before doing any arithmetic. It wrote no project file. I immediately reran the same algebra check with a small self-contained Möbius implementation; all assertions passed.

No Lean/lake command was run at any point.

## 16. Final audit verdict before hashing

No Banks–Shparlinski main theorem or §7.6 restricted-third-variable result covers a complete fixed-power Route090 high-high box.

The most useful parent-safe promotion is:

1. exact fixed-`(b,d)` `q=(a,c)` layers are the paper's `H=1` binary endpoint;
2. the Route090 second-moment displacement has an exact linear ternary embedding, but it is `mu(h)`-twisted and has extra cross-coprimality;
3. the twist has a natural `mu*tau=1` divisor-convolution repair, but that repair consumes the available one-dimensional saving under theorem-by-theorem absolute aggregation;
4. even granting a coefficient-perfect support-sensitive transfer, a third-variable exponent `theta>0` yields aggregate scale `N T^theta`, while Route090 requires `N polylog`;
5. the paper's best values are `theta=1` up to logs unconditionally, `7/8` in the published GRH theorem, and `3/4` even if one grants the raw clean-coprime GRH Fourier input;
6. there is no theorem average over the changing `(b,d)` slopes.

Goldbach remains open.

## 17. Finalization record

`RESULT.md` was written under `outputs/G174/` only. Its initial write returned SHA-256

`daf1918b181f1305e11fd6208c8230864007cb93fd5a8158927a6a88e465f5ee`.

Post-correction verification found exactly two owned files, `RESULT.md` and `TRACE.md`, with `git status --short -- outputs/G174` showing only the untracked owned directory.

Final `RESULT.md` SHA-256:

`dca15e363788a1ccd13696497bdcb52673a620a22b0f3ea109338b5caf5e7750`

Durable-child completion was performed with completion reference

`sha256:dca15e363788a1ccd13696497bdcb52673a620a22b0f3ea109338b5caf5e7750`.

LWS returned:

- `durable_task_status: completed`;
- `generation: 1`;
- `protocol_revision: 4`;
- `legacy_task_state: COMPLETED`.
