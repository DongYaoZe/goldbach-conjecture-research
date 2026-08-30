# G78 RESULT — the canonical Omega=3 physical sector has no usable uniform constant below the Route010/014 budget

Date: 2026-08-29  
Durable child: `goldbach-g78-260829`  
Logical session: `s_9f92a05e979a3113e9797cbf`

**Status: hostile audit complete. The tempting numerical comparison `1.30656 < 2.46909` is invalid. After exact Route006 weighting, singular normalization, ordering, and dyadic allocation are restored, no currently verified unconditional estimate gives a uniform strict constant below the Route010/014 counterexample budget for the canonical `Omega=3` negative physical sector. Goldbach remains open.**

No Lean/lake command was run. No push was performed. All child-created files are under `outputs/G78/`.

## 1. Exact physical object

Let

`m=p1 p2 p3`, `p1<p2<p3`,

be squarefree in the canonical balanced root geometry

`p1,p2=N^(1/4+o(1))`, `p3=N^(1/2+o(1))`,

with `A=p1p2>alpha` and `p3>alpha`, where

`alpha=sqrt(N)/(log N)^L`.

Route006's physical high-divisor coefficient for a factorization `m=kd` is

`-mu(d) log d * Lambda(N-m)`.

For this triple the high divisors are `p3`, all three pair products, and `m`. Summing their exact coefficients gives

`+log p3 -log(p1p2)-log(p1p3)-log(p2p3)+log m`

`= -log(p1p2)`.

Hence the complete canonical negative physical mass is

`W3(N) = sum_C log(p1p2) Lambda(N-p1p2p3)`,

and its Route006 contribution is `-W3(N)`. Here `C` denotes the exact canonical ordered squarefree root sector.

There is **no hidden multiplicity**. Wu/G54's U7 semantics force `p1,p2` to be the two smallest prime factors; a fixed squarefree triple occurs canonically once.

## 2. What Route053 actually cancels

Route053 legally pairs two physical terms already present in Route006:

- `k=p3`, `d=p1p2`;
- `k=p1p2`, `d=p3`.

Their coefficient is

`log(p3/(p1p2))`.

In a self-reciprocal dyadic root box its absolute value is at most `log 2`; over the full polylogarithmic root band it is `O_L(loglog N)`. This is a genuine derivative saving.

But the other three high-divisor terms have complementary moduli `k=1,p1,p2`, and combine exactly to

`log m-log(p2p3)-log(p1p3) = -log p3`.

Therefore

`log(p3/(p1p2)) - log p3 = -log(p1p2)`.

The full derivative has not vanished. It has been transported into the low-complement sector.

## 3. Exact singular-factor normalization

Write

`C0 = product_{ell>2} (1-1/(ell-1)^2)`

and, in Li's normalization,

`C(N)=C0 product_{ell|N, ell>2} (ell-1)/(ell-2)`.

The parent Route010 normalization is

`mathfrak S(N)=2 C(N)`.

Fix `A=p1p2` and consider the two linear forms in `t=p3`:

`t`, `N-A t`.

For `(A,N)=1`, the local root count of `t(N-At)` is one at `ell=2`, two at odd `ell` not dividing `AN`, and one at odd `ell|AN`. Thus the exact pair singular series is

`mathfrak S_A(N)
 = 2 C0 product_{ell|AN,ell>2}(ell-1)/(ell-2)`

`= mathfrak S(N) product_{j=1}^2 (p_j-1)/(p_j-2)`.

Since `p1,p2` are quarter-scale, the last two factors are `1+o(1)`. If a quarter prime divides `N`, nonzero `Lambda(N-Ap3)` forces a prime-power degeneration; as in G57/G80, this exceptional part is power-negligible. Thus the displayed coprime singular factor is the main one.

This local factor is essential. It is precisely what prevents a raw numeric constant from being compared to Route010 after normalization has been discarded.

## 4. Why Li's `1.30656` is not a breakthrough constant here

Li proves, in his switched U7 analysis,

`S11 <= 1.30656 C(N) N/log^2 N`.

This is an **unweighted count** in a broad switched Buchstab region. The primes introduced by Li's later switch factor the switched prime-side variable; they are not pointwise compensating factors of the original Route006 complement.

On the balanced canonical `Omega=3` subset, the Route006 physical weight is

`log(p1p2) Lambda(N-m)`.

Using only the displayed Li bound therefore costs up to

`(1/2+o(1))(log N)^2`.

Consequently Li's raw constant implies at best

`W3(N) <= (0.65328+o(1)) C(N) N`

`= (0.32664+o(1)) mathfrak S(N) N`,

which is **two logarithms larger** than `N/log^2 N`.

So the inequality

`1.30656 < 2 e^gamma log 2 = 2.4690906498...`

has no mathematical relevance until the two normalizations are matched; once they are matched in the direct way above, the apparent advantage disappears completely.

## 5. Best verified generic fixed-A constant that actually transports

For fixed `A` and a dyadic `p3` interval of length

`X=N^(1/2+o(1))`,

classical Bombieri–Vinogradov is uniform in the reduced residue and survives the residue

`p3 ≡ N A^{-1} (mod d)`.

The standard prime-variable upper sieve therefore gives the Bombieri–Davenport factor `4` relative to the Hardy–Littlewood pair singular series:

`#{p3 in I prime : N-Ap3 prime}
 <= (4+o(1)) mathfrak S_A(N) X/(log X)^2`.

Since `log X=(1/2+o(1))log N`, this becomes

`<= (16+o(1)) mathfrak S(N) X/log^2 N`

in the balanced canonical sector.

Among the checked standard/current sources this factor `4` is the strongest explicit **generic residue-uniform interface actually justified for the moving coefficient `A=p1p2`**. The sharper Goldbach/twin constants — Wu's `3.9104`, Lichtman's `3.3907`, etc. — use additional fixed/common-residue or factorable-weight structure that has not been transported to the modulus-dependent residue produced by `A`. G71's independent 2024–2026 theorem hunt found no current theorem closing this interface.

## 6. Explicit balanced dyadic-cell constant

Take dyadic factor cells

`p1~P1`, `p2~P2`, `p3~P3`,

with exponent scales

`P1=N^(u+o(1))`, `P2=N^(v+o(1))`, `P3=N^(w+o(1))`.

PNT contributes

`P1/(u log N)`, `P2/(v log N)`

prime choices for `p1,p2`. The pair sieve contributes

`4 mathfrak S_A(N) P3/(w^2 log^2 N)`.

Restoring `log(p1p2)~(u+v)log N` and `Lambda(N-m)<=log N` yields

`W3(cell)
 <= [4 kappa_12 (u+v)/(u v w^2)+o(1)]
    mathfrak S(N)
    (P1P2P3/N)
    N/log^2 N`,

where `kappa_12=1` for disjoint ordered factor cells and `kappa_12=1/2+o(1)` in a symmetric same-cell count where the exact order `p1<p2` halves the unordered pairs.

For the balanced point

`(u,v,w)=(1/4,1/4,1/2)`,

this is

`W3(cell)
 <= (128 kappa_12+o(1)) mathfrak S(N)
    (P1P2P3/N) N/log^2 N`.

Thus:

- a symmetric same-quarter cell has the favorable envelope `64 mathfrak S(N)`;
- a legitimate disjoint ordered quarter-cell has envelope `128 mathfrak S(N)`;
- the clean uniform worst-cell envelope is

  `W3(cell) <= (128+o(1)) mathfrak S(N) N/log^2 N`.

For the low-k remainder weighted by `log p3` instead of `log(p1p2)`, the general coefficient is

`4 kappa_12/(u v w)`;

at the balanced point this is again `128 kappa_12`. Hence Route053 does not improve the dangerous low-k fixed-cell constant merely by changing which half-log carries the derivative.

## 7. Why this still does not give a total-sector constant

The number `128 mathfrak S(N)` is a **single factor-cell envelope**. It must not be advertised as a bound for the whole canonical sector.

Factor-scale summation costs real logarithmic volume:

- if the quarter windows are polylogarithmically wide, summing the relevant root/factor cells contributes powers of `loglog N`;
- if the full Wu U7 factor split `g<=log p1/logN<1/4` is retained, there are `Theta(log N)` dyadic p1/p2 factor-split cells, and the derivative-weighted unsigned sector returns to the familiar `N/log N` endpoint.

Thus generic positive upper sieves do **not** provide an N-independent constant `K` with

`W3(N) <= K N/log^2 N`

for the entire canonical negative physical sector.

This conclusion is independently strengthened by G80: after the present calculations were obtained, G80 proved by a PNT averaging construction that the isolated low-k remainder is actually `<=-cN/log^2N` for infinitely many even `N`, for some fixed `c>0`. Hence a uniform all-even-`N` little-o theorem for that isolated physical remainder is false. This does not identify Goldbach counterexamples and does not settle a counterexample-specific sharp constant, but it rules out treating the low-k sector as a uniformly negligible error.

## 8. Exact comparison with Route010/014

Route010/G43 proves that any sufficiently large Goldbach counterexample forces **some centered dyadic complementary-modulus block** to satisfy

`E_triangle,H
 <= -(2 e^gamma log 2-o(1)) N/log^2 N`,

where

`2 e^gamma log2 = 2.46909064980598...`.

Route014/G47 refines this with the least missing odd prime, but the universal worst case is still the primorial-like Route010 constant.

There are two independent reasons G78 cannot close the comparison.

### 8.1 Structural mismatch

The full fixed-`m` coefficient `-log(p1p2)` is not one centered `k` block. Its five physical high-divisor occurrences are distributed over different complementary moduli:

- mutual-high root blocks: `k=p3` and `k=p1p2`;
- transferred derivative blocks: `k=1,p1,p2`.

Route010's `2.46909...` is a statement about one **centered dyadic block** after the global mean ledger. A raw full-sector physical constant cannot be subtracted from it without reconstructing the matching mean and block allocation. Doing otherwise compares different objects.

### 8.2 Even the most favorable numeric comparison fails

Ignore the structural objection and compare just one balanced cell. The available coefficient is at least bounded only by a positive multiple of `mathfrak S(N)`, namely `64 mathfrak S(N)` in the most favorable symmetric cell and `128 mathfrak S(N)` in the general ordered-cell envelope.

For the primorial-like targets `N_y` that asymptotically realize Route010's worst case,

`mathfrak S(N_y)~e^gamma log y~e^gamma loglog N_y`.

Therefore the general fixed-cell available upper coefficient satisfies

`U_cell(N_y)
 = (128 e^gamma+o(1)) loglog N_y`

with

`128 e^gamma = 227.977269502745...`,

whereas the parent budget stays

`B=2 e^gamma log2=2.46909064980598...`.

The resulting gap in the **available upper bound** is

`U_cell(N_y)-B
 = 128 e^gamma loglog N_y - 2 e^gamma log2 + o(loglog N_y)`,

which tends to `+infinity`.

Even the same-cell ordering factor `1/2` only replaces `128` by `64`; it does not change the conclusion.

This is not a lower bound for the actual canonical mass. It is the exact diagnosis requested by G78: the strongest rigorously transported positive upper bound presently available is nowhere near a uniform strict constant below the parent margin.

## 9. Hostile checks

A finite dependency-free test over 35 ordered prime triples verified exactly

`C_full=-log(p1p2)`,

`C_mutual=log(p3/(p1p2))`,

`C_low=-log p3`,

and `C_mutual+C_low=C_full`.

A second finite test verified the local root counts of `t(N-At)` modulo odd primes: two roots away from `ell|AN`, one root on the degenerate local factors. Both checks passed.

Prime-power reflected values and quarter primes dividing `N` were separately audited; they are power-negligible and do not create the critical constant.

## 10. Final classification

| Claim | G78 verdict |
|---|---|
| Full canonical `Omega=3` fixed-m coefficient is `-log(p1p2)` | **proved exact** |
| Canonical ordering introduces multiplicity 3 or 6 | **refuted; multiplicity one** |
| Route053 removes the derivative globally | **refuted** |
| Mutual-high pair has only `log(p3/(p1p2))` | **proved exact** |
| Low-complement remainder is `-log p3` | **proved exact** |
| Main pair singular factor is `mathfrak S_A(N)` above | **proved / standard local calculation** |
| Raw Li `1.30656` is directly comparable to `2.46909` | **refuted** |
| Li's displayed count retains the Route006 two log weights | **no** |
| Best checked generic fixed-A residue-uniform sieve factor | **4 times the HL pair singular series** |
| Balanced fixed-cell envelope | **`(128 kappa_12+o(1)) mathfrak S(N)` in `N/log^2N` units** |
| Symmetric same-cell ordering improves 128 to 64 | **yes, but still far too large** |
| Generic upper sieve gives an N-independent total-sector constant | **no** |
| Uniform low-k little-o over all even N | **false, independently proved by G80** |
| Current data prove a strict constant below Route010/014 uniformly | **NO** |
| Counterexample-specific larger signed reorganization could still work | **open** |
| Goldbach conjecture | **open** |

## Bottom line

The numerical false positive is resolved. `1.30656` and `2.46909` live in different objects and different normalizations. Once Route006's `log(p1p2)`, the reflected `Lambda`, the exact Goldbach singular factor, canonical ordering, and dyadic placement are all restored, the canonical `Omega=3` sector is not controlled by any uniform constant remotely below the parent counterexample margin.

Route053 remains genuine algebraic progress because it reduces the **mutual-high** derivative to a logarithmic first difference. But the derivative reappears exactly in the sign-definite low-complement sector. The next viable route must therefore be counterexample-specific or cross-sector/sign-sensitive; a standalone positive upper-sieve constant audit does not close the Goldbach endpoint.

## Primary-source provenance

- J. Wu, *Chen's double sieve, Goldbach's conjecture and the twin prime problem, 2*, Acta Arith. 131 (2008), Lemma 2.2 / canonical U7 structure.
- Runbo Li, *On Chen's theorem: Goldbach's conjecture and almost prime twins II* (2026 manuscript), definition of `C(N)` and the displayed `S11 <= 1.30656 C(N)N/log^2N` switched bound.
- J. Wu, *Chen's double sieve, Goldbach's conjecture and the twin prime problem*, Acta Arith. 114 (2004), classical/double-sieve upper-bound normalization.
- J. D. Lichtman, *Primes in arithmetic progressions to large moduli, and Goldbach beyond the square-root barrier*, arXiv:2309.08522, Theorems 1.1–1.2 and the historical normalization table.
- Standard two-linear-form Selberg/Bombieri–Davenport normalization as cross-checked in R. C. Vaughan's Selberg-sieve notes and Lichtman's primary-paper table.

Task-local artifacts:

- `outputs/G78/TRACE.md`
- `outputs/G78/RESULT.md`
