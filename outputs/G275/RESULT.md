# G275 RESULT — prime-first expansion commutes with selector compression; no hidden same-share cancellation

Date: 2026-08-30
Durable child: `goldbach-g275-260830`
Logical session: `s_10206988b83ae7d9439b13cd`
Session run: `r_9c15bf61f779a85588c15990`

## Verdict

**Negative certificate, with one sharpened theorem interface.** Expanding the prime variable first does produce a clean alternative coordinate, but after the selector is expanded the resulting finite sum is exactly the same double-expanded object as in Route118. After the natural gcd normalization, the actual progression modulus is again
\[
\frac{a}{(a,q)}.
\]
On every selector-retained additive share `y` with `s_R(y)<=R`, every nonzero `q>1` selector correction is absent termwise, so changing the order of expansion creates no same-share cancellation reservoir for the hard `q=1` slice.

After the parent-certified small-actual-modulus Type-I collar is removed, the prime-first coordinate becomes
\[
\sum_{2\le b<N/A}(\log b)
\sum_{A<a<N/b}\mu(a)\mu(N-ab),
\qquad
A=N^{1/2}(\log N)^{-B},
\]
with the selector-retained version carrying `1_{s_R(N-ab)<=R}`. This is the same fixed-target affine two-Mobius obstruction seen from Route117, including highly unbalanced fixed-small-`b` sectors.

The only potentially weaker new interface is to seek cancellation in this **single complete signed `b`-aggregate**, without requiring uniformity under ordinary `b` localization. If one asks for localization stability, the `b=2` slice is already a parity-restricted fixed-target two-Mobius correlation. No such theorem is proved or invoked here.

Goldbach remains open.

## Averaging source

Before selector expansion, the exact prime-first identity is
\[
\boxed{
\mathcal P_R(N)
=
\sum_{a<N}\mu(a)
\sum_{\substack{0<y<N\\y\equiv N\pmod a}}
\nu_R(y)\log\frac{N-y}{a}.
}
\tag{1}
\]
Thus the exposed averaging family is the outer factor `a`, with `y` running in the fixed residue class `N mod a`. After the inherited Type-I range is removed, the same hard object can instead be written with an outer average over
\[
2\le b<N/A=N^{1/2}(\log N)^B.
\]
That `b`-average is the only possible new averaging source found by changing the order of expansion.

There is **no averaging in the Goldbach target `N`**. The target remains fixed throughout.

## Fixed-N audit

Use the exact finite divisor identity
\[
\Lambda(n)=\sum_{ab=n}\mu(a)\log b.
\]
Then
\[
\boxed{
\mathcal P_R(N)
=
\sum_{ab+y=N}\mu(a)\log b\,\nu_R(y).
}
\tag{2}
\]
Now insert the parent-certified exact selector factorization only afterward:
\[
\nu_R=c_R*\mu.
\]
Finite Fubini gives
\[
\boxed{
\mathcal P_R(N)
=
\sum_q c_R(q)
\sum_{ab+qm=N}\mu(a)\mu(m)\log b.
}
\tag{3}
\]
Therefore expanding `Lambda` first and `nu_R` second is algebraically identical to expanding them in the opposite order.

For fixed `a,q`, let
\[
g=(a,q),\qquad a=ga_0,\qquad q=gq_0,\qquad(a_0,q_0)=1.
\]
The equation `ab+qm=N` has no solutions unless `g|N`; otherwise
\[
a_0b+q_0m=N/g,
\]
and hence
\[
\boxed{
m\equiv (N/g)\overline{q_0}\pmod{a_0},
\qquad a_0=\frac{a}{(a,q)}.
}
\tag{4}
\]
So the actual modulus is exactly the Route118 modulus `a/(a,q)`. The coordinate change does not enlarge the certified Mobius-BV Type-I region.

More decisively, fix an additive share `y=N-ab`. Parent Route121 gives that any nonzero correction coefficient `c_R(q)` with `q>1` satisfies
\[
P^+(q)\le R,
\qquad
\operatorname{rad}(q)>R.
\]
If `q|y`, then `rad(q)|s_R(y)`. Therefore
\[
\boxed{
s_R(y)\le R
\Longrightarrow
\text{no nonzero }q>1\text{ correction divides }y.
}
\tag{5}
\]
On every selector-retained share,
\[
\nu_R(y)=\mu(y)
\]
and the selector expansion literally contains only `q=1`. Thus fixed `N` remains fatal on the hard retained support: there is no same-share selector correction with which the prime-first decomposition could recombine.

If the prime factors are fully recombined at fixed `y`, then
\[
\sum_{ab=N-y}\mu(a)\log b=\Lambda(N-y),
\]
so one simply returns to the original convolution `(Lambda oplus nu_R)(N)`. If they are not recombined, the large-`a` sector below survives as a two-Mobius fixed-target correlation. This is the prime-first dichotomy.

## Quantitative ledger

Write
\[
L=\log N,
\qquad
R=\exp((\log\log(3N))^3)=N^{o(1)}.
\]
The inherited Route118 selector compression has support
\[
q=1
\quad\text{or}\quad
R<q\le Q_A,
\qquad
Q_A=\exp(O_A((\log\log N)^4))=N^{o(1)},
\]
after an arbitrary-log negligible high-`q` tail. For such `q`, the natural reflected length is
\[
X_q=N/q=N^{1-o(1)}.
\]

The inherited actual-modulus Type-I deletion is
\[
\boxed{
\frac{a}{(a,q)}
\le
\frac{X_q^{1/2}}{(\log X_q)^B},
}
\tag{6}
\]
with arbitrary-logarithmic aggregate error after choosing `B=B(A)`.

For `q=1`, put
\[
A=N^{1/2}L^{-B}.
\]
The surviving hard slice is
\[
\boxed{
T_{1,\mathrm{hard}}(N)
=
\sum_{2\le b<N/A}(\log b)
\sum_{A<a<N/b}\mu(a)\mu(N-ab),
}
\tag{7}
\]
up to the already-inherited endpoint bookkeeping. Its selector-retained restriction is obtained by inserting
\[
1_{s_R(N-ab)\le R}.
\]
The main lengths are therefore
\[
a>N^{1/2}L^{-B},
\qquad
2\le b<N^{1/2}L^B,
\qquad
0<N-ab<N.
\]
Highly unbalanced sectors survive: fixed `b=2,3,...` are allowed while `a` has length comparable with `N`.

The required target is
\[
\boxed{o(N/L).}
\]
Termwise absolute values are hopelessly too large. Trivially,
\[
\left|
\sum_{A<a<N/b}\mu(a)\mu(N-ab)
\right|
\le N/b,
\]
so
\[
\sum_{b<N/A}(\log b)\frac Nb
\asymp
\frac N2\left(\log\frac NA\right)^2
=N\,\Theta(L^2),
\tag{8}
\]
roughly three logarithmic powers above the target. A naive unweighted Cauchy estimate is even worse:
\[
\ll
N\sqrt{N/A}\,L
=N^{5/4+o(1)}.
\tag{9}
\]
Neither estimate is used as a proof step; they quantify why genuine signed cancellation is mandatory.

For ordinary `b` localization, the fixed `b=2` slice is
\[
(\log2)
\sum_{A<a<N/2}\mu(a)\mu(N-2a).
\tag{10}
\]
Because `N` is even, writing `t=N/2-a` gives
\[
\boxed{
-(\log2)
\sum_{0<t<N/2-A\atop t\text{ odd}}
\mu(N/2-t)\mu(t),
}
\tag{11}
\]
a parity-restricted, fixed-target two-Mobius correlation. Hence a theorem uniform under ordinary `b` localization would already require a fixed-target estimate of precisely the missing kind.

## Primary-source ledger

No external theorem is newly used to prove the G275 no-go statement. The proof is finite algebra plus the parent-certified structural inputs explicitly granted in `tasks/G275.md`.

Project sources independently read and used:

- `00_RESEARCH_PROTOCOL.md` — project discipline and claim status.
- `tasks/G275.md` — assigned attack and inherited parent state.
- `synthesis/PARENT_ROUTE_117_affine_two_Mobius_TypeII_core.md` — comparison target for the large-`a`/small-`b` affine residual.
- `synthesis/PARENT_ROUTE_118_selector_compression_and_two_sign_TypeII_target.md` — exact `nu_R=c_R*mu`, selector support, high-`q` tail, and inherited actual-modulus Type-I collar.
- `synthesis/PARENT_ROUTE_121_q1_selector_projection_and_centered_core_unification.md` — exact termwise absence of nonzero `q>1` corrections on selector-retained shares and the localization no-free-lunch principle.

The maximal all-residue Mobius-BV theorem is not re-invoked as a new G275 literature theorem; its Type-I deletion is treated as part of the task's certified parent context, as instructed. No claim here depends on a new literature lookup.

## Reusable statement

### Prime-first commutation and retained-atom obstruction lemma

Let `N` be fixed, let `nu_R=c_R*mu` be the exact Route118 selector factorization, and let `A,B` be any arithmetic functions satisfying
\[
A*B=\Lambda.
\]
Then
\[
\boxed{
\sum_{ab+y=N}A(a)B(b)\nu_R(y)
=
\sum_qc_R(q)
\sum_{ab+qm=N}A(a)B(b)\mu(m).
}
\tag{12}
\]
For fixed `a,q`, the progressed Mobius variable lies in one residue class modulo
\[
\boxed{a/(a,q)}
\]
whenever `(a,q)|N`. Thus prime-first and selector-first decompositions have the same actual progression modulus.

Moreover, if `s_R(y)<=R`, then every nonzero `q>1` correction is absent termwise at that share. Hence on the retained support
\[
\boxed{
\sum_{ab+y=N\atop s_R(y)\le R}A(a)B(b)\nu_R(y)
=
\sum_{ab+y=N\atop s_R(y)\le R}A(a)B(b)\mu(y),
}
\tag{13}
\]
and no change in the order of the two convolution expansions can create a same-share `q>1` cancellation.

In the special choice `A=mu`, `B=log`, after the parent-certified `q=1` small-`a` collar, the survivor is the fixed-target affine two-Mobius aggregate (7). Therefore any localization-stable theorem that closes the prime-first route also closes fixed-slope slices such as (11). The only strictly weaker possible theorem interface is a bound for the **single complete signed aggregate** (7), exploiting cross-`b` cancellation without ordinary localization uniformity.

This lemma is exact and reusable for any future attempt to change the order of prime-factor and selector-factor expansions.

## Comparison with Routes117/118

Route118 is recovered exactly after the selector is finally expanded: equations (3)-(6) give the same two-sign equation and the same actual modulus. Thus the expansion order does not buy extra Type-I range.

Route117 is recovered on the hard `q=1` atom: equation (7), after renaming `a<->d` and `b<->k`, is its affine two-Mobius residual, including the corrected fact that highly unbalanced sectors survive. The prime-first coordinate therefore does not replace the known obstruction by a genuinely different balanced Type-II problem.

The only additional organizational lesson is that the `b`-sum should remain signed as long as possible. Requiring estimates for each `b` separately is stronger than necessary, but any standard localization-uniform theorem still contains the fixed-target `b=2` obstruction.

## Goldbach

**OPEN.** G275 proves no Goldbach closure. The first exact obstruction is frozen at the selector-retained `q=1` large-`a` two-Mobius aggregate. Global cancellation in the one fixed full `b` aggregate, or in the one fixed full signed `c_R(q)` aggregate across different additive shares, remains logically possible but unproved here.
