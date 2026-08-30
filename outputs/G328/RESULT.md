# G328 RESULT — hostile audit of the G295 pivotal derivative Type-I gain

## Verdict

**CERTIFY, with a target-population caveat.**

The claimed derivative actual-modulus Type-I deletion is valid after restoring the full adversarial ledger. For every fixed requested logarithmic order `A`, there are fixed constants `B=B_MV(A+O(1))` and `C_A` such that, with
\[
Q_\partial
=R\exp(C_A\log(2R)\log\log N)
=\exp(O_A((\log\log N)^4))=N^{o(1)},
\]
one has
\[
\boxed{
\begin{aligned}
\mathcal B_1(N)
&=
\sum_{\substack{R<q\le Q_\partial\\P^+(q)\le R,\ \operatorname{rad}(q)>R}}
 c_R(q)\log q
\sum_{\substack{dk+qm=N\\
d/(d,q)>\sqrt{N/q}\,(\log(N/q))^{-B}}}
\mu(d)\mu(m)\log k\\
&\qquad+O_A(N\log^{-A}N).
\end{aligned}}
\tag{1}
\]

Thus the complete actual-modulus range
\[
\boxed{
\frac{d}{(d,q)}\le \sqrt{N/q}\,(\log(N/q))^{-B}
}
\tag{2}
\]
is arbitrary-log negligible in the first selector derivative.

The one caveat is wording: the extremal `g=(d,q)=q` layer requires `q|N`. Therefore the above-square-root geometric gain need not be populated for every adversarial fixed target. The theorem deletes every such gcd-heavy layer **when it occurs**; it does not assert that every even `N` possesses one.

Goldbach remains **OPEN**.

## q-support and absence of the Route126 atom

The derivative is exactly
\[
\mathcal B_1(N)
=\sum_{q<N}c_R(q)(\log q)
\sum_{dk+qm=N}\mu(d)\mu(m)\log k.
\tag{3}
\]
Route118 gives `c_R(q)=0` for `2<=q<=R`, while `log1=0`. Consequently every live derivative slope satisfies
\[
\boxed{q>R,\quad P^+(q)\le R,\quad \operatorname{rad}(q)>R.}
\tag{4}
\]
The `q=1` atom is therefore absent identically, before any localization or absolute value. The Type-I proof does not localize `k`; the full `log k` weight is handled by Abel summation. Hence the Route126 `q=1/k=2` no-free-lunch obstruction is not secretly invoked by this deletion lemma.

## High-q Rankin restoration with log q

The additional derivative factor `log q` does not invalidate the Route118 smooth tail. From
\[
|c_R(q)|\le 1_{P^+(q)\le R}
\sum_{s\mid q,\ s\le R}\mu^2(s)
\]
and Rankin at
\[
\sigma=1-1/\log(2R)
\]
one obtains
\[
\sum_q\frac{|c_R(q)|\log q}{q^\sigma}
\ll(\log R)^C.
\tag{5}
\]
Indeed `p^{1/log(2R)}<=e`; the positive Euler majorant costs only `exp(O(sum_{p<=R}1/p))=(log R)^{O(1)}`, while inserting `log q` costs `O(sum_{p<=R}log p/p)=O(log R)`.

Therefore
\[
\sum_{q>Q}\frac{|c_R(q)|\log q}{q}
\ll Q^{-1/\log(2R)}(\log R)^C.
\tag{6}
\]
Since
\[
\left|\sum_{dk+qm=N}\mu(d)\mu(m)\log k\right|
=\left|\sum_{m<N/q}\mu(m)\Lambda(N-qm)\right|
\le N\log N/q,
\tag{7}
\]
choosing `Q=Q_partial` as in (1) makes the entire high-q derivative tail `O_A(N log^{-A}N)`.

## Actual modulus, nonprimitive residues, and Abel weight

Fix `(q,d)` and put
\[
g=(d,q),\qquad a=d/g,\qquad b=q/g.
\]
If `g` does not divide `N`, there is no solution. If `g|N`, then
\[
ak+bm=N/g,
\]
so, because `(a,b)=1`,
\[
\boxed{m\equiv (N/g)\overline b\pmod a.}
\tag{8}
\]
The residue in (8) may be nonprimitive.

The needed primary theorem was inspected directly:

H. Siebert and D. Wolke, *Über einige Analoga zum Bombierischen Primzahlsatz*, **Math. Z. 122 (1971), 327–341, Korollar 1, p. 328**. For every fixed exponent there is a logarithmic loss `B` such that the Möbius progression sums, maximized over **all residue classes** and all endpoints, have Bombieri–Vinogradov strength through `x^{1/2}/(log x)^B`. No reduced-residue hypothesis is present. Murty–Vatwani, Proposition 3, p.115, was used only as a legible modern restatement of this primary corollary.

For fixed `(q,d)`, the inner sum is
\[
T_{q,d}
=\sum_{m\le(N-d)/q\atop m\equiv r\,(a)}
\mu(m)\log\frac{N-qm}{d}.
\]
The logarithmic weight is monotone, has supremum and total variation `O(log N)`, and vanishes at `k=1`. Hence Abel summation gives
\[
|T_{q,d}|
\ll (\log N)
\max_{Y\le X_q}
\left|\sum_{m\le Y\atop m\equiv r\,(a)}\mu(m)\right|,
\qquad X_q=N/q.
\tag{9}
\]

## gcd multiplicity and full family ledger

For fixed `q`, the split `g=(d,q)`, `d=ga` is unique and satisfies
\[
g|q,\qquad (a,q/g)=1.
\]
If the equation is soluble, also `g|N`. Thus the number of gcd layers is at most `tau((q,N))<=tau(q)`. There is no overlap or double counting.

Apply Siebert–Wolke separately at the q-dependent scale `x=X_q=N/q`. Since `q<=Q_partial=N^{o(1)}`,
\[
X_q=N^{1-o(1)},\qquad \log X_q=(1+o(1))\log N
\]
uniformly.

For a spare theorem exponent `A_0`, summing (9) over
\[
a\le X_q^{1/2}(\log X_q)^{-B_{MV}(A_0)}
\]
and over all gcd layers gives
\[
\ll
N(\log N)^{1-A_0+o(1)}
\sum_{q\le Q_\partial}
\frac{|c_R(q)|\tau(q)\log q}{q}.
\]
Using Route118's independently certified reciprocal ledger
\[
\sum_q|c_R(q)|\tau(q)/q\ll(\log R)^4
\]
and `log q<=log Q_partial=(log N)^{o(1)}`, the last display is `O_A(N log^{-A}N)` after taking `A_0=A+3`, say. This certifies (1)–(2).

## Exact above-square-root region

Let the naked Route111 collar be
\[
Q_{111}=\sqrt N\,(\log N)^{-B_0}
\]
for any fixed `B_0`. In a gcd layer `g=(d,q)`, the derivative Type-I deletion extends to
\[
d\le g\sqrt{N/q}\,(\log(N/q))^{-B}.
\tag{10}
\]
Hence a genuinely above-Route111 interval exists exactly when
\[
\boxed{
\frac g{\sqrt q}>
\frac{(\log(N/q))^B}{(\log N)^{B_0}}.
}
\tag{11}
\]
Every live derivative `q` satisfies `q>R`, and
\[
\sqrt R
=\exp\!\left(\tfrac12(\log\log(3N))^3\right)
\gg (\log N)^C
\]
for every fixed constant `C`. Therefore the unknown but fixed Siebert–Wolke loss `B=B_MV(A_0)` cannot erase the gcd-heavy region. In the possible extremal layer `g=q`, (10) becomes
\[
\boxed{d\le\sqrt{Nq}\,(\log(N/q))^{-B},}
\tag{12}
\]
and (11) holds eventually for every fixed `B,B_0`.

Again, `g=q` is possible only if `q|N`; no uniform population claim is made.

## Overlap / double-counting audit

Equation (3) is an exact divisor expansion of `D_R(N-dk)`: every `q` corresponds to the unique `m=(N-dk)/q`. For fixed `q`, every `d` belongs to one and only one gcd layer `g=(d,q)`. Enlarging the progression-modulus sum by dropping `(a,q/g)=1` is only an upper-bound step. Therefore there is no duplicate family factor missing from the proof.

## Reusable statement

**Derivative actual-modulus Type-I lemma.** For fixed even `N`, Route118 selector coefficient `c_R`, and any fixed `A>0`, there exist fixed `B,C_A>0` such that the contribution to `B_1(N)` from all tuples with
\[
R<q\le Q_\partial,
\qquad
\frac d{(d,q)}\le\sqrt{N/q}(\log(N/q))^{-B}
\]
is `O_A(N log^{-A}N)`, and the omitted `q>Q_partial` derivative tail is also `O_A(N log^{-A}N)`.

This statement is fixed-target, permits nonprimitive residues, contains every gcd layer and endpoint, and does not require q- or k-localization stability.

## Exact checker

`outputs/G328/checker.py`, written and executed before unblinding G295, verifies on finite exact ranges:
- low-q annihilation and live q-support;
- the gcd reduction and actual residue class for solutions of `dk+qm=N`;
- uniqueness of the `(g,a)` gcd parameterization;
- existence of finite live squarefree derivative slopes.

It returned:

`PASS: q-support, actual-modulus congruence, and gcd partition checks`.

## Independence status and post-unblinding comparison

This verdict and its derivation were durably written **before** reading G295's RESULT/TRACE, as required. Only afterward was G295 unblinded.

The comparison found no mathematical contradiction. G295 independently has the same actual modulus, gcd multiplicity, Abel factor, q-dependent scale, Type-I boundary, and surviving coprime Type-II sector. Two refinements emerge from the hostile audit:

1. The underlying **primary** theorem is Siebert–Wolke, *Math. Z.* 122 (1971), Korollar 1, p.328. Murty–Vatwani Proposition 3, p.115, is a correct modern restatement but is not the original source of the theorem.
2. The illustrative extremal layer `g=q` is geometrically valid but requires `q|N` by solvability. Hence it is not uniformly populated for every fixed adversarial target.

G295's high-q shortcut—using `log q<=log N` and requesting spare powers in Route118's absolute Rankin tail—is also valid; equations (5)–(7) above independently verify the stronger weighted-tail statement.

## Goldbach

**OPEN.** The derivative Type-I wedge is certified, but the complementary fixed-target signed Type-II aggregate remains unproved.
