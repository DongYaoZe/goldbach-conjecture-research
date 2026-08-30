# G275 TRACE — prime-variable-first coordinate audit

Date: 2026-08-30
Durable child: `goldbach-g275-260830`
Logical session: `s_10206988b83ae7d9439b13cd`
Session run: `r_9c15bf61f779a85588c15990`

## Scope and discipline

Task: start from
\[
\mathcal P_R(N)=(\Lambda\oplus\nu_R)(N),\qquad
\nu_R(y)=\mu(y)1_{s_R(y)\le R},
\]
expand/decompose the prime variable first, and only afterward expand or sieve `nu_R`. Search for a genuinely different cancellation mechanism from the existing selector-first coordinate.

Hard constraints observed: fixed even `N` throughout; no Lean/lake; no push; project writes only in `outputs/G275/`. No sibling was named as an independent duplicate in `tasks/G275.md`. I read the parent-integrated Route117/118/121 notes because the task explicitly requires comparison with those routes.

Read independently:

- `00_RESEARCH_PROTOCOL.md`.
- `tasks/G275.md`.
- `synthesis/PARENT_ROUTE_117_affine_two_Mobius_TypeII_core.md`.
- `synthesis/PARENT_ROUTE_118_selector_compression_and_two_sign_TypeII_target.md`.
- `synthesis/PARENT_ROUTE_121_q1_selector_projection_and_centered_core_unification.md`.
- For context only, `outputs/G117/RESULT.md`, `outputs/G118/RESULT.md`, and `outputs/G121/RESULT.md` were inspected before the parent synthesis locations were found. No theorem claim below depends on those child notes rather than the parent-integrated statements.

No external theorem is newly invoked in the G275 proof. The maximal all-residue Mobius-BV collar is used only as an inherited parent-certified reduction, exactly as permitted by the task's `Current parent state` section.

## 1. Prime-first exact normal form

Use only the finite divisor identity
\[
\Lambda(n)=(\mu*\log)(n)=\sum_{ab=n}\mu(a)\log b.
\]
Then, before touching `nu_R`,
\[
\boxed{
\mathcal P_R(N)=
\sum_{ab+y=N}\mu(a)\log b\,\nu_R(y).
}
\tag{T1}
\]
Equivalently, for fixed `a`, put `y=N-ab`:
\[
\boxed{
\mathcal P_R(N)=
\sum_{a<N}\mu(a)
\sum_{\substack{0<y<N\\y\equiv N\pmod a}}
\nu_R(y)\log\frac{N-y}{a}.
}
\tag{T2}
\]
This is the cleanest genuinely prime-first coordinate: the averaging variable exposed before selector expansion is the reflected variable `y` in one residue class modulo `a`, with an outer signed average over `a`.

Recombining the divisors at any fixed `y` returns exactly
\[
\sum_{ab=N-y}\mu(a)\log b=\Lambda(N-y),
\]
so full recombination of the prime-factor variables merely returns the original `Lambda oplus nu_R` convolution. Any benefit must therefore come from analytically exploiting `a` or `b` before recombination.

## 2. Selector-later expansion commutes exactly

Parent Route118 gives the exact selector identity
\[
\nu_R=c_R*\mu,
\qquad
c_R(q)=1_{P^+(q)\le R}\sum_{s\mid q,\ s\le R}\mu(s).
\]
Insert it into (T1) only now:
\[
\boxed{
\mathcal P_R(N)=
\sum_q c_R(q)
\sum_{ab+qm=N}\mu(a)\mu(m)\log b.
}
\tag{T3}
\]
This is finite Fubini: expanding `Lambda` first or `nu_R` first gives the same double-expanded object.

More generally, for any arithmetic functions `A,B` with `A*B=Lambda`,
\[
\sum_{ab+y=N}A(a)B(b)\nu_R(y)
=
\sum_qc_R(q)\sum_{ab+qm=N}A(a)B(b)\mu(m).
\tag{T4}
\]
Thus there is no order-of-expansion algebraic cancellation that is absent from the selector-first coordinate. Any claimed difference must be analytic, not an identity-level recombination.

## 3. Actual modulus after gcd normalization

Fix `q,a` in (T3) and write
\[
g=(a,q),\qquad a=ga_0,\quad q=gq_0,\quad(a_0,q_0)=1.
\]
The equation
\[
ab+qm=N
\]
has no solutions unless `g|N`. If `g|N`, division by `g` gives
\[
a_0b+q_0m=N/g,
\]
so
\[
\boxed{
m\equiv (N/g)\overline{q_0}\pmod{a_0},
\qquad a_0=\frac a{(a,q)}.
}
\tag{T5}
\]
Hence the prime-first/selector-later coordinate reproduces exactly Route118's actual modulus `a/(a,q)`. With `X_q=N/q`, the inherited maximal Mobius-BV Type-I deletion therefore acts on precisely the same range
\[
\frac a{(a,q)}\le X_q^{1/2}(\log X_q)^{-B}.
\tag{T6}
\]
So changing the order of expansion does not enlarge the certified Type-I region.

For `q=1`, (T5) reduces to modulus `a`, and the inherited collar is
\[
a\le A:=N^{1/2}(\log N)^{-B}.
\tag{T7}
\]

## 4. Selector-retained shares eliminate same-share q-cancellation

Fix one additive share `y=N-ab>0`. Parent Route121 proves that every nonzero `q>1` coefficient has
\[
P^+(q)\le R,\qquad \operatorname{rad}(q)>R.
\]
If `q|y`, then `rad(q)|s_R(y)`. Therefore
\[
s_R(y)\le R
\Longrightarrow
\text{no nonzero }q>1\text{ correction divides }y.
\]
Consequently, on every retained share,
\[
\boxed{
\nu_R(y)=\mu(y)
\quad\text{and the selector expansion consists only of }q=1.
}
\tag{T8}
\]
This fact is independent of whether `Lambda` was decomposed before or after the selector.

Combining (T1) and (T8), the retained prime-first slice is exactly
\[
\boxed{
\mathcal T_{\rm ret}(N)=
\sum_{ab+y=N\atop s_R(y)\le R}
\mu(a)\mu(y)\log b.
}
\tag{T9}
\]
No `q>R` same-share term exists that could cancel a term of (T9).

Important qualification: this does not rule out global cancellation in the one fixed total signed `c_R(q)` aggregate between retained `q=1` shares and correction terms living on different selector-excluded shares. It only rules out a new same-share cancellation mechanism created by changing the expansion order.

## 5. Hard large-a coordinate and the only possible new averaging source

After the inherited `q=1` Type-I collar (T7), the hard part has
\[
a>A=N^{1/2}L^{-B},\qquad L=\log N.
\]
Since `ab<N`,
\[
2\le b< N/A=N^{1/2}L^B,
\]
where `b=1` disappears because `log 1=0`. Reorder the hard `q=1` aggregate by `b`:
\[
\boxed{
\mathcal T_{1,\rm hard}(N)=
\sum_{2\le b<N/A}(\log b)
\sum_{A<a<N/b}\mu(a)\mu(N-ab),
}
\tag{T10}
\]
with the selector-retained version obtained by inserting `1_{s_R(N-ab)\le R}`.

This is the one feature worth preserving in the prime-first coordinate: it asks for cancellation in the single signed `b`-aggregate, not for an estimate for every fixed `b`. A future theorem tailored to exactly this one aggregate could in principle be weaker than a localization-uniform family of fixed-slope estimates.

But ordinary localization stability in `b` immediately recovers hard fixed-target slices. For example the `b=2` component is
\[
(\log2)\sum_{A<a<N/2}\mu(a)\mu(N-2a).
\tag{T11}
\]
Since `N` is even, putting `t=N/2-a` yields
\[
\mu(N-2a)=\mu(2t)=
\begin{cases}
-\mu(t),&t\text{ odd},\\
0,&t\text{ even},
\end{cases}
\]
so (T11) becomes the parity-restricted fixed-target two-Mobius correlation
\[
\boxed{
-(\log2)
\sum_{0<t<N/2-A\atop t\text{ odd}}
\mu(N/2-t)\mu(t).
}
\tag{T12}
\]
Thus any theorem uniform under ordinary `b` localization would already need an every-fixed-target two-Mobius estimate of the forbidden strength. The only potentially weaker theorem interface is nonlocal cross-`b` cancellation in the one exact logarithmically weighted aggregate (T10).

## 6. Absolute-value and Cauchy losses

No absolute-value replacement is used. Its loss is much too large. Trivially,
\[
\left|\sum_{A<a<N/b}\mu(a)\mu(N-ab)\right|\le N/b,
\]
so termwise absolute values in (T10) give
\[
\sum_{b\le N/A}(\log b)\frac Nb
\asymp \frac N2\left(\log\frac NA\right)^2
= N\,\Theta(L^2),
\tag{T13}
\]
whereas the target is `o(N/L)`. This loses roughly three logarithmic powers even before selector bookkeeping.

A naive unweighted Cauchy estimate is worse: with `B_0=N/A=N^{1/2}L^B`,
\[
\Big(\sum_{b\le B_0}(\log b)^2\Big)^{1/2}
\Big(\sum_{b\le B_0}(N/b)^2\Big)^{1/2}
\ll N\sqrt{B_0}\,L
=N^{5/4+o(1)},
\tag{T14}
\]
again far above `N/L`. Therefore cancellation of the signed two-Mobius aggregate is indispensable.

## 7. Comparison with Routes117 and 118

Route118 comparison: equations (T3)-(T6) reproduce its exact selector-expanded two-sign equation and actual modulus. Prime-first order gives no larger BV-legal Type-I region. On retained shares (T8), the high-`q` correction band is absent termwise.

Route117 comparison: the `q=1` hard sum (T10) is the same affine two-Mobius residual after renaming `a<->d`, `b<->k` and ignoring only the already-negligible endpoint bookkeeping. Its fixed-small-`b` sectors remain highly unbalanced; the coordinate change does not turn the survivor into a purely balanced Type-II problem.

Therefore the expansion-order experiment does not uncover a hidden algebraic cancellation. It does identify the sharp theorem-facing distinction: a theorem for the one fixed signed `b` aggregate may be weaker than one stable under `b` localization, but no audited result is supplied here for that aggregate.

## 8. Frozen obstruction

First exact obstruction:

1. prime-first and selector-first expansions commute exactly;
2. after gcd normalization they have the same actual modulus `a/(a,q)`;
3. on every selector-retained share `s_R(y)<=R`, all nonzero `q>1` corrections vanish termwise;
4. after the inherited small-actual-modulus collar, the retained `q=1` large-`a` slice is the fixed-target two-Mobius aggregate (T10), containing fixed-slope slices such as (T12);
5. recombining the prime factorization instead simply returns `(Lambda oplus nu_R)(N)`.

Thus this attack closes neither the retained `q=1` slice nor Goldbach. The only logically open extra mechanism is nonlocal cancellation in the single complete signed `b` aggregate and/or the single complete signed `c_R(q)` aggregate across different additive shares. No theorem establishing the required `o(N/log N)` bound is proved or invoked here.
