# Parent route 002 — the exceptional-zero cancellation is not exact

Date: 2026-08-28

Status: **proved local lemma + open quantitative bridge; not a proof of Goldbach**.

Primary current input: Gautami Bhowmik and Lasse Grimmelt, *The exceptional set of the Goldbach problem*, arXiv:2607.27282v2 (13 Aug 2026), especially Proposition 8.1, equations (8.1)–(8.3): https://arxiv.org/html/2607.27282v2 .

## 1. Setup

For an exceptional primitive real character `chi~` with real zero

\[
\widetilde\beta=1-\delta,\qquad 0<\delta\ll 1/\log X,
\]

Bhowmik–Grimmelt Proposition 8.1 gives, outside an exceptional set of `O_epsilon(X^(3/5+epsilon))` even `N in [X/2,X]`, an expansion

\[
r_2(N)=\mathfrak S(N)N
+\mathfrak S(\widetilde\chi,\widetilde\chi,N)
 B(\widetilde\beta,\widetilde\beta)N^{2\widetilde\beta-1}
+E(N),
\]

where, when `r~=cond(chi~)` divides `N`,

\[
\mathfrak S(\widetilde\chi,\widetilde\chi,N)
=\widetilde\chi(-1)\mathfrak S(N),
\]

and

\[
E(N)=O\bigl(\mathfrak S(N)X(\delta\log X)^{c'}\bigr)
+O\!\left(\mathfrak S(N)N\frac{\widetilde r}{\varphi(\widetilde r)^2}\right)
+O(X^{1-\varepsilon_0}),
\]

for some `c'=c'(theta)>0`, `epsilon_0=epsilon_0(theta)>0`.

The dangerous sign is `chi~(-1)=-1`.

## 2. A strict positivity lemma for the two leading terms

Let

\[
F_N(\delta)=1-B(1-\delta,1-\delta)N^{-2\delta}.
\]

### Lemma

**[proved_lemma]** If `0<delta<=1/4` and `N>exp(4/3)`, then

\[
F_N(\delta)>0.
\]

More quantitatively,

\[
B(1-\delta,1-\delta)N^{-2\delta}
\le \exp\{-2\delta(\log N-4/3)\}.
\]

For `N>=exp(8/3)`, this implies

\[
F_N(\delta)\gg \min(1,\delta\log N)
\]

with an absolute implied constant.

### Proof

Put `beta=1-delta`, so `3/4<=beta<1`, and define

\[
g(\delta)=\log B(1-\delta,1-\delta).
\]

Using `B(beta,beta)=Gamma(beta)^2/Gamma(2 beta)`, differentiation gives

\[
g'(\delta)=2\{\psi(2\beta)-\psi(\beta)\}.
\]

For `y>x>0`, the standard digamma integral identity is

\[
\psi(y)-\psi(x)=\int_0^1\frac{t^{x-1}-t^{y-1}}{1-t}\,dt.
\]

Thus

\[
\psi(2\beta)-\psi(\beta)
=\int_0^1 t^{\beta-1}\frac{1-t^\beta}{1-t}\,dt.
\]

Since `0<beta<=1` and `0<t<1`, one has `t^beta>=t`, hence

\[
0\le \frac{1-t^\beta}{1-t}\le1.
\]

Therefore

\[
0\le\psi(2\beta)-\psi(\beta)
\le\int_0^1t^{\beta-1}\,dt=1/\beta\le4/3.
\]

Consequently `g'(delta)<=8/3`. Since `g(0)=0`,

\[
\log B(1-\delta,1-\delta)=g(\delta)\le(8/3)\delta.
\]

Hence

\[
B(1-\delta,1-\delta)N^{-2\delta}
\le\exp\bigl((8/3)\delta-2\delta\log N\bigr)
=\exp\{-2\delta(\log N-4/3)\}.
\]

This is strictly less than 1 once `N>exp(4/3)`. For the quantitative form use `1-e^{-x} \gg min(1,x)` and, for `log N>=8/3`, `2(log N-4/3)>=log N`. QED.

## 3. Consequence for the dangerous odd exceptional character

When `r~|N` and `chi~(-1)=-1`, the first two terms in Proposition 8.1 combine to

\[
\mathfrak S(N)N\,F_N(\delta).
\]

Thus **[proved_lemma] the pole-pole plus exceptional-zero zero-zero pair is itself strictly positive**, rather than exactly cancelling. For large `N` its visible positive margin is at least of order

\[
\mathfrak S(N)N\min(1,\delta\log N).
\]

This sharpens the qualitative diagnosis in G01/G03: the obstacle is not that these two leading terms are intrinsically non-positive.

## 4. Why this still does not prove Goldbach

Write `eta=delta log N`, in the difficult regime `eta<<1`. The positive leading margin above is `~ S(N) N eta`.

The first error in Proposition 8.1 is only controlled as

\[
O(\mathfrak S(N)N\,\eta^{c'}),
\]

up to `X~N`, for an unspecified theorem constant `c'>0`. The proposition does **not** assert `c'>1`. If `0<c'<1`, then as `eta->0`,

\[
\eta^{c'}\gg\eta,
\]

so the stated error can be much larger than the true positive margin. Even if `c'=1`, constants would have to be controlled. The other errors and the separate minor-arc exceptional set also remain.

Therefore the result yields the following precise open target:

> **[open] Exceptional-zero precision target.** In the odd-character case, improve the sign-sensitive explicit formula so that the total remainder is
> \[
> o\bigl(\mathfrak S(N)N\min(1,\delta\log N)\bigr)
> \]
> pointwise for every relevant even multiple `N` of the exceptional conductor, or obtain an alternative positive contribution of at least that scale.

The existing Proposition 8.1 is intentionally an almost-all result and is not strong enough for this.

### 4.1 Two of the three displayed error terms are asymptotically less fundamental

**[literature]** Siegel's zero theorem gives, for every fixed `epsilon>0`, an ineffective constant `c_epsilon>0` such that any real zero `beta` attached to a primitive real character of conductor `r` satisfies

\[
1-\beta=\delta\ge c_\varepsilon r^{-\varepsilon}.
\]

This is the standard ineffective Siegel bound (for example, the zero formulation summarized in the Encyclopedia of Mathematics entry “Siegel theorem”).

Assume now the dangerous case `r|N`; then `r<=N`. For any fixed `epsilon<epsilon_0`,

\[
\delta\log N\gg_\varepsilon N^{-\varepsilon}\log N,
\]

so the positive leading margin

\[
\mathfrak S(N)N\,\delta\log N
\]

asymptotically dominates the Proposition 8.1 power-saving term `X^(1-epsilon_0)` (using `X asymp N` and the uniform lower bound on the even singular series).

Likewise the standard estimate

\[
\frac r{\varphi(r)}\ll\log\log r
\]

gives

\[
\frac r{\varphi(r)^2}
=\frac1r\left(\frac r{\varphi(r)}\right)^2
\ll\frac{(\log\log r)^2}{r}.
\]

Choosing a Siegel exponent `epsilon<1`, the ratio of this conductor error to `delta log N` tends to zero as `r->infinity`. A fixed small conductor cannot remain in the `delta<h/log X` exceptional-zero regime as `X->infinity`, so the asymptotically dangerous case indeed has growing conductor.

Therefore **[proved_lemma, conditional only on the standard Siegel theorem as imported literature]** the second and third displayed errors in Proposition 8.1 are lower-order relative to the newly isolated positive margin in the genuinely asymptotic exceptional-zero regime. The quantitatively sharp analytic obstacle among the displayed major-arc errors is the first one,

\[
\mathfrak S(N)N(\delta\log N)^{c'},
\]

because `c'>0` is not asserted to exceed `1`. The separate `O(X^(3/5+epsilon))` target exceptional set from the minor arcs remains an independent blocker.

This does not make the result effective: the Siegel constant is ineffective, exactly as expected in this part of the theory.

## 5. Interpretation

This route changes the research question from

> “Can a Siegel-zero secondary term make the major arcs negative?”

into the more precise question

> “Can we resolve the small but strictly positive gap left after near-cancellation, at the `delta log N` relative scale, uniformly for each target N?”

That is a narrower and potentially more actionable analytic target, but no current theorem found here reaches it.

## 6. Stress tests

- **Sign:** explicitly handles the dangerous `chi~(-1)=-1` case; the even-character sign is favorable.
- **Uniformity:** the beta-function lemma is pointwise and uniform for `delta<=1/4`; the literature formula remains almost-all in `N`.
- **Hidden averaging:** no averaged theorem is promoted to all `N`; Proposition 8.1's `O(X^(3/5+epsilon))` exceptional set remains a blocker.
- **Asymptotic scale:** the argument does not replace an `O(eta^c')` error by `o(eta)` without proof.
- **Finite exceptions:** no finite computation is used to close the infinite problem.
- **Lean:** no local formalization compilation was run.

## 7. Current status

No proof or disproof of binary Goldbach. The new internally proved lemma shows that one apparent exceptional-zero sign obstruction is quantitatively a **resolution problem**, not exact negativity: the two dominant terms retain a positive gap, but current error terms are too coarse to certify it in the most delicate regime.
