# G508 TRACE — residual band above the G486 ceiling

Date: 2026-08-31  
Durable child: `goldbach-g508-260830`  
Logical session: `s_f56871834da68cd4a4b664f8`

## 0. Task and status discipline

Task packet: `tasks/G508.md`.

Goal: assuming the hostile-certified Route205 core, attack
\[
\rho\ge \frac{4-7\beta}{6},
\qquad
\rho\le2\beta-1,
\]
using current legal theorems or a new reduction. Requested directions included vector-valued Baker/Irving, residual Möbius L2, tensor partial splitting, a large sieve in the residual numerator family, trace functions, dispersion, and complementary divisor switching. Every claimed gain must be compared with the Route213 deficit
\[
\frac{\lambda-\rho}{4},
\qquad\lambda=2\beta-1.
\]

Protocol rules observed:
- fixed adversarial even `N` throughout;
- no target average;
- retain physical signed Möbius structure until a legal estimate;
- retain exact family counts and zero/principal separation;
- only write under `outputs/G508`;
- no Lean/lake;
- no push/reset/rebase/clean.

The positive G508 result is a component candidate on the hostile-certified Route205/216 structural giant-prime × residual core. It does not claim Goldbach or a whole-U1 theorem.

## 1. Durable session bootstrap

Started new Local Shell MCP logical session:

- session: `s_f56871834da68cd4a4b664f8`
- initial run: `r_85a03ce0e624ccd997ef5cbb`
- Goal plan: `5a1c9bfc735c477ba03413a6b215b23a`

Bound durable child from the LWS repository:

```powershell
$env:PYTHONPATH='src'; python -m lws child-bind-session goldbach-g508-260830 --session-id s_f56871834da68cd4a4b664f8
```

Binding succeeded.

The previous web turn ended after the mathematical audit but before artifact writing. On continuation, `session_manage get` showed the same logical session and run still active with plan steps `bind/read/audit` completed and `write` active, so no duplicate mathematical session or child prompt was created.

## 2. Sources independently read

### Project / parent sources

- `00_RESEARCH_PROTOCOL.md`.
- `tasks/G508.md`.
- `synthesis/PARENT_ROUTE_205_factorable_modulus_Irving_candidate.md`.
- `synthesis/PARENT_ROUTE_213_main_giant_prime_tiny_residual_deficit_map.md`.
- `synthesis/PARENT_ROUTE_216_integrated_residual_free_U1_after_Route205.md`.
- `synthesis/PARENT_ROUTE_209_post916_structural_nogo_bundle.md`.
- `synthesis/PARENT_ROUTE_210_wave17_live_map.md`.
- `synthesis/PARENT_ROUTE_214_candidate_I30_joint_fourier_extension.md`.
- `synthesis/PARENT_ROUTE_215_main_candidate_tiny_residual_joint_fourier_deletion.md`.
- `synthesis/PARENT_ROUTE_217_U1_tiny_residual_positive_interfaces.md`.

### Prior component analyses used only as explicit inputs/comparators

- `outputs/G471/RESULT.md` — Route205 reciprocity normalization and one-count factorization.
- `outputs/G473/RESULT.md` — one-factor complete-Kloosterman normalization obstruction.
- `outputs/G474/RESULT.md` — CRT/character prime-factor descent.
- `outputs/G485/RESULT.md` — exact Route213 residual-Möbius theorem target.
- `outputs/G486/RESULT.md` and `TRACE.md` — fixed-residual Irving candidate whose ceiling G508 was asked to attack.
- `outputs/G487/RESULT.md` — vector-valued Baker target / scalar-interface no-go.
- `outputs/G489/RESULT.md` — three-axis tensor-CRT reduction.

Adjacent G487–G507 task packets were inspected to understand the already assigned decomposition and avoid silently duplicating a blinded sibling. No blind task constraint applied to G508.

### Primary sources

1. A. J. Irving, *Average Bounds for Kloosterman Sums Over Primes*, arXiv:1301.6372v2. Directly reread from cached extracted primary text:
   - Section 3 definition of `W_{a,q}` with arbitrary bounded `alpha_l,beta_m`;
   - Lemma 3.2 fixed-integer-numerator average;
   - Lemma 3.4 Type-I average with literal `beta_m=1`;
   - proof of Theorem 1.3 and its Vaughan cutoff ledger.
2. J. Bourgain and M. Z. Garaev, *Sumsets of reciprocals in prime fields and multilinear Kloosterman sums*, arXiv:1211.4184v1, Theorem 13, directly reread from the cached primary extraction/PDF.

Existing current-source audits of Baker, Fouvry–Shparlinski, FKM trace functions, Pascadi, Blomer–Pascadi, Milićević–Qin–Wu, and the withdrawn Dong–Robles–Zeindler preprint were also checked through the cited project outputs where relevant to the requested alternatives.

## 3. Frozen source hashes

Recorded before writing the result:

```text
67FAC6D6AC80DD8BA8158A0B240474D182701BCBE4B7FBC4E40EE5D4687E7AD3  00_RESEARCH_PROTOCOL.md
216FFA2DE24B48EEE3938BCBEC9E713C9AAA2F7F114A62CD25EC6A45C2CDE32B  tasks/G508.md
3178364AEF9FD62DA2F2E5DBA5C7B01DCB081B6BBA441C4D52023B21C389A5D6  synthesis/PARENT_ROUTE_205_factorable_modulus_Irving_candidate.md
27D258E8BEF74D3D51AEE927C6AE5D85C900B9E50425516DBE3EE24E19CD3E20  synthesis/PARENT_ROUTE_213_main_giant_prime_tiny_residual_deficit_map.md
D1C1D41CD3AA5A4B2ACC9BC5D600FA11893E6708425B0B6819DD6032409FDFF9  synthesis/PARENT_ROUTE_216_integrated_residual_free_U1_after_Route205.md
F67830DC522B3D3FBE577CA1B7564736D69650920CB0D5F1A821EE81117725BC  outputs/G471/RESULT.md
62FD7D2DDFA17317AF6A45054C66FCF232A6E8BE784C8F282D5080FA94BDF819  outputs/G485/RESULT.md
77582A5A3C59C0F9AED77A16248FA06C7EC02D08E6D0ECF3037CF2B7A2792250  outputs/G486/RESULT.md
3D0C9E8E36283A574B843D45DBFCFC7BDB351EDC9DD23F890111FF78F49E730D  outputs/G487/RESULT.md
2C8B9B153B5DE72F4830D9E46F392FB26F821A7162CE1FF6B124890A0490AC84  outputs/G489/RESULT.md
95FB0049BD849BA6565EA4CCA14A64525910E0EDD5635FB9BE4082D0439B1766  outputs/G473/RESULT.md
806757EBE9EE4E9D2BA3ADAFF87D1BC15FE8C29699CADC0B2057B849C076173E  outputs/G474/RESULT.md
2A11E879CE470B9119A0CD1A50CE0C65E758F7D09853D261287D2139C3D10100  outputs/G483/sources/irving1301.6372.txt
937F881BD7DE4BD5937618543A3516EA876232A1EA87E44F89E16D5FE711474D  outputs/G489/bourgain_garaev_1211.4184.pdf
```

## 4. Starting geometry

Use
\[
q=pr\asymp N^{1/2},
\quad
R=N^\rho\asymp r,
\quad
X=N^{1/2-\rho}\asymp p,
\quad
C=N^\beta\asymp n,
\]
with
\[
9/16<\beta<7/12,
\quad
0\le\rho\le\lambda=2\beta-1.
\]

Route213's hard branch is
\[
E_2=\frac\beta2+\frac34-\frac\rho4
=1+\frac{\lambda-\rho}{4}.
\]
So a cell needs an extra gain larger than `(lambda-rho)/4` if one stays inside that branch.

G486 instead runs a fixed-residual prime theorem. Its final exponents after absolute restoration of all residuals are
\[
J_1=\frac76\beta+\frac13+\rho,
\]
\[
J_2=\frac12\beta+\frac{11}{16}+\frac98\rho,
\]
so the first term gives the ceiling
\[
\rho<(4-7\beta)/6.
\]

The first hostile question was therefore: is the *outer* factor `R` in G486 unavoidable?

## 5. New reduction found — absorb the residual family inside Vaughan

### 5.1 Type II

For one Type-II block `p=ell*m`, `LM~X`, put the larger Vaughan factor in the `L` slot, so
\[
X^{1/2}\ll L\ll X/U.
\]

Before applying Irving, sum all residuals with the other factor at fixed product
\[
t=rm.
\]
The coefficient is
\[
\Gamma_{\ell,t}
=
\sum_{rm=t}\mu(r)\alpha_\ell\beta_m\,[\text{localizers}].
\]
For each fixed product there are at most `tau(t)` representations, so this is `N^{o(1)}` after the usual divisor/log coefficient bounds.

The phase becomes literally
\[
e_n(A\overline{\ell t}),
\]
so Irving Lemma 3.2 applies with lengths `L` and `RM`.

The exact bound is
\[
C R^{1/2}X^{1/2}L^{1/2}
+
C^{1/2}R^{3/2}X^{3/2}L^{-1/4},
\]
and after the legal Type-II range is restored:
\[
T_{II}
\ll N^{o(1)}
\left(
C R^{1/2}XU^{-1/2}
+C^{1/2}R^{3/2}X^{11/8}
\right).
\]

This is the same internal residual scaling as G486's fixed-r lemma, but **without** the final external `R` family multiplier.

### 5.2 Type I

For Type I, Irving Lemma 3.4 needs the long coefficient exactly `1`. Therefore combine the residual with the short coefficient-bearing Vaughan factor:
\[
t=r\ell.
\]
The new short coefficient is divisor-bounded, while the long `m` coefficient remains unit. Lemma 3.4 gives
\[
T_I
\ll N^{o(1)}(RX+C^{3/2}RU).
\]

This was checked directly against the primary Lemma 3.4 statement rather than inferred from G486.

### 5.3 Why product localizers do not invalidate the coefficient interface

The physical cutoffs `pr~N^(1/2)` and `p=ell*m~X`, plus the reciprocity Archimedean factor, are handled by dyadic boxes and bounded-variation/partial-summation or Mellin separation. This is the same theorem-facing weight reduction already source-audited in Route205/G483 and the Route214/G501 Type-I clarification. It costs only `N^{o(1)}`.

The important guardrail is that the separation is done so the Lemma-3.4 long coefficient is still literally unit after the standard fixed coprimality divisor expansion.

## 6. Exponent audit

Set `U=N^u`. The four powers are
\[
A(u)=\beta+\frac12-\frac\rho2-\frac u2,
\]
\[
B(\rho)=\frac\beta2+\frac{11}{16}+\frac\rho8,
\]
\[
I(u)=\frac{3\beta}{2}+\rho+u,
\]
and `1/2` from `RX`.

Balancing `A=I` gives
\[
u_*=(1-\beta-3\rho)/3
\]
and
\[
A(u_*)=I(u_*)=7\beta/6+1/3.
\]

The lower cutoff condition is worst at `rho=lambda`:
\[
u_*(\lambda)=(4-7\beta)/3.
\]
Thus the entire structural residual interval has a positive legal cutoff exactly for fixed `beta<4/7`.

The secondary term is maximized at `rho=lambda`:
\[
B(\lambda)=3\beta/4+9/16,
\]
which is `111/112` at `beta=4/7`. It never binds below the wall.

Therefore the complete residual structural core has saving
\[
\delta_{508}=(4-7\beta)/6
\]
throughout
\[
9/16<\beta<4/7,
\qquad
0\le\rho\le\lambda.
\]

## 7. Exact wall check independent of the balanced cutoff

The two live inequalities are
\[
A(u)<1\iff u>\lambda-\rho,
\]
and
\[
I(u)<1\iff u<1-3\beta/2-\rho.
\]
A `u` exists iff
\[
\lambda-\rho<1-3\beta/2-\rho,
\]
which reduces exactly to
\[
\beta<4/7.
\]

This proves that changing the cutoff alone cannot push **this specific Irving-3.2/3.4 joint-convolution architecture** past `4/7`.

A separate numerical scan of Irving Lemma 3.1 higher moments found no rescue; the positive-moment branches remain worse in the relevant geometry. This is only an architecture no-go, not a no-go for future theorems.

## 8. Exact remaining deficit beyond `4/7`

The balanced joint bound has excess
\[
D_J=(7\beta-4)/6.
\]
Route213 has
\[
D_I=(\lambda-\rho)/4.
\]
They cross at
\[
\rho_\times=(5-8\beta)/3.
\]
Where the joint bound is the better one, its balanced cutoff is still nonnegative; after the crossing, Route213 is better anyway. Therefore
\[
D_{best}
=\min\{(7\beta-4)/6,(\lambda-\rho)/4\}
\]
is an honest combined deficit for `4/7<=beta<7/12`.

At `beta->7/12`, the flat joint deficit tends to `1/72`; the Route213 deficit crosses it at `rho=1/9` and then decreases to `0` at `rho=1/6`.

Thus the maximal remaining structural-core gap at the hostile top is only `1/72`.

## 9. Two-axis tensor-CRT improvement

G489 split all three Type-III variables modulo `r`, giving quotient interval product `T^3/r^3` and entropy edge `(4beta-1)/10`.

G508 tested splitting only two variables:
\[
d=a+rx,\qquad \ell=b+ry,
\]
while leaving `k` unsplit.

For fixed residues `(a,b)`, the residual CRT factor is merely the unary coefficient
\[
e_r(c\overline k),
\]
which is legal under Bourgain–Garaev Theorem 13's arbitrary bounded unary weights. The giant-prime theorem sees interval lengths
\[
T/r,\quad T/r,\quad T.
\]
Hence the entropy product is
\[
T^3/r^2=N^{\beta-2\rho}.
\]
The source condition is
\[
\beta-2\rho>(1/2+\varepsilon_{BG})(1/2-\rho).
\]
At zero margin the edge is
\[
\rho<(4\beta-1)/6.
\]
The distance from the complete structural ceiling is
\[
(4\beta-1)/6-(2\beta-1)=(5-8\beta)/6>0
\]
for the full target strip `beta<7/12`. Thus the BG13 **entropy condition itself is no longer a residual-band obstruction anywhere in the structural core**.

No positive `r` restoration cost appears: summing actual residue-block volumes gives exactly `T^3`.

However BG13's power `delta(epsilon,3)` is existential and not numerically stated. A direct Route200 deletion still needs
\[
\eta>(16\beta-9)/(24(1/2-\rho)).
\]
No explicit endpoint follows.

## 10. Explicit finite-field bounds after the two-axis split

For the older explicit Bourgain–Garaev trilinear estimate
\[
|S|\ll(XYZ)^{13/16}p^{5/18+o(1)},
\]
two-axis residue restoration gives relative exponent
\[
f_{BG,2}=5/36-3\beta/16+7\rho/72.
\]

For Petridis–Shparlinski, orienting the unequal lengths as `T,T/r,T/r` gives relative exponent
\[
f_{PS,2}=1/8-5\beta/24+\rho/8.
\]

Both remain positive losses on the full target region. Exact corner checks included:

```text
(beta,rho)=(9/16,0):
  f_BG2 = 77/2304
  f_PS2 = 1/128

(beta,rho)=(4/7,1/7):
  f_BG2 = 23/504
  f_PS2 = 1/42

(beta,rho)=(7/12,1/6) formal top:
  f_BG2 = 79/1728
  f_PS2 = 7/288
```

Hence the improved tensor geometry is useful as a theorem interface, but no currently audited explicit finite-field exponent closes the post-`4/7` band.

## 11. Other requested directions

### Vector-valued Baker/Irving

G487's exact hypothetical L2 residual theorem would delete
\[
\rho>(11\beta-6)/3.
\]
Current scalar `max_a` Baker/Irving theorems do not imply it: Cauchy restores the missing square root. Below `4/7`, G508's joint convolution supersedes the need for this theorem; above `4/7`, it remains a valid target.

### Residual numerator large sieve

Complete numerator Parseval gives the already-audited bound
\[
N^{3\beta/2+1/4+o(1)},
\]
which is supercritical throughout the target strip. It does not attach to the new `1/72` scale.

### Residual Möbius L2 / signed dispersion

No current source in the audited set gives a fixed `R^{-eta}` saving for the exact varying-modulus signed kernel. The new joint convolution does not need Möbius cancellation below `4/7`; above it, an `R^{-eta}` theorem only needs
\[
eta>D_{best}/rho.
\]

### Trace functions

The fixed-prime Möbius/trace threshold `R>p^(1/2+epsilon)` forces `rho>1/6+epsilon'`, while the structural core has `rho<1/6`. No whole-cell attachment.

### Complementary divisor switching

The successful move `t=rm` is the useful whole-family divisor switch. Any further method requiring a nontrivial factorization of `r` misses prime residuals and therefore cannot close a full dyadic residual cell.

## 12. Prime powers, signs, gcds, zero mode, families

- Prime powers after replacing the prime indicator by `Lambda` are bounded absolutely by
  \[
  CRX^{1/2}N^{o(1)}
  =N^{\beta+1/4+\rho/2+o(1)}.
  \]
  At `rho<=lambda` this is `<=N^{2beta-1/4+o(1)}<N^{11/12+o(1)}` through `beta<7/12`.
- The physical sign `mu(pr)=-mu(r)` is retained inside the product coefficient. No Mertens estimate is assumed.
- The giant prime is unique, so there is one physical `p*r` representation.
- Product grouping `t=rm` or `t=r ell` costs only divisor multiplicity.
- Irving's positive-integer-numerator statements make nonprimitive `A=Nh` legal; no fake primitive restriction is inserted.
- Inverse coprimality becomes exactly Irving's `(bilinear product,n)=1` support.
- Material frequencies are restored exactly as in Route205 and cancel only the inherited Route125 prefactor.
- `h=0` / principal terms are not re-deleted; global Route125/135 zero-mode bookkeeping remains separate.
- Smooth/dyadic/localizer decompositions cost only `N^{o(1)}`.
- Route216 factorization transition collars are not silently included in the structural `q=pr` result.

## 13. Exact arithmetic checker

An in-memory exact-rational checker was run during the audit. It verified:

- `u_*=(1-beta-3rho)/3`;
- common exponent `7beta/6+1/3`;
- full-core cutoff admissibility iff `beta<4/7`;
- `B(lambda)=111/112` at the `4/7` wall;
- remaining crossover `rho_x=(5-8beta)/3`;
- hostile-top joint deficit `1/72`;
- two-axis entropy edge `(4beta-1)/6` and its positive distance `(5-8beta)/6` from `lambda`;
- explicit BG/PS two-axis corner exponents above.

Preserved terminal summary from the run:

```text
grid algebra PASS
b 4/7 lambda 1/7 joint deficit 0 rho_cross 1/7 entropy edge 3/14 edge-lambda 1/14
b 23/40 lambda 3/20 joint deficit 1/240 rho_cross 2/15 entropy edge 13/60 edge-lambda 1/15
b 7/12 lambda 1/6 joint deficit 1/72 rho_cross 1/9 entropy edge 2/9 edge-lambda 1/18
explicit finite-field relative: 9/16 0 BG 77/2304 PS 1/128
explicit finite-field relative: 4/7 1/7 BG 23/504 PS 1/42
explicit finite-field relative: 7/12 1/6 BG 79/1728 PS 7/288
ALL G508 EXACT ASSERTIONS PASS
```

This checker verifies exponent algebra only; it is not finite evidence for Goldbach.

## 14. Final classification before freeze

- Joint residual–Vaughan product grouping: **proved algebra/source-interface reduction from Irving Lemmas 3.2/3.4**.
- Complete structural residual-band deletion for `9/16<beta<4/7`: **positive literature-dependent component candidate; hostile duplicate required before parent promotion**.
- Exact `beta=4/7` wall for this specific Irving architecture: **proved_lemma**.
- Post-`4/7` deficit `D_best`: **proved exponent reduction/theorem target**.
- Two-axis tensor-CRT entropy improvement: **proved algebra/source-interface lemma**.
- Explicit post-`4/7` deletion from current BG/PS numbers: **NO**.
- Current vector-valued Baker/signed-residual theorem matching exact kernel: **not found in audited source set**.
- Whole U1 / transition collars / Goldbach: **OPEN**.

## 15. Completion metadata

`RESULT.md` was written first, validated, then frozen read-only. Final SHA-256:

```text
CCDB5D611A281A9EC9A41625283EA1B769E2125BE12280078631A3336239276B
```

`RESULT.sha256` contains the same hash. Post-freeze checks:
- `RESULT.md` attributes: `ReadOnly, Archive`;
- UTF-8 decode: PASS, no BOM/NUL/U+FFFD;
- `git diff --check -- outputs/G508`: PASS;
- Local Shell secret scan on `outputs/G508/*`: no findings;
- task-owned file scope: exactly `RESULT.md`, `RESULT.sha256`, `TRACE.md`.

### LWS parent-closeout race

The first attempted hash-based completion

```powershell
python -m lws child-complete goldbach-g508-260830 --completion-ref sha256:CCDB5D611A281A9EC9A41625283EA1B769E2125BE12280078631A3336239276B --json
```

was rejected with

```text
RuntimeError: child is already completed with a different completion_ref
```

A read-only `lws inspect` plus the LWS `Registry` API showed that, while this bound G508 logical session was still active, the parent closeout had already terminalized the durable child as **DEFERRED FUTURE RESEARCH** with immutable completion reference

```text
deferred-future-research:file:synthesis/PARENT_ROUTE_221_project_closeout.md#sha256=9feb87d503c62c500db5146015694fea6337332ffcf47fab7ef99193fe331a3a
```

The stored parent task is `goldbach-main-260828`; the child remains bound to this logical session `s_f56871834da68cd4a4b664f8`. `PARENT_ROUTE_221_project_closeout.md` explicitly lists `G508` among tasks reclassified as deferred future research. No raw SQLite edit, protocol rewind, or completion-ref overwrite was attempted.

Replaying the already-stored reference through normal `child-complete` succeeded idempotently and returned:

```json
{
  "child_task_id": "goldbach-g508-260830",
  "durable_task_status": "completed",
  "completion_ref": "deferred-future-research:file:synthesis/PARENT_ROUTE_221_project_closeout.md#sha256=9feb87d503c62c500db5146015694fea6337332ffcf47fab7ef99193fe331a3a",
  "generation": 0,
  "protocol_revision": 1,
  "legacy_task_state": "COMPLETED"
}
```

Therefore the durable child is terminal/completed, but **LWS cannot attach the later G508 RESULT hash because the earlier parent closeout completion reference is immutable by design**. The mathematical artifact hash above is the authoritative checksum for this late-completed research result. No mathematical content in `RESULT.md` changed after freezing.
