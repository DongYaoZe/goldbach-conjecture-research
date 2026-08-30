# G34 TRACE

## 2026-08-28 — initialization

- Continued G34 after G33 completed. The earlier provisional G34 logical session had been cancelled before binding and before any G34 output was written; this is a fresh durable session.
- New Local Shell logical session: `s_934a6754bbbc5b8375400adc`; active run `r_3c1c130572a131dfe35dc585`; Goal mode enabled.
- Bound to LWS child `goldbach-g34-260828` successfully from `D:\Documents\tools\localshell-web-supervisor`.
- Read `00_RESEARCH_PROTOCOL.md`, `tasks/G34.md`, and `synthesis/PARENT_ROUTE_005_huang_li_eq18_repair.md`.
- Write scope remains only `outputs/G34/`. No local Lean compilation; no push.
- Important context: the parent route has since incorporated other audits and labels itself independently audited. This does not change G34's task: I will independently re-derive Sections 5–8 and try to break them.

## Audit targets

1. Main term and the finite-`b` to infinite-`b` extension with extra `dK`.
2. Euler-product coefficient.
3. Huang–Li Lemma 2 and weighted Abel summation, especially uniformity in `N`, range `R=N^theta`, the `R^(1/2)` split, and the singular-series constant.
4. Cantarini Theorem 7: whether endpoint-only diagonal input can nevertheless control the lower endpoint/missing wedge through a different identity; distinguish proof gap from theorem falsity.
5. Current-version / correction search in primary literature.

## Main-term audit — independent derivation

Starting from the wedge after the squarefree expansion and ordinary-EH main term, the relevant main term is

`M_W = K sum_{d<=alpha} mu(d) log(1/d) d sum_{b<=B,(bd,N)=1} mu(b)/phi([b^2,d])`,

with `alpha=N^theta`, `K=(N-1)/alpha`, and the squarefree restrictions implicit through `mu`.

For squarefree `b,d`,

`1/phi([b^2,d]) = phi((b,d))/(b phi(b) phi(d))`.

Hence the absolute infinite-`b` extension tail is bounded by

`K log(alpha) T(B,alpha)`,

where

`T(B,alpha)=sum_{d<=alpha} d/phi(d) sum_{b>B} (b,d)/(b phi(b))`.

Using `(b,d)=sum_{r|(b,d)} phi(r)`, writing `d=r d1`, `b=r b1`, and `phi(rs)>=phi(r)phi(s)`, I get

`T <= alpha sum_{r<=alpha} [1/(r phi(r))] U(B/r)`,

`U(x)=sum_{m>x} 1/(m phi(m))`.

My first safe bound was `U(x) << log log(3x)/x`, which already suffices and gives `T << alpha log B log log B/B`. On a second check, the parent’s sharper bound is also valid: from the standard average `sum_{m<=X} m/phi(m) << X`, partial summation gives

`U(x)=sum_{m>x} 1/(m phi(m)) = sum_{m>x} (m/phi(m))/m^2 << 1/x` for `x>=1`,

and `U(x)=O(1)` for `0<x<1`. Hence

`T(B,alpha) << alpha log(alpha)/B`,

and therefore

`extension tail << K alpha log N log(alpha)/B <= N (log N)^2/B`.

With Huang–Li's actual `B=(log N)^(A+4)`, this is `O_A(N/(log N)^A)` with spare logarithmic powers. Thus the extra `dK` factor does not break the repair, and the cleaner W8 bound is justified.

## Euler-product coefficient audit

For fixed squarefree `d` with `(d,N)=1`, after extending `b` to infinity,

`sum_{(b,N)=1} mu(b) phi((b,d))/(b phi(b))`

has local factor at `p not| N`

- if `p not| d`: `1 - 1/[p(p-1)]`;
- if `p | d`: `1 - 1/p = (p-1)/p`.

Factoring out `A_p=1-1/[p(p-1)]`, the ratio in the second case is

`((p-1)/p)/A_p = (p-1)^2/(p^2-p-1) = g_N(p)`.

Therefore the inner infinite product is exactly `A(N) g_N(d)`. Multiplying the outside `d/phi(d)` proves the coefficient claimed in W9:

`M_W = K A(N) sum_{d<=alpha,(d,N)=1} mu(d) log(1/d) d g_N(d)/phi(d) + admissible tail`.

This agrees with Huang–Li Lemma 3's local-factor computation (their v2 lines/equations around (8),(9) and Lemma 3), except for the new outside weight `dK` that has just been audited separately.

## Huang–Li Lemma 2 and Abel summation audit

Primary source checked: Huang–Li, arXiv:2005.03811v2 (28 Aug 2022), Lemma 2, equations (8) and (9). Lemma 2 states that for positive even `N` and `R` with `log N << log R`,

`A(N) sum_{d<=R,(d,N)=1} mu(d) log(1/d) g_N(d)/phi(d) = S(N) + O(exp(-c_2 sqrt(log R)))`.

The proof matters for uniformity. It writes the relevant Dirichlet series as `zeta(s+1)^(-1) h_N(s)` and obtains, in the zero-free strip, `|h_N| <= exp((log N)^(1/4))` and `|h_N'| <= exp((log N)^(1/4)) log N`. Under a fixed inequality `log N <= C log R`, this is absorbed into `exp(c_3(C)(log R)^(1/4))`. Choosing `T=exp(sqrt(c log R))` then leaves `exp(-c' sqrt(log R))` once `R` exceeds a threshold depending on `C`; `c'>0` can be fixed after `C` is fixed. Thus for fixed `theta>0` and `R=N^theta`, the lemma is genuinely uniform in `N` after an asymptotic threshold depending on `theta`. The same is true uniformly for every `t` in `[R^(1/2),R]`, because `log N <= (2/theta) log t` throughout that interval.

I found a minor flaw in the literal Section 6 estimate of the parent route: from Huang–Li's pointwise bound `|a_N(d)| << (log d)^2/d`, one gets `sum_{d<=t}|a_N(d)| << (log(2t))^3`, not `(log t)^2`. This does not threaten the argument; it only changes a harmless polylogarithm. The later parent self-audit Section 10.2 already uses the correct cubic logarithm.

A cleaner partial-summation proof avoids dividing by `A(N)`. Define

`F_N(x)=A(N) sum_{d<=x,(d,N)=1} mu(d) log(1/d) g_N(d)/phi(d)`.

For `X=floor(alpha)` and `X0=X^(1/2)`, Abel summation gives exactly (up to the immaterial real/integer endpoint convention)

`A(N) sum_{d<=X} d a_N(d) = X F_N(X) - integral_1^X F_N(t) dt`.

On `[X0,X]`, Lemma 2 gives `F_N(t)=S(N)+O_theta(exp(-c_theta sqrt(log t)))`. Therefore the constant singular-series term does **not** cancel exactly: it leaves `S(N) X0`. The remaining terms satisfy

- `X*error(X) + integral_{X0}^X |error(t)|dt <<_theta X exp(-c'_theta sqrt(log X))`;
- `S(N) X0 << X^(1/2) log log(3N)` using the standard maximal-order bound for the Goldbach singular series;
- `integral_1^X0 |F_N(t)|dt <= integral_1^X0 sum_{d<=t}|a_N(d)|dt << X^(1/2)(log X)^3` because `A(N)<=1` and `g_N(d)<=1` for even `N`.

Hence

`A(N) sum_{d<=alpha,(d,N)=1} mu(d)log(1/d)d g_N(d)/phi(d)`

`<<_theta alpha exp(-c'_theta sqrt(log alpha)) + alpha^(1/2)(log N)^3 log log(3N)`.

Multiplying by `K< N/alpha` yields

`M_W <<_theta N exp(-c''_theta sqrt(log N)) + N alpha^(-1/2)(log N)^3 log log(3N) + extension_tail`,

which is `O_{A,theta}(N/(log N)^A)` for every fixed `A` and fixed `theta>0`. Thus the main-term conclusion is sound after correcting the small-range log power and retaining the `S(N)X0` boundary term.

## Cantarini Theorem 7 audit

Primary source independently fetched from arXiv export: `arXiv:2607.09110v1`, source file `dEHweight.tex`, SHA-256 `70cdb021629d28d59f4adf6e11fed252dc3e74f70e8c062b1816115f8fc182ec`. Theorem 7 (source label `thm:GB proof DIAG`) assumes the endpoint-only classical diagonal estimate (2.1):

`sum_{q<=N^theta log^C N,(q,N)=1} | sum_{n<N,n==N mod q} Lambda(n) - N/phi(q) | <<_A N/log^A N`,

plus `dEH_{mu,log}(N^(1-theta))`. Its proof then explicitly says `Continuing to follow [HL2020], we split S_2(alpha)` and writes the same rectangular `S_3-S_4` decomposition without the triangular condition. So the missing wedge is present in the displayed proof.

The wedge error after squarefree expansion needs lower-endpoint discrepancies of the form

`E(N-dK; q,N)`, with `q=[b^2,d]`, in addition to the endpoint `E(N;q,N)`. Hypothesis (2.1) supplies only the latter.

I tried four possible escapes:

1. **Partial summation in the endpoint.** This cannot manufacture information on `E(y;q,N)` from its single value at `y=N`; it only moves weights once a cumulative function on all intermediate endpoints is already controlled.
2. **Target change to `N-dK`.** Even if the lower endpoint is made integral, Cantarini's diagonal hypothesis at target `M` controls residue `M mod q`, whereas the needed sum retains residue `N mod q`. For `b>1`, `q=[b^2,d]` need not divide `dK`, so the residues generally differ. Even for `b=1` (where the residues can align after an integer cutoff), the hypothesis is an average over moduli at each separate target; applying it at `~alpha` different targets gives no summed control over the selected errors and loses a polynomial factor that no logarithmic exponent can absorb.
3. **Reciprocity/complement.** Writing `m=N-n` turns the lower endpoint into a truncation on multiples of `q`; endpoint-only information controls the total progression but gives no distribution between the initial and terminal segments. No divisor reciprocity removes that size cutoff.
4. **Unconditional large-sieve/Bombieri–Vinogradov input.** This *does* repair the wedge when `theta<1/2`: with fixed `theta<1/2`, the moduli `q<=N^theta(log N)^{O_A(1)}` lie inside the classical Bombieri–Vinogradov max-`y` range for sufficiently large `N`. At `theta>=1/2`, this argument no longer covers the required modulus range. A direct Cauchy/BDH estimate has the natural threshold `Q sqrt(N)` and likewise only closes below level `1/2`; trivial or Brun–Titchmarsh bounds for the remaining high moduli are of main-term size after summing over `d` and do not give `N/log^A`.

Thus Cantarini's endpoint-only inputs do not currently justify the wedge for the theorem as stated over all `0<theta<1`. This is a proof-support statement, not a claim that the theorem is false. There is a partial repair for the subrange `theta<1/2` using standard Bombieri–Vinogradov.

### Additional Cantarini quantifier/range issue

The primary TeX reveals a second, logically independent problem. Theorem 7 begins `Let 0<theta<1 and C>0 be fixed` and assumes the endpoint classical discrepancy only for `q<=N^theta log^C N`, with arbitrary logarithmic saving `A`. But its proof then follows Huang–Li Section 3.1 and sets `B=log^{A+4}N`; consequently the grouped moduli satisfy

`q=[b^2,d] <= alpha B^2 = N^theta log^{2A+8} N`.

To invoke (2.1) at the target saving exponent `A`, one needs `C >= 2A+8`. A single fixed `C` cannot satisfy this for every desired `A`. If instead one caps `B` by `log^{C/2}N`, the absolute `b>B` tail only gives a fixed logarithmic saving depending on `C`, not `O_A(N/log^A N)` for arbitrary `A`.

So Theorem 7's displayed proof has a separate log-range quantifier gap even before the missing-wedge issue. A natural correction is: for each desired final exponent `A`, assume (2.1) up to at least `N^theta log^{2A+8}N` (or assume the endpoint hypothesis for every fixed logarithmic width `C`). This does not fix the lower-endpoint wedge for `theta>=1/2`; it only repairs the S1 range bookkeeping.

A weaker additional hypothesis than full max-`y` EH is enough. One convenient formulation is a **prescribed-lower-endpoint diagonal EH**: for `alpha=N^theta`, `B=(log N)^(A+4)`, `K=(N-1)/alpha`, `Q=alpha B^2`, let

`D_q={d<=alpha : exists squarefree b<=B with [b^2,d]=q}`.

Assume, with sufficiently large logarithmic saving (e.g. the same `2A+12` bookkeeping used in the Cauchy step),

`sum_{q<=Q,(q,N)=1} max_{d in D_q} |E(N-dK;q,N)| <<_A N/log^(2A+12) N`,

with strict endpoints interpreted by floors. Together with Cantarini's endpoint (2.1), this controls exactly the two endpoints needed by the wedge after the same multiplicity/Cauchy argument. It is strictly weaker in form than full ordinary EH with `max_{y<=N}` and max over residue classes: only the finitely prescribed lower endpoints and fixed residue `N mod q` are requested.

## Current-version / correction search

- Huang–Li arXiv abstract currently reports v2 as the latest version, revised 28 Aug 2022; direct arXiv export check for `2005.03811v3` returned HTTP 404. The v2 HTML still contains the triangular-to-rectangular transition that causes the wedge.
- Cantarini arXiv/search records and the author's publication page list `2607.09110v1` / submitted; direct arXiv export check for `2607.09110v2` returned HTTP 404 on 2026-08-28. The v1 source explicitly contains Theorem 7 and the uncorrected rectangular split.
- Targeted searches found no erratum/correction addressing this wedge as of 2026-08-28.

## Finalization checkpoint

- Wrote self-contained `RESULT.md` with overall verdict `repair_has_fixable_gap` and separate Cantarini verdict `wedge_not_justified_from_stated_inputs`.
- Recomputed SHA-256 of `RESULT.md`: `f5f58b986e6bbf68e1f5c75c465b5fd5a16d9621a6ba48a80a6c147a072eb415`.
- Initial `lws child-complete` was blocked by stale spawn `spawn_ed0160c635144ef1` in `WINDOW_BOUND`.
- `child-spawn-reconcile` observed that the exact bound HWND had transitioned to an expected-project conversation and adopted worker `worker_00bd468bd0db` at conversation `.../c/6a918f61-4c44-83e8-8b30-f291ce354cbc`, but the command hit an LWS state-machine bug (`WINDOW_BOUND -> COMPLETED` is not an allowed direct transition) after adoption.
- Verified the adopted worker/conversation in the durable registry. Without reopening or resending anything, normalized the stale spawn through the allowed typed transitions `WINDOW_BOUND -> RECONCILE_REQUIRED -> COMPLETED`, attaching the exact adopted worker/conversation evidence.
- Re-ran `lws child-complete goldbach-g34-260828 --completion-ref sha256:f5f58b986e6bbf68e1f5c75c465b5fd5a16d9621a6ba48a80a6c147a072eb415 --json`; it succeeded with durable task status `completed`, generation 1, protocol revision 4, legacy state `COMPLETED`.
- No prompt replay occurred. No local Lean compilation occurred. No push occurred.
