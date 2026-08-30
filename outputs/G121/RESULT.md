# G121 RESULT — eta=1/3 rough-sign phase survives, with an endpoint correction and a crossing-localization refutation

Date: 2026-08-29  
Durable child: `goldbach-g121-260829`  
Logical session: `s_9b6766a39ab79f6edefc6658`  
Session run: `r_846bfd2ea74283fe6e59fc50`

## Executive verdict

**PARTIAL SURVIVAL WITH TWO IMPORTANT CORRECTIONS.**

For a fixed cutoff

\[
\alpha=N^\eta,\qquad \frac13<\eta<\frac12,
\]

the central rough-sector claim of Route068 is correct, and in fact is slightly stronger than stated:

\[
\boxed{\eta\ge \frac13,\ P^-(m)>\alpha,\ m<N,\ m\text{ squarefree composite}
\Longrightarrow \Omega(m)=2,\ \mu(m)=+1.}
\]

The endpoint `eta=1/3` belongs to the positive phase because roughness is the **strict** condition `P^-(m)>alpha`. Three rough prime factors would give

\[
m>\alpha^3=N
\]

at `eta=1/3`, already impossible. Thus Route068's phase diagram should put the transition at `eta>=1/3`, not strictly `eta>1/3`.

Starting from the exact Route006 triangle and restoring the **complete** off-divisor mean, the primitive squarefree centered coefficient is

\[
\boxed{
C_{N,\alpha}(m)
=P^*_{N,\alpha}(m)-\mu(m)J_N(m),
}
\]

where

\[
P^*_{N,\alpha}(m)
=\mu(m)\!\sum_{\substack{k\mid m\\k<m/\alpha\\(k,N)=1}}
\mu(k)\log\frac{k}{m},
\]

and

\[
\boxed{
J_N(m)=\sum_{\substack{k\le x_m\\(k,N)=1}}
\frac{\mu(k)}{\varphi(k)}\log\frac{k}{m},
\qquad
x_m=\left\lceil\frac m\alpha\right\rceil-1.
}
\]

The mean contains **all** `k<=x_m`, not only `k|m`. This rederivation agrees with the duplicate hostile audits G119/G120.

For a rough squarefree composite, `m>alpha^2`, hence

\[
x_m>\alpha-1\asymp N^\eta.
\]

The fixed-power Huang--Li/Goldston--Yildirim coefficient estimate used and independently audited in G97/G98 therefore applies pointwise and uniformly to this sector:

\[
J_N(m)=-\mathfrak S(N)+o_\eta(1).
\]

If `(m,N)=1`, then `P^*=W_high=0`, and since `mu(m)=+1`,

\[
\boxed{
C_{N,\alpha}(m)=\mathfrak S(N)+o_\eta(1)>0
}
\]

for all sufficiently large `N`. Because `Lambda(N-m)>=0`, the entire primitive rough-composite sector is nonnegative in the **already fully centered** complement expansion.

Consequently it is legal to drop that sector when proving a global lower bound, or equivalently a Goldbach counterexample deficit must be carried by the remaining nonrough sector, up to the already-negligible nonprimitive/prime-power bookkeeping. This deletion is **not** the same operation as deleting a physical family before centering and inventing a new factor-restricted mean. The whole Route006 mean must first be retained and switched to the complete `J_N(m)`.

However, the stronger slogan that **all negative centered mass lies only in smooth-core crossing sectors `a>alpha` (or only where `W_high` is nonzero)** is false. If

\[
a=\prod_{q\mid m,\ q\le\alpha}q\le\alpha,
\qquad m=ar,
\qquad P^-(r)>\alpha,
\]

then exactly

\[
\boxed{W_{low,\alpha}(m)=\Lambda(a).}
\]

For a squarefree composite `m`, therefore

\[
W_{high,\alpha}(m)=-\Lambda(a).
\]

If `a` is itself squarefree composite, `Lambda(a)=0`, so `W_high=0`; nevertheless the full centered bulk coefficient is

\[
\mathfrak S(N)\mu(a)\mu(r)+o(1),
\]

which may be negative. A finite primitive example is

\[
N=10^6,\quad \eta=0.4,\quad \alpha\approx251.1886,
\]

\[
m=7\cdot31\cdot311=67487,\quad
 a=217\le\alpha,\quad r=311>\alpha,
\]

with `N-m=932513` prime, `(m,N)=1`, `W_low=W_high=0`, `mu(m)=-1`, and the exact finite whole mean

\[
J_N(m)=-1.751174803523\ldots,
\]

so

\[
C_{N,\alpha}(m)=J_N(m)<0.
\]

Thus the correct localization statement is:

> after deleting the favorable rough sector, all remaining negative mass is **nonrough** (`a>1`), but it is not confined to `a>alpha` smooth-core crossings or to sectors with nonzero physical derivative weight.

Goldbach remains open.

---

## 1. Exact Route006 switch and sign

The repaired Route006 high triangle is

\[
\sum_{\substack{k<K\\(k,N)=1}}\mu(k)
\left[
\sum_{\substack{n<N-\alpha k\\ n\equiv N\pmod k}}
\Lambda(n)\mu(N-n)\log\frac{k}{N-n}
-
\frac1{\varphi(k)}\sum_{n<N-\alpha k}
\Lambda(n)\mu(N-n)\log\frac{k}{N-n}
\right].
\]

Put `m=N-n`. The moving endpoint is exactly

\[
n<N-\alpha k
\iff k<m/\alpha
\iff k\le x_m:=\left\lceil m/\alpha\right\rceil-1.
\]

The physical congruence is `k|m`, whereas the mean has no such divisor restriction. Therefore, on squarefree support,

\[
C_{N,\alpha}(m)
=
\mu(m)\sum_{\substack{k\mid m\\k\le x_m\\(k,N)=1}}
\mu(k)\log\frac{k}{m}
-
\mu(m)J_N(m).
\tag{1.1}
\]

The sign in front of `J_N` is a **minus**. Writing

\[
L_N(R)=\sum_{\substack{k\le R\\(k,N)=1}}
\frac{\mu(k)}{\varphi(k)}\log\frac Rk,
\qquad
A_N(R)=\sum_{\substack{k\le R\\(k,N)=1}}
\frac{\mu(k)}{\varphi(k)},
\]

gives identically

\[
\boxed{
J_N(m)=-L_N(x_m)+\log\frac{x_m}{m}A_N(x_m).
}
\tag{1.2}
\]

This is the complete centered mean kernel. Any replacement by a `k|m`-restricted mean is a different object and reintroduces the Route063/G91 error.

---

## 2. Fixed-power pointwise mean on the rough sector

The subpower Route064 audit is not actually needed to obtain pointwise control on the rough sector for fixed `eta>0`.

Let `m` be rough squarefree composite. It has at least two prime factors `>alpha`, hence

\[
m>\alpha^2.
\]

Set `t=m/alpha`. Then `t>alpha` and

\[
x_m=\lceil t\rceil-1\ge t-1>\alpha-1.
\]

Thus for large `N`,

\[
x_m\ge\alpha/2=\frac12N^\eta,
\qquad
\log x_m\asymp_\eta\log N.
\]

Also

\[
\frac m{x_m}=\alpha\frac t{x_m}\le 2\alpha
\]

for large `N`, so `|log(x_m/m)|=O_eta(log N)`.

The same fixed-power coefficient estimate used in G97/G98 therefore gives

\[
L_N(x_m)=\mathfrak S(N)+O_\eta(e^{-c_\eta\sqrt{\log N}}),
\]

\[
A_N(x_m)=O_\eta(e^{-c_\eta\sqrt{\log N}}),
\]

and hence

\[
\boxed{
J_N(m)=-\mathfrak S(N)
+O_\eta\!\left(\log N\,e^{-c_\eta\sqrt{\log N}}\right).
}
\tag{2.1}
\]

This error is `o(1)` uniformly on the whole rough sector.

For even `N`,

\[
\mathfrak S(N)=2C_2\prod_{\substack{p\mid N\\p>2}}\frac{p-1}{p-2}\ge2C_2>0.
\]

Therefore the sign in the primitive rough sector is eventually strict, not merely nonnegative asymptotically.

---

## 3. Exact eta threshold

Let `m<N` be squarefree and alpha-rough. If `Omega(m)>=j`, then

\[
m>\alpha^j=N^{j\eta}.
\]

Therefore whenever `j eta>=1`, such an `m` is impossible. Equivalently,

\[
\boxed{
\Omega(m)\le \left\lceil\frac1\eta\right\rceil-1.
}
\tag{3.1}
\]

The strict inequality `P^-(m)>alpha` is what makes equality cases belong to the lower-factor phase.

Consequences near the relevant transition:

- `1/4 <= eta < 1/3`: rough squarefree complements have `Omega<=3`; the negative rough layer `Omega=3` is allowed.
- `eta = 1/3`: rough squarefree complements have `Omega<=2`; the `Omega=3` layer is already impossible.
- `1/3 < eta < 1/2`: again `Omega<=2`, so every rough squarefree composite is a semiprime with `mu=+1`.
- `eta = 1/2`: no rough composite can exist at all, since two rough primes would have product `>N`; analytically Route059's classical-BV infrastructure is not proved at this endpoint, but the counting statement itself is exact.

Thus the rough-sign phase transition is exactly at

\[
\boxed{\eta=1/3\text{ inclusive}.}
\]

The finite checker confirms this at `N=100000`: at `eta=1/3` it finds no rough squarefree `Omega>=3`, whereas at `eta=0.32` the rough triple

\[
41\cdot43\cdot47=82861<N
\]

exists because `41>N^{0.32}`.

---

## 4. Smooth-core divisor algebra

For squarefree `m`, define

\[
a=a_\alpha(m)=\prod_{\substack{q\mid m\\q\le\alpha}}q,
\qquad m=ar,
\qquad P^-(r)>\alpha
\]

with `r=1` allowed.

If `a<=alpha`, then:

1. a low divisor `d<=alpha` cannot contain any prime factor of `r`, because every such prime is `>alpha`;
2. every divisor of `a` is low, since `d|a` implies `d<=a<=alpha`.

Hence the low divisors are exactly the divisors of `a`, and

\[
\boxed{
W_{low,\alpha}(m)
=-\sum_{d\mid a}\mu(d)\log d
=\Lambda(a).
}
\tag{4.1}
\]

This is an exact finite identity, including `a=1` with the convention `Lambda(1)=0`.

For squarefree composite `m`, the complete divisor identity gives

\[
W_{low,\alpha}(m)+W_{high,\alpha}(m)=\Lambda(m)=0,
\]
so

\[
\boxed{W_{high,\alpha}(m)=-\Lambda(a).}
\tag{4.2}
\]

The G121 finite probe exhaustively verified (4.1) for 7461 squarefree composite examples below 20000 at the nonintegral cutoff `alpha=73.4`.

---

## 5. Correct sign classification when a<=alpha

For primitive squarefree composite `m=ar`, the exact coefficient is

\[
C_{N,\alpha}(m)=-\Lambda(a)-\mu(a)\mu(r)J_N(m).
\tag{5.1}
\]

On any fixed-power pointwise range where `J_N(m)=-S(N)+o(1)`, this becomes

\[
\boxed{
C_{N,\alpha}(m)
=-\Lambda(a)+\mathfrak S(N)\mu(a)\mu(r)+o(1).
}
\tag{5.2}
\]

At `eta>=1/3`, `r` has `Omega(r)<=2`, so `r` is one of `1`, a prime, or a squarefree semiprime.

### 5.1 `a=1`

If `m` is composite then `r=m` must be a rough semiprime. Thus

\[
\Lambda(a)=0,\qquad \mu(r)=+1,
\]

and

\[
C=+\mathfrak S(N)+o(1).
\]

This is the favorable rough sector.

### 5.2 `a=p` prime

Then

\[
C=-\log p-\mathfrak S(N)\mu(r)+o(1).
\]

If `r` is prime, `mu(r)=-1` and

\[
C=\mathfrak S(N)-\log p+o(1).
\]

If `r` is semiprime, `mu(r)=+1` and

\[
C=-\mathfrak S(N)-\log p+o(1)<0.
\]

Thus the unique-small-prime `Omega=3` sector remains genuinely negative.

### 5.3 `a` squarefree composite and `a<=alpha`

Now `Lambda(a)=0`, so

\[
\boxed{
C=\mathfrak S(N)\mu(a)\mu(r)+o(1).
}
\tag{5.3}
\]

The sign is pure total Möbius parity. In particular it can be negative even though

\[
W_{low}=W_{high}=0
\]

and the smooth core does **not** cross `alpha`.

This is the main correction to Route068's title/slogan. The route's own formula `W_low=Lambda(a)` is correct, but it does not imply that only `a>alpha` crossings carry negative centered parity.

The range where the pointwise coefficient theorem is unavailable can be globally absorbed exactly as in Route059. For example, choose `delta=eta/2`. If `x_m<N^delta`, then

\[
m<\alpha(N^\delta+1)\ll N^{3\eta/2},
\]

and since `eta<1/2`, this is `O(N^{3/4})`, power-negligible against `N/log^A N` after all logarithmic weights. Thus the global sign-localization argument is not endangered by the short-`x_m` range.

---

## 6. The noncrossing negative counterexample to the slogan

The finite checker gives a concrete primitive term with all relevant exact Route006 endpoint conditions.

Take

\[
N=1,000,000,
\qquad \eta=0.4,
\qquad \alpha=N^{0.4}=251.188643\ldots
\]

and

\[
m=7\cdot31\cdot311=67487.
\]

Then

\[
a=7\cdot31=217\le\alpha,
\qquad r=311>\alpha,
\]

and

\[
N-m=932513
\]

is prime, while `(m,N)=1`. Since `a` is squarefree composite,

\[
W_{low}=\Lambda(217)=0,
\qquad W_{high}=0,
\qquad \mu(m)=-1.
\]

The exact strict endpoint is

\[
x_m=\left\lceil\frac{67487}{251.188643\ldots}\right\rceil-1=268.
\]

Directly evaluating the **whole** mean over all primitive `k<=268` gives

\[
J_N(m)=-1.751174803523\ldots
\]

and therefore

\[
C_{N,\alpha}(m)
=0-(-1)J_N(m)
=J_N(m)
=-1.751174803523\ldots<0.
\]

So a negative centered term can occur with `a<=alpha` and `W_high=0`. This is not a factor-restricted-mean artifact; the checker uses the complete `J_N(m)`.

For comparison, at the same `N,eta`, the rough primitive semiprime

\[
m=257\cdot313=80441,
\qquad N-m=919559\text{ prime}
\]

has `mu(m)=+1`, `W_high=0`, `x_m=320`,

\[
J_N(m)=-1.687731717514\ldots,
\]

and exact centered coefficient

\[
- J_N(m)=+1.687731717514\ldots>0.
\]

These finite values are corroboration only; the asymptotic rough positivity is proved by Section 2.

---

## 7. Legal lower-bound deletion

Let `R` denote the primitive squarefree rough-composite sector and `NR` the remaining primitive squarefree sector after the exact complement switch. Write

\[
\mathcal E_\triangle=E_R+E_{NR}
\]

inside the already-primitive centered scalar.

For `eta>=1/3` and sufficiently large `N`, Section 2 gives pointwise

\[
C_{N,\alpha}(m)>0
\qquad(m\in R),
\]

and `Lambda(N-m)>=0`. Hence

\[
\boxed{E_R\ge0.}
\tag{7.1}
\]

Therefore

\[
\boxed{
\mathcal E_\triangle\ge E_{NR}.
}
\tag{7.2}
\]

So, to prove a lower bound for the full centered scalar, it is legal to discard `E_R`.

Conversely, if a sufficiently large Goldbach counterexample forces by Routes008/010

\[
\mathcal E_\triangle
\le -(e^\gamma-o(1))\frac N{\log N},
\]
then

\[
E_{NR}
=\mathcal E_\triangle-E_R
\le\mathcal E_\triangle
\le -(e^\gamma-o(1))\frac N{\log N}.
\tag{7.3}
\]

Thus the entire required negative deficit is forced into the nonrough primitive sector, up to globally negligible bookkeeping.

### What is legal

- retain the original whole Route006 mean;
- switch it exactly to the complement variable `m`;
- use the complete `J_N(m)` containing every primitive `k<=x_m`;
- prove the rough coefficient itself is positive;
- omit those nonnegative summands in a one-sided lower bound.

### What is not legal

- delete the rough physical family first and then silently introduce a newly rough-restricted mean;
- replace the whole mean by its `k|m` divisor-supported portion;
- invoke the exact physical identity `W_high=0` as if it were a centered zero;
- drop the `(k,N)>1` sector pointwise without carrying its global error.

This is exactly the distinction emphasized by G91 and repaired by G119/G120.

---

## 8. Prime, proper-prime-power, small-range, and nonprimitive exceptions

### Prime complement `m=p`

A prime complement is not in the composite rough sector. If `p>alpha`, then

\[
W_{low}=0,
\qquad W_{high}=\log p,
\]

because the complete divisor sum is `Lambda(p)=log p`. It must not be discarded with rough composites.

On a Goldbach counterexample, if `Lambda(N-p)\ne0` and `N-p` were prime, then `N` would already be a sum of two primes. Thus only proper-prime-power reflected terms remain, and these are part of the standard negligible counterexample bookkeeping.

### Proper prime-power complement

If `m=p^j`, `j>=2`, then the raw divisor identity gives `Lambda(m)=log p`, not zero. Such `m` is absent from the squarefree `mu^2(m)` support. The comparison back to the original von Mangoldt convolution carries the standard `O(sqrt N polylog N)` correction.

### `m<=alpha` and other short `x_m`

If `m<=alpha`, then `x_m=0` and the high centered coefficient is exactly zero. One must not apply `W_high+S(N)mu(m)` pointwise there. More generally, the fixed-power proof separates a short `x_m` range and bounds it globally by a power of `N` strictly below 1. This range is negligible at every `N/log^A N` scale used here.

### Nonprimitive `(k,N)>1`

The displayed Route006 centered scalar removes `(k,N)>1`. Hence unrestricted `W_high` is not literally the primitive physical coefficient on every `(m,N)>1`.

If `k|m=N-n`, `(k,N)>1`, and `Lambda(n)\ne0`, a common prime `p|N` divides `n`, forcing

\[
n=p^j
\]

for some `j>=1`. The resulting nonprimitive packet is globally power-negligible for fixed `eta>0`; the crude Route059/G97 bound

\[
O(N^{1-\eta}\operatorname{polylog}N)
\]

already suffices, and at `eta>=1/3` it is far below `N/log^A N` for every fixed `A`.

Therefore nonprimitive rough terms must be **absorbed globally**, not assigned the pointwise unrestricted rough coefficient.

---

## 9. Corrected phase statement for the parent

A safe replacement for Route068's strongest wording is:

> For every fixed `1/3 <= eta < 1/2`, after the exact Route006 complement switch and complete mean restoration, every primitive alpha-rough squarefree composite has positive centered coefficient for all sufficiently large `N`. Hence the rough-composite sector may be omitted from a one-sided lower bound, and a Goldbach counterexample's negative centered deficit is forced into the nonrough sector `P^-(m)<=alpha`, modulo the standard negligible prime-power/nonprimitive errors. The remaining nonrough negative mass is not confined to `a>alpha` smooth-core crossings: composite cores `a<=alpha` with `Lambda(a)=0` can still carry negative Möbius parity even when `W_high=0`.

This keeps the useful sign reduction and removes the false overlocalization.

---

## 10. Classification

| Claim | G121 verdict |
|---|---|
| Complete switched mean uses all `k<=x_m,(k,N)=1` | **proved exact / agrees with G119,G120** |
| Centered sign is `P^*-mu(m)J_N(m)` | **proved exact** |
| Fixed-power rough sector has `J_N=-S(N)+o(1)` pointwise | **proved from G97/G98 coefficient input** |
| Rough squarefree composite has `W_high=0` | **proved exact** |
| `eta>1/3` rough composite is semiprime, `mu=+1` | **proved, but not sharp** |
| Same conclusion at `eta=1/3` | **proved; parent endpoint correction** |
| Exact bound `Omega(rough)<=ceil(1/eta)-1` | **proved exact** |
| Rough primitive full-centered coefficient is positive | **proved for sufficiently large N** |
| Rough sector may be dropped in global lower bound | **proved with full-mean/nonprimitive qualifications** |
| `a<=alpha => W_low=Lambda(a)` | **proved exact** |
| `a<=alpha` composite core implies no negative centered mass | **refuted** |
| All negative mass lies only in `a>alpha` / `W_high!=0` crossing sectors | **refuted** |
| All negative mass lies in the broader nonrough sector `a>1` | **proved modulo negligible bookkeeping** |
| Prime/proper-prime-power/nonprimitive exceptions harmless globally | **survives prior audits; explicitly tracked** |
| Goldbach conjecture | **open** |

## Bottom line

The main eta-sign idea is real: once `eta` reaches `1/3`, strict alpha-rough squarefree composites cannot have odd Möbius parity, and the complete centered Route006 kernel makes them genuinely favorable. Their deletion from a lower bound is legal **after** the whole mean has been restored and switched exactly.

But Route068 should be repaired in two places. First, the phase begins at `eta=1/3` itself. Second, removing the rough sector does **not** reduce all remaining negativity to smooth-core product crossings `a>alpha`; centered Möbius parity can be negative even for `a<=alpha` with `W_high=0`. The true next problem is therefore a one-sided estimate for the entire nonrough centered sector, including parity-only composite-core cells as well as explicit derivative/boundary crossings. No Goldbach closure is obtained.
