# G89 TRACE — cross-low/high divisor recombination audit

Date: 2026-08-29
Durable child: `goldbach-g89-260829`
Logical session: `s_c3c3b4cd7410c7128dd6fea6`
Active run: `r_3c37f534cc046ab519845870`

Scope: hostile independent audit. Only `outputs/G89` may be written. No Lean/lake. No push.

## 1. Session / protocol

- Started a new durable logical session in Goal mode and bound `goldbach-g89-260829` to it.
- Read `00_RESEARCH_PROTOCOL.md` and `tasks/G89.md`.
- Required question: can Route053's canonical `Omega=3` low-complement coefficient `-log p3` be absorbed by the matching Route006 low-divisor physical mass without spending the Route008/010 positive margin? Full-divisor tautological recombination is explicitly disallowed as an answer.

## 2. Required inputs read

Read in full:

- Routes 005, both Route006 formulations, 008, 010, 014, 053, 054;
- G70, G74, G80, G81 TRACE/RESULT;
- for factor-scale hostile checking, G54 and Route035.

Key predecessor facts retained but rechecked algebraically below:

1. `S1(alpha)=mathfrak S(N)N+O_A(N/log^A N)` at the BV hyperbola.
2. Route008/010 final positive squarefree margin is only `~ e^gamma N/log N` in the worst primorial-like regime, despite the much larger `S1` main term.
3. Route053 mutual-high canonical `Omega=3` pair has coefficient `log(p3/(p1p2))`; its low-complement remainder `k=1,p1,p2` has coefficient `-log p3`.
4. G80/Route054 show the isolated `-log p3` physical remainder is genuinely critical at fixed factor scale and is not uniformly `o(N/log^2 N)`.
5. G70/G74 require the whole unfiltered centered mean to be removed before factor-sensitive physical recombination.

## 3. Exact divisor-side rederivation

For squarefree `m` define

`L_alpha(m) = - sum_{d|m, d<=alpha} mu(d) log d`,

`H_alpha(m) = - sum_{d|m, d>alpha} mu(d) log d`.

Then the exact von Mangoldt identity gives

`L_alpha(m)+H_alpha(m)=Lambda(m)`.

For the canonical critical three-prime complement

`m=p1 p2 p3`, `p1<p2<p3`,

with `p1,p2<alpha` but `A=p1p2>alpha` and `p3>alpha`, the low divisors are `1,p1,p2`; therefore

`L_alpha(m)=log p1+log p2=log A`.

The full high-divisor coefficient is

`H_alpha(m)=-log A`.

Route053 splits the latter exactly as

`H_alpha(m) = R_root(m)+Q_lowcomp(m)`

with

`R_root = log(p3/A)`,

`Q_lowcomp = -log p3`.

Hence

`L_alpha + Q_lowcomp = log(A/p3) = -R_root`,

and

`L_alpha+R_root+Q_lowcomp=0`.

This proves an exact cross-low/high cancellation on each selected squarefree `Omega=3` complement. But it also shows the price: to absorb the derivative-sized `-log p3`, one spends essentially all of the selected positive low-divisor coefficient `log A`; because `A,p3` are in the mutual root band, `log p3/log A=1+O_L(loglog N/log N)`.

There is no cheaper exact matching low-divisor term: `S1` supplies `log A`, not `log p3`. The mismatch is exactly the already-small Route053 root first difference.

## 4. Non-circular partial recombination candidate

Let `C` be any divisor-side-independent selected family of squarefree canonical `Omega=3` complements satisfying the preceding cutoff geometry. Define

`A_C(N)=sum_{m in C} Lambda(N-m) log(p1p2)`.

The selected `S1` contribution equals `+A_C`; the complete selected `S2` physical contribution equals `-A_C`. Therefore deleting **only this selected family** from both sides is an exact identity and leaves the Goldbach convolution unchanged.

This is not yet the forbidden whole-divisor tautology provided `C` is a genuinely proper factor sector and the complement is still controlled independently. Its analytic value depends entirely on whether `A_C` is small compared with the Route008/010 margin.

## 5. First factor-scale budget warning

For one fixed quarter–quarter–half multiplicative box, the same two-linear-form upper-sieve count as G80 gives a selected low-divisor cost of natural order/bound

`A_C(box) <= (local singular factor) * N/log^2 N`

up to fixed/polylog shell factors. Thus finitely or polylogarithmically many such boxes cost `o(N/log N)` and do not alter Route010's leading `e^gamma N/log N` margin.

However, this conclusion cannot be extended automatically over the full ordered factor-scale strip. If `A=p1p2~sqrt(N)` and the least factor `p1` ranges through a fixed exponent interval `N^g <= p1 <= N^(1/4)`, dyadic aggregation has order `log N` boxes. Equivalently the semiprime scale count contains the integral

`I(g)=int_g^(1/4) du/[u(1/2-u)] = 2 log((1/2-g)/g)`.

For Li/Wu's `g=1/2-3/11.49=0.238903394...`, `I(g)=0.177662427...`, a nonzero constant. Hence the two prime-density logarithms in one factor box aggregate to only one logarithm globally: the natural full-strip cost rises from `N/log^2 N` to `N/log N` (with the Goldbach local factor).

This is exactly the factor-scale logarithm warned about in G70/G74. It is the critical point to quantify next against Route010/014 rather than treating the local-box cancellation as a global proof.

## 6. Primary-source check

Read the cached current Huang--Li v2 TeX directly at

`outputs/G35/hl_v2_src/Huang-Li_CANT_2019_updated.tex`

(read-only). The source states the exact Mobius inversion

`Lambda(n)=sum_{d|n} mu(d) log(1/d)`,

defines `Lambda_alpha` and `widetilde Lambda_alpha` by `d<=alpha` and `d>alpha`, and then defines `S1(alpha)` and `S2(alpha)` after inserting `mu^2(N-n)`. The source also explicitly changes the high divisor to the complementary divisor `k` with the moving condition `k<(N-n)/alpha`. Thus the G89 cross-low/high algebra is performed on the same physical split as the primary source; the exact Route006 triangular moving endpoint is retained rather than Huang--Li's later rectangularized equation-(18) step.

## 7. Balanced box: exact deletion is budget-safe

Let `C_bal(B)` be a selected canonical `Omega=3` factor box with

- `p1,p2` in a fixed dyadic (or polylogarithmic quarter-root) shell,
- `A=p1p2` and `p3` in the mutual root band,
- the exact ordering, squarefree, coprimality and product cutoff retained.

The deletion cost is

`A_C(N)=sum_{C_bal} log(A) Lambda(N-A p3)`.

Fixing `p1,p2`, the remaining proper-prime conditions are the two linear forms

`p3`, `N-A p3`.

The standard dimension-two upper sieve used in Route035/G80 gives, in one fixed box,

`A_C(box) << mathfrak S(N) N/log^2 N`

(up to a harmless `1+o(1)` from the large prime factors of `A`; prime-power/nonprimitive sectors are power-negligible by the same CRT argument as G80). Since uniformly `mathfrak S(N)<<loglog N`, any fixed number of boxes, and more generally a polylogarithmic quarter shell with only `(loglog N)^{O(1)}` boxes, has

`A_C = N (loglog N)^{O(1)}/log^2 N = o(N/log N)`.

Now retain the whole unfiltered Route006 block mean. Write the original parent decomposition as

`tilde r(N)=B(N)+E(N)+tiny`,

where

`B(N)=mathfrak S(N)(N-C_mu(N)) >= (e^gamma-o(1))N/log N`.

Deleting `C` from the physical `S1` and physical `S2` changes

`B -> B_C=B-A_C`,

`E -> E_C=E+A_C`,

and leaves the total unchanged. If `A_C=o(N/log N)`, then under a Goldbach counterexample

`E_C <= -(e^gamma-o(1))N/log N`.

With Route010's

`J=log N/(2 log 2)+O(loglog N)`

remaining dyadic blocks, one still forces

`E_{C,H} <= -(2 e^gamma log 2-o(1)) N/log^2 N`

for at least one modified block. Thus the leading Route010 constant survives the balanced-box deletion.

This is a genuine way around G80's isolated-box obstruction: G80 proved that the low-complement mass in a fixed box can itself be `Omega(N/log^2 N)` along infinitely many even targets, but the matching positive `S1` mass has the same size and may be spent exactly; `N/log^2 N` is still one full logarithm below the global Route010 reserve.

## 8. Full internal factor-scale strip: the same maneuver is not budget-safe

The local conclusion fails if one deletes the entire ordered residual-`P1` scale strip at once.

Keep `A=p1p2` in a root-size interval and allow the least factor to range through a fixed exponent interval

`N^g <= p1 <= N^(1/4)`, `p2=A/p1`,

with Li/Wu `g=0.238903394...`. Prime counting over the internal factor scale gives

`# {(p1,p2): A~sqrt N} ~ (sqrt N/log N) * I(g)`

at scale level, where

`I(g)=int_g^(1/4) du/[u(1/2-u)] = 0.177662427...`.

The nonzero integral is exactly the logarithm lost by summing `O(log N)` dyadic internal-factor boxes. Combining with the same two-linear-form prime-pair sieve leaves only the full-strip bound/natural scale

`A_C(full strip) << mathfrak S(N) N/log N`

(up to root-shell polylogarithms), not `o(N/log N)`.

This scale is genuine, not merely a weak upper bound. A PNT averaging construction analogous to G80 proves that a fixed-width substrip already satisfies

`A_C(N) >= c N/log N`

for infinitely many even targets. Sketch: take `p1` over a fixed exponent interval strictly inside `(g,1/4)`, choose `p2` so `p1p2` lies in `[0.42 sqrt X,0.43 sqrt X]`, choose `p3` in `[0.45 sqrt X,0.46 sqrt X]`, choose a prime `q` in `[X,1.01X]`, and set `N=p1p2p3+q`. All Route006 cutoff/order/squarefree conditions hold for large `X`. PNT plus partial summation gives `>>sqrt X/log X` admissible `(p1,p2)` pairs, `>>sqrt X/log X` choices of `p3`, and weighted prime mass `sum_q log q >> X`; the extra coefficient `log(p1p2)~(1/2)log X` yields total selected `S1` mass `>>X^2/log X` over only `O(X)` even targets. Pigeonhole gives the claimed infinite subsequence.

Therefore a uniform theorem `A_C(full strip)=o(N/log N)` is false. This does not identify Goldbach counterexamples, but it forbids treating the full strip as a uniformly negligible deletion cost.

## 9. Why a tiny fraction of `S1` can still exhaust the parent margin

The full `S1` main term is `mathfrak S(N)N`, so a full-strip deletion of size `mathfrak S(N)N/log N` uses only about a `1/log N` fraction of `S1`.

But Route010's positive reserve is not `S1`; it is

`B(N)=mathfrak S(N)(1-A(N))N`.

For primorial-like support,

`B(N)~e^gamma N/log N`,

while `mathfrak S(N)~e^gamma loglog N`. Hence a deletion of the natural full-strip size `mathfrak S(N)N/log N` can be larger than the entire worst-case reserve by a factor of order `loglog N` even though it is a vanishing fraction of `S1` itself.

This is the central hostile budget point: one may not spend `S1` according to its huge main term; one must spend it against the much smaller joint Route008/010 margin.

## 10. Route014 support-aware refinement

A convenient normalized comparison is

`A_C(full strip)/B(N) roughly <= 1/[log N * (1-A(N))]`

(up to fixed/polylogarithmic sieve factors), because the common singular factor cancels.

Route014's least-missing-prime parameter `q` shows three regimes.

1. **Early hole, `q^2=o(log N)`:** the Route014 reserve is much larger than `mathfrak S(N)N/log N`; the full-strip deletion is asymptotically affordable (modulo the harmless root-shell polylog factors).
2. **Transition, `q^2~log N`:** Route014 gives reserve of order `N loglog N/log N`; the full-strip deletion has the same possible order because `mathfrak S(N)` is then itself of order `loglog N`. An explicit normalized constant is required; current black-box upper sieve bookkeeping does not supply the needed strict inequality.
3. **Dense/primorial-like support, `q^2>>log N` and in particular `q~log N`:** the reserve falls to the universal `~e^gamma N/log N`, while the possible deletion cost remains `mathfrak S(N)N/log N`; no positive remaining margin is guaranteed.

Thus Route014 can protect this recombination away from the worst support regime, but it does not make the full-strip operation universally safe.

## 11. Omega-by-Omega disposition

- `Omega=3`, balanced/polylog quarter shell: **exactly deletable and budget-safe**. This removes both the G80 low-complement derivative and the Route053 mutual-high first difference for that selected shell.
- `Omega=3`, full internal ordered factor strip: **exactly deletable algebraically but not universally budget-safe**; factor-scale aggregation raises the cost to the parent-margin scale.
- canonical balanced `Omega=4`: do **not** spend `S1`. Route035/G57 already makes its physical high contribution `o(N/log^2 N)` absolutely. Pointwise full-divisor deletion would unnecessarily consume positive `S1` mass.
- other composite `Omega`: the identity `L_alpha+H_alpha=0` always permits complete fixed-`m` deletion on squarefree composite support, but iterating this indiscriminately is exactly the forbidden return to the full von Mangoldt tautology. Each selected sector needs an independent margin budget.
- `Omega=1`: the full divisor coefficient is `Lambda(m)`, not zero; it is the actual prime side and cannot be canceled by this composite identity.

The admissible operation is therefore selective: define a proper `m`-measurable factor sector first, remove all of its low and high divisor contributions together, keep the global mean unfiltered, and prove the positive `S1` mass spent is below the Route010/014 reserve.

## 12. Current hostile verdict

G89 finds a real but local escape from G80: **the balanced canonical `Omega=3` box can be canceled exactly against its matching `S1` low-divisor mass without harming the leading global margin.** The operation is non-circular because only a proper, quantitatively cheap factor sector is removed.

It does **not** extend for free to the whole ordered `Omega=3` factor-scale band. Across a fixed exponent width, scale aggregation spends one logarithm; the `S1` cost rises to `N/log N` (with the singular factor), a scale that can exhaust the Route010 worst-case reserve. The next parent task must therefore split balanced and unbalanced internal scales: use this exact recombination only where its `S1` budget is `o(N/log N)`, and attack the remaining unbalanced `Omega=3` strip by a different Type-I/dispersion/switching mechanism or prove a support-coupled constant compatible with Route014.

## 13. Final validation / completion

- `recombination_probe.py` rerun: all coefficient and scale-integral assertions passed.
- `RESULT.md`: 89 display-math openings and 89 closings; zero trailing-whitespace lines.
- `TRACE.md`: zero trailing-whitespace lines before this completion append.
- A first `child-complete --help` query was accidentally run from the Goldbach workspace and failed with `No module named lws`; no file was changed. Retried from the required LWS repo and obtained the correct CLI syntax.
- Frozen `RESULT.md` SHA-256 matched independently under PowerShell and Python:

`25bb705106bcd0442ca0a86d9d3b8769cc2d52fef945d9036cca2b7f294709d0`

- Completion reference:

`sha256:25bb705106bcd0442ca0a86d9d3b8769cc2d52fef945d9036cca2b7f294709d0`

- LWS `child-complete` returned `durable_task_status=completed`, `generation=1`, `protocol_revision=4`, `legacy_task_state=COMPLETED`.
- No Lean/lake command was run. No push was performed. All new G89 files remain under `outputs/G89/`.
