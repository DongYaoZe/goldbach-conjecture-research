# G331 TRACE — constructive vdC/dispersion attack on matched-moving-shift H3

## Session and scope
- Durable child: `goldbach-g331-260830`.
- Logical session: `s_88ba4f3b6e7488fe34ab31b6`; active run `r_c64ebf55b0dc67bfbe5772f0`.
- Read independently before research: `00_RESEARCH_PROTOCOL.md`, `tasks/G331.md`, Routes126 and 131, cited G308 result/trace, Routes105/106/109/121/123, and the primary theorem interfaces listed below.
- G331 is not tagged as an independent duplicate, so no sibling-blindness rule applies.
- Fixed even `N` is adversarial throughout. No target averaging is introduced.
- Only project writes are under `outputs/G331`. No Lean/lake; no push.
- Goldbach remains OPEN.

## 1. Primary matched-h object
Route131/G308 gives, exactly,

`C_h(N) = sum_y nu_R(y) nu_R(y+h) Lambda(N-y) Lambda(N-y-h)`

for `h>=1`, where

`nu_R(n)=mu(n) 1_{s_R(n)<=R}` and `R=exp((loglog(3N))^3)`.

A sufficient Route131 closure is an averaged bound

`sum_{1<=h<H} |C_h(N)| << N H / L^(2+2 delta)`, `L=log N`,

for an admissible `H`, uniformly for every fixed even `N`.

The task instruction is therefore followed literally: **open `nu_R` only after this differencing has created `h`.**

## 2. Exact Route109 opening after differencing
Route109 gives the unique convolution factorization

`nu_R = b_R * a_R`,

where

`b_R(s)=mu(s)1_{s<=R}`,
`a_R(u)=mu(u)1_{P^-(u)>R}`.

Thus

`C_h(N) = sum_{s,t<=R} mu(s)mu(t) sum_{t v-s u=h} a_R(u)a_R(v) Lambda(N-su)Lambda(N-tv)`.

All nonzero terms have squarefree `s,t,u,v`; the primes of `s,t` are <=R and those of `u,v` are >R.

This is an exact opening, not a positive sieve majorant and not a q-cell decomposition.

## 3. Gcd-collapse forced by the genuine h-average
Put

`g=(s,t)`, `s=g a`, `t=g b`.

Because `s,t` are squarefree, `g,a,b` are squarefree and pairwise coprime. The relation becomes

`g(bv-au)=h`.

Therefore every nonzero term automatically satisfies

`g | h`.

Write

`h=g ell`, so `bv-au=ell`.

This is the first useful new restriction: for the Route131 choice `1<=h<H<R`,

`g <= h < H`.

Hence the **common small-radical part is forced to be at most the differencing length**, even though `s,t` separately range up to the much larger subpower cutoff `R`.

More gcd information follows from roughness. For `0<h<R`:

1. `(a,ell)=1`: if `p|a,ell`, then `p<=R`; from `bv=au+ell`, `p|v`, contradicting `P^-(v)>R`.
2. `(b,ell)=1` symmetrically.
3. `(u,b)=(v,a)=1` because `u,v` are R-rough while `a,b` only use primes <=R.
4. `(u,v)=1`: a common prime `p` would satisfy `p>R` and `p|ell`, impossible since `0<ell<h<R`.

Thus

`(ab,ell)=1`, `(u,v)=1`,

and the affine relation has the unique progression form

`u == -ell * a^{-1} (mod b)`,
`v=(a u+ell)/b`.

The common selector sign cancels exactly:

`mu(s)mu(t)=mu(ga)mu(gb)=mu(a)mu(b)`.

So define the one-variable moving-coefficient cell

`T_{g,a,b,ell}(N)`
` := sum_{u: b|(a u+ell), ga u+g ell<N}`
`      mu(u)mu((a u+ell)/b)`
`      1_{P^-(u(a u+ell)/b)>R}`
`      Lambda(N-ga u)Lambda(N-ga u-g ell)`.

Then, exactly,

`C_h(N) = sum_{g|h} sum_{ga<=R,gb<=R; g,a,b pairwise coprime; (ab,h/g)=1}`
`           mu(a)mu(b) T_{g,a,b,h/g}(N)`.

The two prime forms are separated by exactly the same shift

`h=g ell`.

After writing the progression variable as `u=u_0+bw`, all four nontrivial arithmetic factors are affine forms in the same variable `w`:

- rough Mobius form `u_0+bw`;
- rough Mobius form `v_0+aw`;
- prime form `N-ga(u_0+bw)`;
- prime form `N-ga(u_0+bw)-g ell`.

This is the first exact moving-coefficient theorem geometry.

## 4. Finite exact checker
`outputs/G331/checker.py` verifies, for `R=5,7,11,13` and 1864 nonzero matched opening tuples:

- `nu_R=b_R*a_R` coefficientwise and uniqueness of its nonzero opening;
- `tv-su=h`;
- `g=(s,t)|h`;
- pairwise coprimality of `g,a,b`;
- `(ab,ell)=1`, `(u,v)=1`, `(u,b)=(v,a)=1` for `0<h<R`;
- `v=(au+ell)/b`;
- exact cancellation of the common `g` Mobius sign.

The checker passed in the live session.

## 5. Positive region: arbitrary-log deletion of large common selector gcd
The exact condition `g|h` gives a genuinely useful region that can be removed without any theorem on primes.

Let `1<=G<H<R` and let `C_h^{g>G}` be the subfamily of the exact opening with `(s,t)=g>G`. After preserving all signs to this exact subfamily, take absolute values. Since `|Lambda|<=L`, for fixed `g,a,b,ell` the number of possible `u` is at most

`N/(g a b)+1`.

Here `ga,gb<=R`, so `gab<=R^2/g`. Since `R^2=N^{o(1)}`, for sufficiently large `N` the `+1` is absorbed by `O(N/(gab))`. The number of `ell` with `g ell<H` is `O(H/g)`. Therefore

`sum_{h<H}|C_h^{g>G}(N)|`
` << N H L^2 sum_{G<g<H} g^(-2)`
`       (sum_{a<=R/g} 1/a)(sum_{b<=R/g}1/b)`
` << N H L^2 (log R)^2 / G`.

Hence, for every fixed `A>0`, taking

`G=L^(A+3)`

(and then any fixed `K>A+4` with `H=L^K`) gives, for large `N`,

`sum_{h<H}|C_h^{g>G}(N)| <<_A N H / L^A`,

because `(log R)^2=(loglog N)^6<=L` eventually. Also `H<R` automatically for fixed `K`.

### Reusable lemma
**Matched common-radical truncation lemma.** For every fixed `A>0`, the Route131 matched-h average may, at cost `O_A(NH/L^A)`, be restricted to exact Route109 openings with

`(s,t)=g <= L^(A+3)`

provided `H=L^K`, `K>A+4`.

This is a real nonempty positive region: large common selector radicals are deleted with arbitrary logarithmic savings while retaining both selector signs and the prime pair until the final elementary counting step.

It does **not** make `s` and `t` individually polylogarithmic; only their common part is truncated.

## 6. The residual g=1 atom
The surviving family includes the exact cell

`g=a=b=1`,

namely

`T_ell^rr(N)`
` = sum_u mu(u)mu(u+ell)`
`     1_{P^-(u(u+ell))>R}`
`     Lambda(N-u)Lambda(N-u-ell)`.

For `ell<R`, roughness implies `(u,u+ell)=1`, but this does not furnish cancellation. This cell is a fixed-target **matched rough-Chowla / prime-pair correlation**: the same `ell` simultaneously moves the two Mobius arguments and the two prime arguments.

Any localization-stable theorem on the small-g family that permits selecting `g=a=b=1` must control this atom. Thus the Route121/126 no-free-lunch obstruction reappears in the new coordinate in a sharper form.

## 7. Which average makes fixed N harmless?
The only genuine new average created before opening the selector is

`h`, equivalently `ell=h/g` after the gcd split.

The variables `s,t,a,b` are selector decomposition variables; averaging them is not a substitute for target averaging. Fixed `N` remains only as the fixed intercept in the two prime forms

`N-ga u`, `N-ga u-g ell`.

Therefore a usable theorem must be **uniform in this fixed intercept N** while averaging over `ell` (or `h`). No averaging over `N` is needed or allowed.

This answers the task's quantifier question precisely: **the h/ell average is the candidate that can make fixed N harmless; no currently audited theorem supplies the required matched moving-coefficient uniformity.**

## 8. Beta-sieve test: why positivity cannot be the theorem step
A beta/linear upper-bound sieve can majorize the positive conditions that `u,v` are rough or that the two prime forms are prime. But the coefficient

`mu(a)mu(b)mu(u)mu(v)`

is signed. From a positive majorant `Lambda_1 Lambda_2 <= M` one cannot infer cancellation in

`sum signed_weight * Lambda_1 Lambda_2`

by replacing the prime pair with `M`: taking absolute values first erases precisely the two rough-Mobius signs the task requires us to preserve.

Even the optimistic rough-density scale is only powers of `1/log R`, i.e. powers of `1/loglog N`, far short of the `L^{-2-2delta}` Route131 target. Thus beta sieve is useful only after a signed dispersion theorem or on an already-negligible exceptional set; it is not itself a legal closure mechanism here.

## 9. Primary theorem ledger and exact near-misses

### 9.1 Lichtman — shifted primes / higher Mobius correlations
J. D. Lichtman, *Averages of the Mobius function on shifted primes*, arXiv:2009.08969v2 (20 Oct 2021).

Primary PDF inspected.

- Theorem 1.1, printed p.1: averages `sum_{h<=H}|sum_{p<=X}mu(p+h)|`; requires `log H/log_2 X -> infinity` qualitatively, and gives a quantitative `log^(1/3-delta) X` saving when `H=X^theta`.
- Theorem 1.3, printed p.2: for `H>(log X)^300`, averages Mobius shifts `h_j` against a **fixed** prime tuple `prod_i Lambda(n+a_i)`; the tuple `A={a_i}` is fixed and the same for all averaged shifts.
- Theorem 6.2, printed p.21: technical averaged Chowla bound with a single **fixed function `G(n)` independent of the shift tuple** and `H>(log X)^(40A)`.

Why it does not attach: in `T_{g,a,b,ell}`, the same `ell` moves both the second rough-Mobius form and the second prime form. There is no representation with a fixed `G(n)` or fixed prime tuple while `ell` is averaged. In the rough atom, choosing the Mobius variable as the base makes the primes reflected forms `Lambda(N-u),Lambda(N-u-ell)`; choosing the prime variable as base makes the Mobius forms reflected. The intercept `N` is macroscopic and adversarial, not a fixed small shift with a uniform implied constant.

Importantly, the `H` range itself is not the main obstruction: by choosing the vdC exponent `K` large, one may have `H=L^K>(log N)^(40A)` while still `H<R`. The blocker is the matched moving coefficient / fixed-N reflection.

### 9.2 Matomaki-Radziwill-Tao — averaged prime pairs
K. Matomaki, M. Radziwill, T. Tao, *Correlations of the von Mangoldt and higher divisor functions I. Long shift ranges*, arXiv:1707.01315v3 (18 Feb 2019).

Primary PDF inspected.

- Theorem 1.3(i), printed p.8: for `X^(8/33+eps)<=H<=X^(1-eps)`, the unweighted prime-pair correlation `sum_{X<n<=2X} Lambda(n)Lambda(n+h)` has the expected asymptotic with arbitrary logarithmic error saving for all but `O(H log^{-A}X)` shifts.
- The same theorem's part (iv) averages the Goldbach target `N` itself over `[X,X+H]`; that quantifier is forbidden for G331's fixed adversarial `N` unless independently uniformized.

Why (i) does not attach: it has no arbitrary bounded coefficient depending on the same `h`; multiplying by `nu_R(N-n)nu_R(N-n-h)` is exactly the unresolved matched coefficient. Part (iv) averages `N`, the wrong variable.

### 9.3 Matomaki-Radziwill-Tao averaged Chowla
K. Matomaki, M. Radziwill, T. Tao, *An averaged form of Chowla's conjecture*, arXiv:1503.05121.

The primary arXiv statement gives averaged cancellation of Mobius/Liouville shift correlations for `H->infinity`, but without the simultaneous moving prime-pair weight. It controls the Mobius system after averaging shifts, not the product of that system with the prime system moved by exactly the same shift.

### 9.4 Large-modulus prime AP/sieve interfaces
Maynard's *Primes in arithmetic progressions to large moduli III: Uniform residue classes* (arXiv:2006.08250) and Lichtman's *Primes in arithmetic progressions to large moduli, and Goldbach beyond the square-root barrier* (arXiv:2309.08522) were inspected as dispersion/sieve candidates. Their theorem-facing averages are over structured moduli/residue classes and prime AP discrepancies. They do not provide a theorem for the four-affine-form signed family above, and a positive sieve extraction would erase the rough-Mobius signs. No claim from these sources is invoked in the positive lemma.

## 10. h-averaged Type-I/II attempts
Opening either `Lambda` by a divisor identity after the matched-h transform does create Type-I/II variables, but the opposite prime factor remains multiplied by the moving two-Mobius coefficient. Applying ordinary Cauchy to make the prime progression theorem available yields the positive energy already ruled out by Route126/G308.

Opening both `Lambda` factors replaces the prime pair by two divisor products constrained to differ by `h`; opening both selectors then creates four Mobius signs on a near-diagonal product equation. This is a coordinate expansion of the same matched obstruction, not a theorem attachment.

The post-difference Route109 opening is therefore the cleanest stopping point: it reduces the selector geometry to a one-variable four-affine-form family and isolates a polylog common-gcd range without destroying signs.

## 11. First exact theorem target after the positive truncation
For fixed `A,delta>0`, choose `K>A+4`, `H=L^K`, and `G=L^(A+3)`. By the common-radical truncation lemma it suffices, up to `O_A(NH/L^A)`, to control `g<=G`.

A clean stronger-than-necessary theorem that preserves the `a,b` selector signs is:

**MC(g) target.** Uniformly for every sufficiently large fixed even `N` and every squarefree `g<=G`,

`sum_{1<=ell<H/g}`
` | sum_{ga<=R,gb<=R; g,a,b pairwise coprime; (ab,ell)=1}`
`       mu(a)mu(b) T_{g,a,b,ell}(N) |`
` <<_{delta} N H / (g^2 L^(2+2delta))`.

Summing this over `g` and adding the arbitrary-log `g>G` tail proves Route131's sufficient estimate.

This target is deliberately **not** localized in `a`, `b`, slope, `k`, or an artificial q cell. The full selector signs `mu(a)mu(b)` are retained until the theorem step. It is uniform in fixed `N`, and its only new averaging variable is `ell`.

The `g=1` case contains `a=b=1`, so MC(g) honestly confronts the rough matched atom rather than hiding it behind localization.

## 12. Classification
- Opening `nu_R` after differencing via Route109: **EXACT**.
- Relation `tv-su=h`: **EXACT**.
- Common-radical collapse `(s,t)=g|h`: **EXACT**.
- For `h<R`, `(ab,ell)=1` and `(u,v)=1`: **PROVED elementary + finite checked**.
- Four-affine-form moving-coefficient representation: **EXACT**.
- Arbitrary-log deletion of `g>L^(A+3)` in the h-average: **PROVED elementary**.
- Fixed `N` made harmless by an existing theorem: **NO**; the needed average is `h/ell`, but current theorems do not carry the same shift through both systems.
- Beta sieve alone closes the signed family: **NO** (sign loss / parity obstruction).
- MRT prime-pair average closes it: **NO** (moving coefficient absent).
- Lichtman shifted-prime theorem closes it: **NO** (fixed prime tuple/fixed G, wrong moving geometry).
- Small-g MC(g) target: **OPEN**.
- Goldbach conjecture: **OPEN**.

## 13. Source provenance addendum
Local SHA-256 values inspected for this child:

- `00_RESEARCH_PROTOCOL.md`: `67fac6d6ac80dd8ba8158a0b240474d182701bcbe4b7fbc4e40ee5d4687e7ad3`.
- `tasks/G331.md`: `f7dabeb458c655e23979aa1ecc2e9d024c845fb036fdd37c2e10e00ae32612b0`.
- Route126: `41caade004bc47cdfbe41436e2476382cc5d2db4f47a066aac678aaab6f59229`.
- Route131: `7674fa5c816f684f1073cb49f8804236d576fcb183c936233426185beac893bb`.
- Route109 (`PARENT_ROUTE_109_nonboundary_Mobius_selector.md`): `0e4fcaddd895ed0d49b4c2df9ff66e07e4de72f95a8354e16d7e677543149fe5`.
- cited G308 `RESULT.md`: `b3fad947e28281a82f1f2f8b8860e9d67b00ad945fd191c244dbdf34ee46056a`.
- cited G308 `TRACE.md`: `da4d910e5f71bcc94ddb86bf2325a58fa3df9f274c8283416d492879df18ef62`.

External primary sources were read from their arXiv current versions:
- Lichtman, arXiv:2009.08969v2; exact theorem pages p.1, p.2, p.21.
- Matomaki–Radziwill–Tao, arXiv:1707.01315v3; Theorem 1.3 on printed p.8.
- Matomaki–Radziwill–Tao, arXiv:1503.05121v3; Theorem 1.1 on printed p.2. This theorem gives, for `10<=H<=X`, averaged Liouville correlations with quantitative factor `(loglog H/log H + log^{-1/3000}X)`; it still has no simultaneous moving prime-pair weight.

The last point sharpens the near-miss: the pure Mobius/Liouville h-average is available even for slowly growing H, but the theorem itself notes that gains substantially beyond `1/log H` are outside its method. More importantly for G331, the matched prime pair is absent.

## Freeze / integrity
- `RESULT.md` frozen at SHA-256 `2c9a7327acd148f58602d5885ea792e1f52f6cdee04c757a7281b3537dace2bf`.
- Sidecar: `outputs/G331/RESULT.sha256`.
- Freeze rule active: **RESULT.md must not be modified after this point.**

## Current-parent recheck and terminal validation
A concurrent parent update introduced Route134 during G331's run. Before durable completion, G331 re-read the current files:

- Route131 SHA-256 remains exactly `7674fa5c816f684f1073cb49f8804236d576fcb183c936233426185beac893bb`, the same hash already recorded above.
- New Route134 (`PARENT_ROUTE_134_matched_shift_is_short_interval_energy_guardrail.md`) SHA-256 is `096b00f95fdaee26328b818440b55afabd05c20c129c45b182cdf7d1cb9ea1c1`.

Route134 observes the exact Fejer identity for `f_N(n)=Lambda(n)nu_R(N-n)`: generic signed h-differencing is the short-interval L2 energy of the original fixed-N hard sequence. This does **not** invalidate the exact G331 decomposition, the `g=(s,t)|h` lemma, or the arbitrary-log `g>G` truncation. It sharpens their interpretation: `h/ell` is the new indexing variable created before selector opening, but it is not automatically an *independent arithmetic averaging family*. The open MC(g) target should therefore be read as a structured theorem target inside the same short-interval-energy hard core, not as evidence that generic vdC itself has decoupled the problem.

Final validation after RESULT freeze:

- `RESULT.md` SHA-256 recheck: `2c9a7327acd148f58602d5885ea792e1f52f6cdee04c757a7281b3537dace2bf` (unchanged).
- `RESULT.md` marked read-only; hash unchanged.
- Owned G331 tree contains exactly four ordinary files: `checker.py`, `RESULT.md`, `RESULT.sha256`, `TRACE.md`.
- Path/reparse violations: `0`.
- `git status --porcelain -- outputs/G331`: only `?? outputs/G331/`.
- `git ls-files --others --exclude-standard -- outputs/G331` lists exactly those four files.
- `git diff --check -- outputs/G331`: no diagnostics.
- `secret_scan` over `outputs/G331/**`: no findings.
- Global repository state contains many pre-existing/concurrent modifications and untracked project trees; none are attributed to G331.
- The only deliberate mutation outside the Goldbach project workspace was the required LWS durable-session metadata/bind/completion operation in the LWS repository.
- No Lean/lake command was run. No push was run.

All G331 project artifacts are final. `RESULT.md` remains frozen and must not be modified.
