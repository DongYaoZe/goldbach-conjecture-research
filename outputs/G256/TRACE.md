# G256 TRACE — adversarial no-loop audit of cross-coordinate centered attacks

Date: 2026-08-30
Durable child: `goldbach-g256-260830`
Logical session: `s_d1b843dd6f71a1001ac36f10`
Run: `r_ad5d36fc705ffc05531abc37`

## Scope / constraints

Task: independently audit whether Route117's transformed Type-I deletion can be combined with Route118's selector projection to obtain a genuinely stronger centered residual, or whether naive combinations merely reassemble the same hard two-Möbius / prime-selector face.

Hard constraints obeyed: only `outputs/G256` is written; no Lean/lake; no push; Goldbach remains open.

## Sources read independently

Project protocol:
- `00_RESEARCH_PROTOCOL.md`, SHA-256 `67fac6d6ac80dd8ba8158a0b240474d182701bcbe4b7fbc4e40ee5d4687e7ad3`.

Parent routes:
- Route111, SHA-256 `fd13a3e30755e0222c2b477323a76a60b358bceda04ff275ae018334fa1e85ea`.
- Route116, SHA-256 `b0715d4554c9390c11117c47ca9dffd92c1b09c20881475ea467eb0667e0a952`.
- Route117, SHA-256 `0327a2ba1c239a9c366b7a7ac6196fef4e1876c20faaa404df8a2d26930dd3ba`.
- Route118, SHA-256 `39d2753d51674a508fdf45cc87417fda1809d127184a74589e9663020730401f`.
- Route120, SHA-256 `4e124cda8b9f536865a03ce3a7473cde5c3a21186038a15dda09d4158110d9df`.
- Route121, SHA-256 `821b316fb705ba603c24aab7bad33fd54ee7635d54fbe5ac47df1e783866e871`.

Child audits:
- G242 RESULT, SHA-256 `04723dd62c8441a4379b9a94832695d4d789c9d2ffa7f757a0f89da9f55ad251`.
- G243 RESULT, SHA-256 `6873a685a3ddefc493688c77b9ab928680ecfa1d6b99d89749aee7abfc0de04c`.
- G245 RESULT, SHA-256 `a33cae69cff9053328c3ed23c3e9a2f6fdb2617a8c78682b06202e478118ead5`.
- G247 RESULT, SHA-256 `a96f7dd1148e511ea4e2890da95126d96042b5a750c84c029ef17bf3060e4c69`.

Neighbor task packets G252--G255 were also inspected to understand the intended hostile interfaces; no RESULT from those children was used as an input.

Primary source checked independently:
- `literature/murty_vatwani_chowla.pdf`, Proposition 3 (Murty--Vatwani quoting Siebert--Wolke). Text was extracted directly from the cached PDF. The proposition states an average over `q <= x^(1/2)/(log x)^B` of `max_{a (mod q)} max_{y<=x} |sum_{n<=y,n=a (mod q)} mu(n)|`, bounded by `x/(log x)^A`. Thus the project use of an all-residue, maximal-endpoint Möbius BV theorem is source-faithful.

## Step 1 — exact variable map Route118 q=1 -> Route111

Route118 after `Lambda=mu*log` has

`S_q(N)=sum_{dk+qm=N} mu(d)mu(m)log k`.

At `q=1` this is

`S_1(N)=sum_{dk+m=N} mu(d)mu(m)log k`.

After Route118's direct Möbius-BV deletion, the hard q=1 part is `d > sqrt(N)/log^B N`. Route111's residual is

`sum_b log b sum_{a>Q} mu(a)mu(N-ba)`

with `Q=sqrt(N)/log^{B_0}N`, plus the inherited `N-ba>R` endpoint. The exact renaming is

- Route118 `d` = Route111 `a`;
- Route118 `k` = Route111 `b`;
- Route118 `m` = Route111 `y=N-ab`.

`k=1` / `b=1` vanishes because `log 1=0`. Different fixed BV exponents can be aligned by choosing a common larger logarithmic exponent (smaller cutoff); the difference is an already-theorem-controlled collar. The `y<=R` discrepancy is subpower and negligible at every fixed logarithmic target. Therefore the q=1 hard slice and Route111 residual are the same theorem-scale object.

## Step 2 — complementary-divisor identity loops back to the prime-Mobius face

Define

`F_Q(x)=sum_{a|x,a>Q} mu(a) log(x/a)`.

Coefficientwise,

`F_Q(x)=Lambda(x)-sum_{a|x,a<=Q} mu(a)log(x/a)`.

Hence the Route111 residual

`sum_{x+y=N} F_Q(x)mu(y)`

is exactly the reflected prime-Mobius face `sum_{x+y=N} Lambda(x)mu(y)` minus the low-divisor term. The latter is precisely the one-Mobius progression range controlled by the same maximal Möbius-BV input. So using the complementary divisor identity does not create a second easy piece: after the easy complement is removed, the hard term is `S_1(N)` again.

A finite checker (implemented without external packages) verified this coefficient identity for `2<=n<80` and several cutoffs.

## Step 3 — Route117 deletion is representation-level, not an original-cell support deletion

For q=1, write the original divisor as `a=rs` and use

`mu(a)=-sum_{r|a, a/r>=2} mu(r)`.

Then Route117 rewrites the q=1 hard residual as

`-sum_{r,s,k,m; rs>Q, rsk+m=N} mu(r)mu(m)log k`, with `s>=2`.

For fixed `(r,k)`, varying `s` makes `m=N-rks` a single residue class modulo `rk`; maximal Möbius-BV deletes `rk<=H`, where `H=sqrt(N)/log^{B_*}N`, while preserving the inherited `rs>Q` and physical endpoint.

For one original cell `(a,k,m)`, the Route117 surviving coefficient is

`C_H(a,k)=-sum_{r|a, a/r>=2, rk>H} mu(r)`.

The deleted coefficient is

`D_H(a,k)=-sum_{r|a, a/r>=2, rk<=H} mu(r)`,

and exactly

`C_H(a,k)+D_H(a,k)=mu(a)`.

Thus the transformed deletion does not act as a 0/1 projector on original `(a,k,m)` cells. Finite sanity check at `H=10` gave, for example, `(a,k)=(30,2)`: `mu(a)=-1`, transformed survivor coefficient `-3`, deleted coefficient `2`. Therefore no same-sign original-coordinate support subset can represent Route117's survivor in general.

This is the first exact no-intersection warning.

## Step 4 — selector projection and exact support split

Route118 has `nu_R=c_R*mu`, with

`c_R(q)=1_{P^+(q)<=R} sum_{s|q,s<=R} mu(s)`.

Consequently `c_R(1)=1`, `c_R(q)=0` for `2<=q<=R`, and nonzero correction terms require `q>R`, `P^+(q)<=R`, `rad(q)>R`.

For a fixed additive share `y`,

`sum_{q|y} c_R(q)mu(y/q)=nu_R(y)`.

If `s_R(y)<=R`, no nonzero q>1 correction divides y; q=1 is isolated. If `s_R(y)>R`, the q>R band cancels the q=1 coefficient before analytic deletion. Therefore the selector correction band is an inclusion-exclusion projector for excluded shares, not a same-share cancellation reservoir on retained shares.

## Step 5 — what genuinely commutes

Before analytic truncations, two algebraic operations commute because they act on independent factors:

1. expand the first Möbius factor `mu(a)` by the proper-divisor identity (`a=rs`);
2. expand/project the reflected factor `mu(y)` by `nu_R(y)=sum_{q|y}c_R(q)mu(y/q)`.

So one can form the common exact five-variable expression

`-sum c_R(q) mu(r)mu(m)log k`

subject to

`rsk+qm=N`, `s>=2`.

What does NOT automatically commute are the two analytic BV truncations.

## Step 6 — q>1 cross-intersection obstruction

Route118 direct Type-I deletion is based on the actual modulus

`A= d/(d,q)` in `dk+qm=N`.

After `d=rs`, this is

`A=rs/(rs,q)`.

A Route117-style transformed deletion would instead fix `(q,r,k)` and vary `s`; the natural Möbius progression modulus for `m` is

`B=rk/(rk,q)`.

To intersect the two deletions sequentially, one would need to bound the `B`-small part while retaining the Route118 survivor condition `A>D_q`. But for fixed `(q,r)`, the condition

`rs/(rs,q)>D_q`

is generally not an interval in `s`; it changes discontinuously with `(s,q)`. A finite diagnostic on an actual selector-supported toy coefficient (`R=5`, `q=6`, where `c_R(6)=-1`) gave, for `r=1`, `D=2`,

`s=3,4,6,12` excluded but `s=5,7,8,9,10,11` retained in the displayed range: a punctured gcd-dependent set, not the single interval used in Route117's q=1 Abel/BV argument.

One could split gcd classes and use inclusion-exclusion, but that introduces extra divisor/modulus factors; no cited theorem in Routes117/118 proves the required intersection estimate. More abstractly, knowing the signed `A`-small sum is small and the signed `B`-small sum is small does not bound their overlap, so one cannot subtract both errors without a new estimate.

## Step 7 — the one compatible splice

There is one completely legal sequential pair: on the isolated q=1 atom, first use the Route111/Route118 direct collar `a=rs>Q`, then apply Route117's transformed deletion `rk>H`. Route117 was proved with the inherited `rs>Q` and exact physical endpoint, so these conditions are genuinely compatible.

Thus a legal hybrid representation is

`P_R(N) = T_{1,117}(N) + sum_{q in B_R} c_R(q) T_{q,118}(N) + O_A(NL^{-A})`,

where

`T_{1,117} = -sum_{rs>Q, rk>H, rsk+m=N} mu(r)mu(m)log k`

(up to the already-negligible endpoint alignment), while `T_{q,118}` is Route118's direct actual-modulus survivor for q>R.

This is a theorem-facing refinement of Route118's displayed residual, but it is not a new selector-derived deletion: it is exactly Route117 applied to the q=1 summand. Reassembling the proper-divisor representations returns the q=1 centered/prime-Mobius face modulo the same BV-small piece.

## Step 8 — no-free-lunch conclusion

There is no legal route from the two existing deletions to a strictly smaller residual in the original common support with unchanged coefficients/signs/endpoints.

- Complementing the high divisor returns `Lambda ⊕ mu` plus an easy low-divisor BV term.
- Adding the selector correction returns `Lambda ⊕ nu_R` and only projects away `s_R(y)>R` shares.
- On retained selector shares, q=1 is support-isolated.
- Route117's transformed cutoff changes coefficient representation and cannot be pulled back to a 0/1 original-cell deletion.
- For q>R, intersecting Route118's direct survivor with a Route117-style transformed survivor requires a new gcd-sensitive theorem; it is not a consequence of either existing BV estimate.

Therefore the combination supplies no new cross-coordinate escape from the centered two-sign obstruction. The only valid hybrid is a disjoint splice of already-certified reductions.

## Finalization

- `RESULT.md` SHA-256: `b60e9f25f91c2812c0d53be2a26912cecb13d079fd00bab2dbb180b6cc2fd47d`.
- Scoped Git status showed only `outputs/G256/RESULT.md` and `outputs/G256/TRACE.md` as this child-owned output files; the repository contains many unrelated pre-existing changes/untracked files that were not touched.
- `git diff --check -- outputs/G256` passed.
- Local secret scan over `outputs/G256/*.md` found no findings.
- LWS initially blocked `child-complete` because a pre-existing spawn attempt `spawn_ebcb669b484043ab` remained in `ARMED` state with no window/PID/conversation/worker. The normal read-only reconcile command exposed an internal invalid `ARMED -> RECONCILE_REQUIRED` transition. The unused attempt was retired through the registry's explicitly allowed `ARMED -> FAILED` transition, with no browser mutation or prompt replay, after this manually-created child conversation was already active and its logical session bound.
- `goldbach-g256-260830` then completed successfully with the RESULT hash above as `completion_ref`.

Goldbach remains OPEN.
