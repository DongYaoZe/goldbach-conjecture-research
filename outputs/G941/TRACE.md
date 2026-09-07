# G941 TRACE

Date: 2026-09-01  
Durable logical session: `s_a5792396c9c16d47e936f2ec`

## T00 — task/protocol gate

Read `tasks/G941.md` and `00_RESEARCH_PROTOCOL.md` before writing any task artifact.

Retained constraints:

- one fixed sufficiently large adversarial even target `N`;
- no target averaging;
- preserve one-count and exact Möbius/kappa/root-number/sign chronology;
- distinguish exact algebra, frozen project inputs, candidate reasoning and diagnostics;
- no Lean/lake;
- no push/reset/rebase/clean;
- write only under `outputs/G941`;
- self-contained `RESULT.md` and `TRACE.md`;
- freeze/hash/scope/secret-scan at closeout;
- Goldbach remains OPEN absent a complete independently audited proof.

G941 objective: continue G881 after the deep-short collar `h>=exp(D(loglog N)^2)` and sharpen the surviving finite/middle `h<H` matched exceptional main using full primitive-g/target support.

## T01 — durable session / plan

Started durable logical session

`s_a5792396c9c16d47e936f2ec`

with objective to complete G941 under `outputs/G941` only.

Goal plan:

1. read protocol/task/dependencies;
2. derive strongest justified mathematical conclusion;
3. write RESULT/TRACE;
4. diagnostic/hash/freeze/scope/secret acceptance.

## T02 — immediate parent G881

Read frozen `outputs/G881/RESULT.md` and `TRACE.md`.

Inherited exact matched short object after the first legal projector exceptional residue:

`sum_h A_{h,tau} sum_v mu(v)chi_*(v) sum_n mu(n)chi_*(n) 1_gcd M^(beta_*-i tau-1) W`

with

`u=hv`, `h=(u,rad C)`, `(v,C)=1`,

and exact physical sign chronology

`mu(hv)mu(g_h)=mu(v)mu(t_h)`.

Hence no later `mu(h)` sign is available.

G881 proved arbitrary-log deletion for

`h>=H`, `H=exp(D_A (loglog N)^2)`

by reciprocal divisor-tail geometry.  The G941 survivor is `h<H`.

G881 also supplies the fixed-polylog scalar/material-frequency/localizer budget `L^{C_0}` and the pointwise post-residue density bound `M^(beta_*-1)<=1` for positive integer `M`.

## T03 — full physical primitive-g support

Read frozen G832 Sections 4–8.

Key exact support:

- physically base-admissible `z` only;
- `e=e_0(z) f`, `f|T(z)`;
- `a=A_2(z) b`, `b|A_1(z)`;
- `h=e a`;
- `T(z)` contains optional nonconductor C-only singleton primes;
- `A_1(z)` contains optional shared-simple singleton primes;
- their prime supports are disjoint;
- doubled shared-simple primes are forced into `A_2`;
- doubled free C-only physical primes are forced into the base `D(z)` part of `e_0`;
- conductor/deep-shared impossible sectors remain exact zero sectors;
- primitive-g optional singleton Walsh multipliers have no free exact zero.

Define

`H_0(z)=e_0(z)A_2(z)`.

Then exactly

`h=H_0(z) f b`.

This immediately suggests using the low-h cutoff itself as a truncation of the physical singleton cube.

## T04 — first candidate: near-Walsh concentration

Explored the fact that the exceptional arithmetic weight is

`alpha(f)=mu(f)chi_*(f) f^(1-beta_*)`.

Because G699/G709 synchronize only zeros in a strip with `1-beta_* << (log N)^(-73/100)`, and low-h forces `f<H=exp(O((loglog N)^2))`, one has formally

`f^(1-beta_*)=1+O((1-beta_*) log H)`.

This makes the primitive-g weight close to a pure Walsh character on the truncated support.

However this route was **not used positively** in the final theorem:

- truncation `fb<H/H_0` destroys the full product-cube factorization unless the cutoff is absorbed into the physical amplitude;
- even after that absorption the remaining dominant Walsh mode need not be small;
- current promoted physical-localizer inputs provide no theorem bounding that specific Walsh coefficient;
- the quantitative `1-beta_*` gain is only a fixed negative power of `log N`, while restoration exponents are arbitrary fixed constants depending on the desired theorem precision.

Conclusion: useful diagnostic, not a closure theorem.

## T05 — long-v corridor comparison

Read frozen hostile-audited G879 actual-conductor corridor.

For a genuinely Mellin-admissible row of length `V_h~X/h`, the row theorem applies when

`log V_h >= C_A^sharp((loglog N)^2 + log q_*)`.

Therefore a smooth row which genuinely stays below that corridor and also satisfies `h<H=exp(D ell^2)` obeys

`log X <= (D+C_A^sharp) ell^2 + C_A^sharp log q_* + O(1)`.

So the true smooth G941 survivor is pre-asymptotic in the actual conductor:

`X <= q_*^{O_A(1)} exp(O_A(ell^2))`.

This is only a comparison/localization statement.  Hard non-Mellin breakpoints are not inserted into the corridor, and the matched long residue is not declared zero.

## T06 — key change of viewpoint: count raw states by product z

Instead of trying to cancel the low-h states immediately, define at fixed target

`z=h v n = u n`

and let `D_H(z)` be the number of exact physical matched-short triples `(h,v,n)` with `h<H` and product `z`.

This is legal internal grouping at the same fixed target `N`; it is not target averaging.

One-count is automatic because each physical outer tuple has unique

`h=(u,rad C)`, `v=u/h`.

Every physical selector only deletes ordered factorizations of `z`, so

`D_H(z) <= d_3(z)`.

## T07 — divisor second moment

Need a fixed-power logarithmic second moment for `D_H`.

Primewise:

`d_3(p^a)=C(a+2,2)`, `d_9(p^a)=C(a+8,8)`.

Set

`F(a)=C(a+8,8)/C(a+2,2)^2`.

Then `F(0)=1` and

`F(a+1)/F(a)=((a+9)(a+1))/(a+3)^2 = 1 + 4a/(a+3)^2 >=1`.

Hence

`d_3(n)^2 <= d_9(n)`

multiplicatively.

Also

`sum_{n<=Z} d_9(n) = #{m_1...m_9<=Z}`

`<= Z (sum_{m<=Z}1/m)^8 <= Z(1+log Z)^8`.

Therefore

`sum_{z<=Z}D_H(z)^2 <= Z(1+log Z)^8`.

Classification: new elementary proved lemma.

## T08 — high-complexity collar deletion

For threshold `T>=1`, define

`Z_T={z:D_H(z)>T}`.

Then

`sum_{z in Z_T} D_H(z) <= T^{-1} sum_z D_H(z)^2`.

On one H4 cell `u~X`, `n~Y`, so `z=un << XY` and `log z <= log N+O(1)=O(L)`.

Thus raw physical state mass on the high-complexity collar is

`<< XY L^8/T`.

After the first projector residue one raw triple has fixed-polylog absolute cost `L^{C_0}` from G881, because:

- `M^(beta_*-1)<=1`;
- Möbius/character/root-number factors have modulus <=1;
- gcd mask is 0/1;
- all legal tau/tensor/localizer/one-count restoration is fixed-polylog.

Therefore the high-complexity contribution is

`<< XY L^{C_0+8}/T`.

Choose

`T_A=L^{A+C_0+10}`.

Then the whole collar `D_H(z)>T_A` is

`O_A(XY L^{-A})`.

This is the first genuinely new analytic deletion in G941.

Sign chronology: restrict to the high-complexity product set first, then take positivity; never reuse physical signs afterward.

## T09 — exact low-h singleton-cube compression

Return to G832 exact physical support.

Since

`h=H_0 f b`, `f|T`, `b|A_1`

and `T,A_1` have disjoint prime supports, multiplication gives a bijection

`(f,b) <-> m=fb | T A_1`,

with

`f=(m,T)`, `b=(m,A_1)`.

The G941 low-h condition becomes exactly

`H_0 m < H`.

Therefore the G832 double sum reindexes to one truncated divisor sum

`sum_{m|T A_1, H_0 m<H} mu((m,T)) chi_*((m,T)) (m,T)^(1-beta_*) A_{H_0m}(z/(H_0m))`,

up to the common fixed-z scalar.

No approximation and no sign cancellation is used.

Immediate exact corollary:

`H_0(z)>=H => no low-h G941 state`.

Hence the complete forced primitive/shared-double product must itself lie below `H`.

## T10 — polylog-state core

After deleting `D_H(z)>T_A`, every retained product point has at most `T_A` raw physical triples.

Every nonzero `m` term in the compressed primitive-g sum supports at least one such raw triple.  Hence the number of nonzero `m` states is also <=`T_A`.

Thus the residual finite main is a fixed-polylog-state truncated divisor polynomial per `z`, not a generic `N^{o(1)}` divisor cube.

This is the sharp compression requested by G941.

## T11 — why the core still does not cancel

The core can have `D_H(z)=1`.  Therefore no theorem based solely on internal state pairing can delete it.

Inherited exact no-go structure:

- `mu(h)` spent in `mu(hv)mu(g_h)=mu(v)mu(t_h)`;
- fixed-product squarefree `v/n` splits have the same Möbius sign;
- the explicit `g_h^{-i tau}` phase is consumed by the affine density at fixed `z`;
- G832 primitive-g optional singleton Walsh factors have no free exact zero.

The new `m` compression does not manufacture oscillation.  Cancellation must use actual physical amplitude variation across `z`, `v`, or the surviving singleton coordinate.

## T12 — dependency gate

Immediately before writing G941 artifacts, verified SHA-256 and read-only status:

- G881 `63cf7afee5b55a5f0001124d78e9bd8469a4a5814518d6cb685357077d9b9002` — hash match, read-only;
- G832 `bd3ff57002e324ba5996bb39f5dbd2d2d78475cc158e1f1be5a8f4469662feb6` — hash match, read-only;
- G879 `b530a15626751b5fa60eaf65ef86f88480d143271d31ff9a3e5e9ae742ebb5bc` — hash match, read-only;
- G709 `7086b9e2bc5c38fb68b00c8d40ae2f58b770992286651f97e664b2c2989465f6` — hash match, read-only;
- G733 `67005348cdbfec684419e2852448a1071288b439deafac23eb6d52d1c80ba1a6` — hash match, read-only.

`outputs/G941` did not exist before this run.

No unfinished sibling is used positively.

G941 introduces no new external theorem, so no new primary-source status audit is required.  Literature-dependent facts enter only through frozen promoted project inputs.

## T13 — diagnostic plan

Create `check_g941.py` to test finite/exact instances of:

1. prime-power inequality `d_3(p^a)^2<=d_9(p^a)`;
2. finite second-moment inequality for restricted triple counts;
3. high-complexity tail inequality `sum_{D>T}D <= T^{-1}sum D^2`;
4. exact `(f,b)<->m` bijection on random disjoint squarefree supports;
5. low-h forced-base zero when `H_0>=H`;
6. number of nonzero compressed `m` states <= number of raw `(h,v,n)` states in synthetic physical examples.

Finite diagnostics are sanity checks only; the proof is in RESULT Sections 2–6.

## T14 — diagnostic run

`python outputs/G941/check_g941.py` returned:

```text
prime-power d3^2<=d9 checks: 3000
second-moment cases: 25; point checks: 3275
(f,b)<->m bijection trials: 1000
synthetic nonzero-m <= raw-state trials: 500
G941 CHECK PASS
```

These are finite sanity checks only.  No infinite theorem is inferred from the computation.

Pre-freeze overclaim scan found no claim that H4 or Goldbach is proved and no claim that the low-complexity core is arbitrary-log negligible.  `git status --short -- outputs/G941` showed only the new task-owned directory, and `git diff --check -- outputs/G941` returned clean.

## T15 — current mathematical status before closeout

New proved component theorem:

- arbitrary-log deletion of high raw-decomposition-complexity product states in the G881 low-h survivor.

New exact compression:

- full G832 `(f,b)` physical singleton cube becomes one truncated divisor variable `m=fb` under `h<H`;
- forced base product `H_0<H`;
- after high-complexity deletion, at most fixed-polylog raw/m states remain per `z`.

Still open:

- cancellation of the low-complexity core;
- hard non-Mellin breakpoint transfer;
- whole H4;
- binary Goldbach.

Pre-freeze `secret_scan` over `outputs/G941` returned no findings.

Finalized `RESULT.md` SHA-256 before freeze:

`655e484fbc3ca19ff9abfa167bf18f672222ebb185edca574ea06416aa9fe07d`.

Wrote `RESULT.sha256`, set `RESULT.md` read-only, and independently re-hashed the frozen file.

Freeze verification:

- `HASH_MATCH=True`;
- actual SHA-256 `655e484fbc3ca19ff9abfa167bf18f672222ebb185edca574ea06416aa9fe07d`;
- `RESULT.md` read-only `True`.

## T16 — final acceptance pending durable completion

Final post-trace acceptance passed:

- secret scan: no findings;
- frozen `RESULT.md` hash matches `RESULT.sha256`;
- `RESULT.md` remains read-only;
- required files present: `RESULT.md`, `RESULT.sha256`, `TRACE.md`, `check_g941.py`;
- `git status --short -- outputs/G941` shows only the new task-owned directory;
- `git diff --check -- outputs/G941` is clean.

Mathematical final status: high-complexity low-`h` product states are arbitrary-log deleted; the remaining G941 core is exact single-`m`, fixed-polylog-state per `z`, and remains open. H4 and binary Goldbach remain open.
