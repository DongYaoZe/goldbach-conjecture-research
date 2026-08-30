# G153 RESULT — Route082 rough-Möbius Davenport inheritance survives; the subpower cutoff is safely inside the valid range

Date: 2026-08-29  
Durable child: `goldbach-g153-260829`  
Logical session: `s_cdedae505677314e695aefea`

## Executive verdict

**Verdict: Route082's central lemma is correct.** The exact rough-Möbius selector

\[
a_y(n):=\mu(n)\mathbf 1_{P^-(n)>y}
\]

really does inherit Davenport's arbitrary fixed logarithmic saving on **macroscopic** initial/dyadic ranges through the exact convolution

\[
\boxed{a_y=h_y*\mu,\qquad h_y(d)=\mathbf 1_{P^+(d)\le y}.}
\]

For

\[
L:=\log N,\qquad \ell:=\log\log(3N),\qquad
2\le y\le \alpha_0:=e^{\ell^3},
\qquad \log X\asymp L,
\]

and every fixed `A>0`, uniformly in the real phase `theta`,

\[
\boxed{
\sup_{\theta\in\mathbb R}
\left|\sum_{n\le X}\mu(n)\mathbf 1_{P^-(n)>y}e(n\theta)\right|
\ll_A \frac{X}{L^A}.
}
\tag{0.1}
\]

The proof needs no new exponential-sum theorem: it is a rigorous corollary of the classical complete-Möbius Davenport estimate plus a smooth-divisor split.

The hostile checks produce three important qualifications.

1. The convolution must be justified **coefficientwise**, not by an Euler product alone. It passes exactly at every prime power.
2. The large-smooth-divisor Rankin tail is harmless. With Route082's absolute choice `delta=1/(2 log(2y))`, the Euler product is in fact `O(log(2y))`, and the tail is
   \[
   \ll X\log(2y)\exp\!\left(-c\frac{\log X}{\log(2y)}\right).
   \]
3. The range statement deserves precision. For the **specific absolute** Rankin parameter used in Route082, the simple sufficient condition for arbitrary-log saving is
   \[
   \frac{\log X}{\log y}\gg_A\log\log X
   \]
   for each desired `A`, and a range independent of `A` is certainly obtained from
   \[
   \boxed{\log y=o(\log X/\log\log X).}
   \tag{0.2}
   \]
   The present `log y<=ell^3` cutoff is vastly smaller than this. The little-`o` condition should **not** be advertised as the absolute sharp frontier of Rankin's method: an `A`-dependent constant multiple of `1/log y` already covers the borderline `log y=O(log X/loglog X)`, and optimizing the Rankin parameter gives a somewhat wider sufficient range. None of this affects `alpha0`, which has enormous slack.

At `t=0`, Route070/G131 therefore gives exactly

\[
\lambda_0(q)
=-\mu(q)\mathbf1_{P^-(q)\le\alpha_0}
=-\mu(q)+a_{\alpha_0}(q),
\]

so on every macroscopic `Q` with `log Q\asymp L`,

\[
\boxed{
\sup_\theta\left|\sum_{q\le Q}\lambda_0(q)e(q\theta)\right|
\ll_A QL^{-A}.
}
\tag{0.3}
\]

There is **no contradiction** with G131's explicit interval mean `~ -Q/log Q`: G131 assumes `alpha0<Q` and `2Q<alpha0^2`, forcing

\[
Q<e^{2\ell^3}=N^{o(1)},
\]

so `log Q=o(log N)` and the macroscopic hypothesis of (0.3) fails.

This is a genuine one-variable Fourier gain. It still does **not** solve the simultaneous-prime/additive-product equation `ab+pcd=N`, does not justify an early Cauchy in the least-prime variable, and does not establish the full canonical `lambda_t` for `t>0`. Goldbach remains open.

---

## 1. Primary Davenport input

A modern primary paper gives the exact classical statement in the required normalization. Green--Tao, *The Möbius function is strongly orthogonal to nilsequences*, Annals of Mathematics 175 (2012), p. 542, equation (1.1), states that the `s=1` case reduces to

\[
\left|\mathbb E_{n\in[N]}\mu(n)e(\alpha n)\right|
\ll_A \log^{-A}N
\]

uniformly for all real `alpha`, and explicitly says that this was established by Davenport in the 1930s. Equivalently, for every fixed `B>0`,

\[
\boxed{
\sup_{\beta\in\mathbb R}
\left|\sum_{m\le M}\mu(m)e(m\beta)\right|
\ll_B \frac{M}{(\log M)^B}.
}
\tag{1.1}
\]

The original primary references are H. Davenport,

- *On Some Infinite Series Involving Arithmetical Functions*, QJM os-8 (1937), 8--13, DOI `10.1093/qmath/os-8.1.8`;
- *On Some Infinite Series Involving Arithmetical Functions (II)*, QJM os-8 (1937), 313--320, DOI `10.1093/qmath/os-8.1.313`.

The official Oxford metadata for both papers and the Green--Tao primary statement were independently checked during this audit. Only (1.1), the complete-Möbius uniform linear-phase theorem, is imported.

---

## 2. Exact coefficientwise convolution — prime-power audit

Define

\[
h_y(n):=\mathbf1_{P^+(n)\le y},\qquad h_y(1)=1.
\]

Both `h_y` and `mu` are multiplicative, so `h_y*mu` is multiplicative. It is therefore enough to check every prime power `p^k`; this avoids relying on a formal Euler product outside absolute convergence.

### Case 1: `p<=y`

For every `j>=0`,

\[
h_y(p^j)=1.
\]

For `k>=1`, since `mu(p^r)=0` for `r>=2`,

\[
(h_y*\mu)(p^k)
=h_y(p^k)\mu(1)+h_y(p^{k-1})\mu(p)
=1-1=0.
\]

Also

\[
a_y(p^k)=\mu(p^k)\mathbf1_{p>y}=0.
\]

### Case 2: `p>y`

Now `h_y(p^j)=0` for every `j>=1`, so

\[
(h_y*\mu)(p^k)=\mu(p^k).
\]

Since `P^-(p^k)=p>y`,

\[
a_y(p^k)=\mu(p^k).
\]

### Unit

At `k=0`, both sides equal `1`.

Hence, coefficientwise for every positive integer,

\[
\boxed{a_y=h_y*\mu.}
\tag{2.1}
\]

No squarefree approximation and no analytic continuation is involved.

Consequently, for real `theta`,

\[
\boxed{
A_y(X;\theta)
:=\sum_{n\le X}a_y(n)e(n\theta)
=\sum_{\substack{d\le X\\P^+(d)\le y}}
\sum_{m\le X/d}\mu(m)e(dm\theta).
}
\tag{2.2}
\]

The floor in `m<=X/d` is exact and causes no separate endpoint error.

---

## 3. Small smooth divisors: Davenport plus reciprocal smooth mass

Let

\[
D=X^{1/2}.
\]

For `d<=D`, the inner length satisfies

\[
M=X/d\ge X^{1/2}.
\]

Under `log X\asymp L`,

\[
\log M\ge\tfrac12\log X\asymp L.
\]

Davenport (1.1), uniformly at the phase `beta=d theta`, therefore gives

\[
\left|\sum_{m\le X/d}\mu(m)e(dm\theta)\right|
\ll_B \frac{X/d}{L^B}.
\]

Summing over the smooth `d` gives

\[
\ll_B \frac{X}{L^B}
\sum_{P^+(d)\le y}\frac1d.
\tag{3.1}
\]

Because only finitely many primes are allowed,

\[
\sum_{P^+(d)\le y}\frac1d
=\prod_{p\le y}(1-p^{-1})^{-1}
\ll \log(2y)
\tag{3.2}
\]

by Mertens' product theorem. For `y<=alpha0`,

\[
\log(2y)\ll \ell^3.
\]

Thus choosing `B` with fixed spare logarithmic powers yields

\[
\boxed{
\text{small-}d\text{ contribution}\ll_A XL^{-A}.
}
\tag{3.3}
\]

There is no hidden dyadic loss: the only extra factor is `log(2y)=N^{o(1)}` and in the promoted range is merely `O(ell^3)`.

---

## 4. Large smooth divisors: the Rankin tail is genuinely tiny

For `d>D`, use the trivial inner bound

\[
\left|\sum_{m\le X/d}\mu(m)e(dm\theta)\right|
\le X/d.
\]

Hence the large-`d` contribution is at most

\[
X\sum_{\substack{d>D\\P^+(d)\le y}}\frac1d.
\tag{4.1}
\]

Take Route082's choice

\[
\delta:=\frac1{2\log(2y)}.
\]

Rankin gives

\[
\sum_{\substack{d>D\\P^+(d)\le y}}\frac1d
\le
D^{-\delta}
\prod_{p\le y}(1-p^{-1+\delta})^{-1}.
\tag{4.2}
\]

### 4.1 The shifted finite Euler product is only logarithmic

Since `delta log p<=1/2`,

\[
p^\delta-1\le e^{1/2}\delta\log p.
\]

Therefore

\[
\sum_{p\le y}p^{-1+\delta}
=
\sum_{p\le y}\frac1p
+O\!\left(
\delta\sum_{p\le y}\frac{\log p}{p}
\right)
=\log\log y+O(1),
\tag{4.3}
\]

because `delta log y=O(1)` and `sum_{p<=y}(log p)/p=O(log y)`.

For higher prime powers,

\[
\sum_{p\le y}\sum_{k\ge2}
\frac{p^{-k(1-\delta)}}k=O(1)
\tag{4.4}
\]

uniformly: the present `delta` is always bounded away from `1/2`, so `2(1-delta)>1` uniformly. Hence

\[
\boxed{
\prod_{p\le y}(1-p^{-1+\delta})^{-1}
\ll \log(2y).
}
\tag{4.5}
\]

This is stronger than the parent note's generic `polylog(y)` assertion. In particular there is no exponential-in-`y` or exponential-in-`log y` loss.

### 4.2 Tail decay

Because `D=X^{1/2}`,

\[
D^{-\delta}
=
\exp\!\left(-\frac{\log X}{4\log(2y)}\right).
\tag{4.6}
\]

Thus

\[
\boxed{
\text{large-}d\text{ contribution}
\ll
X\log(2y)
\exp\!\left(-c\frac{\log X}{\log(2y)}\right).
}
\tag{4.7}
\]

At `y<=alpha0`,

\[
\frac{\log X}{\log(2y)}
\gg \frac{L}{\ell^3},
\]

and

\[
\frac{L/\ell^3}{\log L}
\asymp \frac{L}{\ell^4}\to\infty.
\]

Therefore (4.7) beats `XL^{-A}` for every fixed `A`.

Combining (3.3) and (4.7) proves (0.1).

---

## 5. Range in `y`: what is actually proved, and what is “sharp” here

The promoted cutoff is much smaller than any boundary, but the task asks for the range itself.

### 5.1 The literal Route082 choice

With the fixed absolute choice

\[
\delta=\frac1{2\log(2y)},
\]

(4.7) has saving

\[
\exp\!\left(-c\frac{\log X}{\log y}\right).
\]

To dominate every fixed power `(log X)^-A` uniformly over a `y`-range with one absolute `c`, it is sufficient that

\[
\frac{\log X}{\log y\,\log\log X}\to\infty,
\]

i.e.

\[
\boxed{\log y=o(\log X/\log\log X).}
\tag{5.1}
\]

So the answer to the task's explicit question is **yes**.

At the current cutoff,

\[
\log y\le\ell^3,
\qquad
\frac{\ell^3}{L/\ell}=\frac{\ell^4}{L}\to0,
\]

so `alpha0=e^{ell^3}` is safely and very deeply inside (5.1).

### 5.2 The little-`o` condition is not the absolute Rankin frontier

For a fixed desired `A`, one may instead take

\[
\delta=\frac{K_A}{\log(2y)}
\]

with `K_A` a sufficiently large fixed constant. For large `y`, `delta<=1/4`; finitely many small `y` are easier and can be absorbed into the constant. Now `delta log p<=K_A`, and the same calculation gives

\[
\prod_{p\le y}(1-p^{-1+\delta})^{-1}
\ll_A \log(2y).
\]

Hence every fixed range

\[
\boxed{\log y\le C\,\log X/\log\log X}
\tag{5.2}
\]

with fixed `C` still gives arbitrary fixed logarithmic saving after choosing `K_A` depending on `A,C`.

For the **fixed-eta Rankin implementation actually used here**, where `delta=K/log(2y)` with `K` fixed once the requested logarithmic saving is fixed, this identifies the correct scale: writing

\[
U:=\frac{\log D}{\log(2y)},
\]

the tail saving is essentially `exp(-K U)` up to a `K`-dependent logarithmic factor. Thus one needs `U` at least a positive constant multiple of `loglog X` to obtain arbitrary prescribed fixed powers by increasing `K`. Equivalently, the borderline scale for this implementation is

\[
\boxed{\log y\asymp \frac{\log X}{\log\log X}.}
\tag{5.3}
\]

So (5.1) is a clean uniform sufficient condition with room to spare, while (5.2) shows that a fixed constant multiple of the borderline is still admissible. If `log y/(log X/loglog X)\to\infty`, this fixed-`eta` Rankin proof no longer yields arbitrary logarithmic saving because `U=o(loglog X)`. More elaborate smooth-number/Rankin optimization may extend the range, but G153 does not claim a sharp necessity for the actual rough-Möbius sum. The parent only needs the much safer `ell^3` regime.

---

## 6. Dyadic intervals and slowly varying weights

Let

\[
S_y(T;\theta)=\sum_{n\le T}a_y(n)e(n\theta).
\]

The proved estimate is uniform for all `T` in a fixed macroscopic multiplicative neighborhood of `X`, because `log T\asymp L` remains true.

### Dyadic localization

For example,

\[
\sum_{X<n\le2X}a_y(n)e(n\theta)
=S_y(2X;\theta)-S_y(X;\theta),
\]

so

\[
\boxed{
\sup_\theta
\left|\sum_{X<n\le2X}a_y(n)e(n\theta)\right|
\ll_A XL^{-A}.
}
\tag{6.1}
\]

The same holds for any fixed-ratio interval.

### Partial summation

For a `C^1` weight `w` supported on `[X,2X]`, summation by parts gives

\[
\sum_{X<n\le2X}a_y(n)e(n\theta)w(n)
=
S_y(t;\theta)w(t)\big|_X^{2X}
-
\int_X^{2X}S_y(t;\theta)w'(t)\,dt.
\]

Hence

\[
\boxed{
\ll_A L^{-A}
\left(
X\|w\|_\infty+
\int_X^{2X}t|w'(t)|\,dt
\right).
}
\tag{6.2}
\]

Any fixed logarithmic loss in the weight/derivatives is absorbed by asking for spare powers in (0.1). In particular ordinary smooth dyadic cutoffs and slowly varying powers such as `n^{-t}` on a macroscopic dyadic interval cause no problem in the expected small-`t` range.

**But this does not prove the full canonical `lambda_t`.** For `t>0`,

\[
\lambda_t(q)
=-\mu(q)\left(\frac q{P^-(q)}\right)^{-t}
\mathbf1_{P^-(q)\le\alpha_0}
\]

has a weight depending on the least prime `P^-(q)`, not just on `q`. It is not obtained from `lambda_0` by multiplying by one globally slowly varying function of `q`. Additional least-prime decomposition is required. G153 therefore makes **no** full `t>0` claim.

---

## 7. The `t=0` least-prime coefficient and G131 reconciliation

G131 gives, exactly for the unit centered coefficient,

\[
\lambda_0(q)
=-\mu(q)\mathbf1_{P^-(q)\le\alpha_0}.
\]

Since

\[
a_{\alpha_0}(q)
=\mu(q)\mathbf1_{P^-(q)>\alpha_0},
\]

including the harmless `q=1` convention,

\[
\boxed{
\lambda_0(q)=-\mu(q)+a_{\alpha_0}(q).
}
\tag{7.1}
\]

Davenport for `mu` plus (0.1) for `a_alpha0` gives (0.3) on macroscopic `Q`.

### Why G131's large mean is not a contradiction

G131 assumes

\[
\alpha_0<Q,
\qquad
2Q<\alpha_0^2.
\tag{7.2}
\]

Then

\[
Q<\alpha_0^2/2
<\exp(2\ell^3),
\]

so

\[
\boxed{\log Q=O(\ell^3)=o(L).}
\tag{7.3}
\]

This is precisely outside the hypothesis `log Q\asymp L`.

On that subpower interval, every composite `q in (Q,2Q]` has `P^-(q)<=alpha0`, while every prime has `P^-(q)=q>alpha0`, and G131's exact identity is

\[
\lambda_0(q)=-\mu(q)-\mathbf1_{q\text{ prime}}.
\]

Equivalently, the rough term `a_alpha0(q)` contributes `-1` exactly on those large primes and carries the prime-sized mean. The long-endpoint convolution proof has no reason to apply there because the available smooth-divisor tail is no longer tiny enough.

Thus the two results match exactly.

---

## 8. What the lemma buys for `ab+pcd=N`

This is a real improvement in the theorem design:

- the complete `t=0` canonical least-prime coefficient has arbitrary-logarithmic linear-phase cancellation on macroscopic ranges;
- fixed smooth/dyadic localization preserves it;
- logarithmic-modulus Fourier/Type-I pieces that reduce to a single long rough-Möbius variable can now use this for free;
- one-variable rough-Möbius Fourier uniformity is no longer an independent obstruction at the promoted subpower scale.

But the simultaneous reflected-prime geometry remains.

A typical fixed-`p` Fourier factor has length `R\asymp N/p`. The new lemma can give schematically

\[
\|M_p\|_\infty
\ll_A \frac{N/p}{L^A}.
\tag{8.1}
\]

For the prime polynomial,

\[
\|S_\Lambda\|_2^2
=\sum_{n\le N}\Lambda(n)^2
\asymp N L.
\]

Using only the Davenport `L^infty` estimate and the trivial `L^1<=L^2` bound gives

\[
\left|\int_0^1 M_p(\theta)S_\Lambda(-\theta)e(-N\theta)\,d\theta\right|
\le
\|M_p\|_\infty\|S_\Lambda\|_1
\ll_A
\frac{N^{3/2}L^{1/2-A}}p.
\tag{8.2}
\]

For any fixed small `p`, this has an extra factor `N^{1/2}` relative to the target `N/L`; no fixed Davenport logarithmic exponent can absorb a power of `N`.

The phase-blind Cauchy/Parseval route is also insufficient. Since roughly

\[
\|M_p\|_2^2\lesssim N/p,
\]

one only obtains

\[
\|M_p\|_2\|S_\Lambda\|_2
\lesssim
N\sqrt{\frac{L}{p}}.
\tag{8.3}
\]

For fixed small `p`, the ratio of (8.3) to `N/L` is `\asymp L^{3/2}/\sqrt p`, so there is still no closure.

After Vaughan expansion the actual hard object is even more structured:

\[
\sum_q\lambda_t(q)
\sum_d\Lambda(d)d^{-t}\gamma(N-qd)\Xi(q,d),
\]

or equivalently the exact additive-product equation

\[
\boxed{ab+pcd=N.}
\]

The second prime/Vaughan factor is tied to the same `q=pc`; it is not an independent random sequence whose saving can simply be multiplied by Davenport cancellation. G131/G146's exact recombination

\[
\sum_{cd=r}\mu(c)c^{-t}\Lambda(d)d^{-t}
=-r^{-t}\mu(r)\log r
\]

is a direct warning against that false factorization.

Therefore Route082 removes one-variable Fourier pseudorandomness as a bottleneck, but **the fixed-`N` joint pre-Cauchy correlation remains the genuinely new theorem target**.

---

## 9. Hostile classification

| claim | G153 verdict |
|---|---|
| `a_y=h_y*mu` inferred only formally from Euler products | insufficient proof method |
| coefficientwise identity `a_y=h_y*mu` | **proved exactly at every prime power** |
| complete Möbius linear-phase Davenport bound | **classical literature; primary modern statement checked, original Davenport references verified** |
| small smooth divisors `d<=sqrt X` | **controlled by Davenport + Mertens reciprocal mass** |
| reciprocal mass of all `y`-smooth `d` | **`O(log(2y))`** |
| shifted Rankin Euler product at `delta=1/(2log(2y))` | **`O(log(2y))`, not exponential** |
| large smooth-divisor tail at `y<=alpha0` | **arbitrary-log negligible** |
| `log y=o(log X/loglog X)` sufficient | **yes** |
| that little-`o` condition is the absolute sharp frontier of Rankin's method | **no; borderline `O(log X/loglog X)` is still reachable with `A`-dependent fixed constant, and optimization goes somewhat further** |
| current `log y<=ell^3` safely inside all relevant ranges | **yes, with enormous slack** |
| initial-sum bound on `log X\asymp log N` | **proved** |
| dyadic/fixed-ratio localization | **proved by differencing** |
| slowly varying smooth weights | **proved by partial summation with spare logs** |
| full canonical `lambda_t` for `t>0` | **not proved** |
| `lambda_0=-mu+a_alpha0` | **proved exact** |
| macroscopic Davenport cancellation for `lambda_0` | **proved** |
| conflict with G131 interval mean | **none; G131 interval is necessarily subpower** |
| lemma alone closes `ab+pcd=N` by Hölder/Cauchy | **refuted by norm sizes** |
| Goldbach conjecture | **open** |

---

## 10. Parent-safe statement

The safe promotion is:

> **Let `a_y(n)=mu(n)1_{P^-(n)>y}` and `h_y(d)=1_{P^+(d)<=y}`. The coefficientwise identity `a_y=h_y*mu` is exact. Combining it with Davenport's uniform complete-Möbius linear-phase bound, Mertens' reciprocal smooth mass, and a Rankin split at `d=sqrt X` gives, uniformly for `2<=y<=exp((loglog(3N))^3)` and `log X\asymp log N`,**
> \[
> \sup_\theta\left|\sum_{n\le X}a_y(n)e(n\theta)\right|
> \ll_A X/\log^A N
> \]
> **for every fixed `A`. The large-smooth-divisor Euler product is only logarithmic, and its tail is exponentially small in `log X/log y`. Consequently the canonical `t=0` least-prime coefficient `lambda_0=-mu+a_alpha0` also has arbitrary-log uniform linear-phase cancellation on macroscopic ranges. This does not apply to G131's subpower large-mean interval, does not prove the full `t>0` coefficient, and does not by itself control the simultaneous-prime fixed-`N` correlation `ab+pcd=N`.**

No Lean/lake command was used. No push was performed. All G153-owned writes are under `outputs/G153/`.
