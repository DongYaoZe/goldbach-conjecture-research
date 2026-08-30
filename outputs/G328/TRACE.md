# G328 TRACE — independent hostile audit of the pivotal derivative Type-I gain

Date: 2026-08-30
Durable child: `goldbach-g328-260830`
Logical session: `s_f034bd5ad652abee21815162`
Role: independent adversarial duplicate of G295

## 0. Independence fence

Before writing this audit I read:
- `tasks/G328.md`;
- `00_RESEARCH_PROTOCOL.md`;
- current parent Routes111, 118, 123, 126, 127, 131;
- the primary Siebert–Wolke source described below.

I did **not** read `outputs/G295/RESULT.md` or `outputs/G295/TRACE.md`, and did not read the independent sibling G327. The derivation, checker, and preliminary verdict below were written durably before any G295 unblinding.

No Lean/lake and no push are used. All writes are under `outputs/G328`.

Write
\[
L=\log N,\qquad R=\exp((\log\log(3N))^3),
\]
and use Route118's exact selector coefficient
\[
c_R(q)=1_{P^+(q)\le R}\sum_{s\mid q,\,s\le R}\mu(s).
\]
The Route123 first derivative is
\[
\mathcal B_1(N)=\sum_{dk<N}\mu(d)(\log k)D_R(N-dk)
\]
with
\[
D_R(y)=\sum_{q\mid y}c_R(q)\mu(y/q)\log q.
\]
Hence, by the finite divisor substitution `y=qm`, exactly
\[
\boxed{
\mathcal B_1(N)=\sum_{q<N}c_R(q)(\log q)
\sum_{dk+qm=N}\mu(d)\mu(m)\log k.
}
\tag{0.1}
\]
There is no overlap in (0.1): for fixed `(d,k,y)`, each divisor `q|y` has the unique quotient `m=y/q`.

## 1. q-support audit

Route118 gives
\[
c_R(q)=0\qquad(2\le q\le R),
\]
and more generally nonzero support only at `q=1` or at
\[
P^+(q)\le R,\qquad \operatorname{rad}(q)>R.
\]
The derivative multiplier satisfies `log 1=0`. Therefore every actually live derivative slope obeys
\[
\boxed{q>R,\quad P^+(q)\le R,\quad \operatorname{rad}(q)>R.}
\tag{1.1}
\]
This is exact. In particular, the Route126 `q=1` atom is absent before any analytic estimate is applied.

`outputs/G328/checker.py` verifies the support implications for several exact finite cutoffs and also exhibits live squarefree `q>R` examples.

## 2. High-q derivative Rankin tail with the extra log q

The original Route118 high-q tail cannot simply be quoted unchanged because G328 must pay one extra factor `log q`. Here is an independent Rankin restoration.

From the coefficient formula,
\[
|c_R(q)|\le 1_{P^+(q)\le R}\sum_{s\mid q,\,s\le R}\mu^2(s).
\tag{2.1}
\]
Set
\[
\eta=1/\log(2R),\qquad \sigma=1-\eta.
\]
For `p<=R`, `p^eta<=e`. Thus the absolutely majorized Dirichlet product at `sigma` satisfies
\[
\sum_q\frac{|c_R(q)|}{q^\sigma}
\le
\left(\sum_{s\le R}\frac{\mu^2(s)}{s^\sigma}\right)
\prod_{p\le R}(1-p^{-\sigma})^{-1}
\le (\log R)^{C_0}.
\tag{2.2}
\]
The last polylog bound follows elementarily from `p^{-sigma}<=e/p`, the Euler bound `sum_{p<=R}1/p<=log log R+O(1)`, and convergence of `sum p^{-2}`.

Differentiating the two positive majorant factors, or equivalently inserting `log s+log h`, costs only
\[
O\!\left(\sum_{p\le R}\frac{\log p}{p}\right)=O(\log R),
\]
where `sum_{p<=x} log p/p=O(log x)` follows by partial summation from the elementary Chebyshev bound `theta(x)=O(x)`. Hence
\[
\boxed{
\sum_q\frac{|c_R(q)|\log q}{q^\sigma}
\ll (\log R)^{C_1}.
}
\tag{2.3}
\]
For `q>Q`, Rankin gives
\[
\boxed{
\sum_{q>Q}\frac{|c_R(q)|\log q}{q}
\ll Q^{-1/\log(2R)}(\log R)^{C_1}.
}
\tag{2.4}
\]
Now
\[
F_q(N):=\sum_{dk+qm=N}\mu(d)\mu(m)\log k
=\sum_{m<N/q}\mu(m)\Lambda(N-qm),
\]
so the exact counting bound is
\[
|F_q(N)|\le N L/q.
\tag{2.5}
\]
Take, for the requested final logarithmic order `A`,
\[
Q_\partial
=R\exp(C_A\log(2R)\log L)
=\exp(O_A((\log\log N)^4))=N^{o(1)}.
\tag{2.6}
\]
For `C_A` sufficiently large, (2.4)--(2.6) yield
\[
\boxed{
\sum_{q>Q_\partial}c_R(q)(\log q)F_q(N)
=O_A(NL^{-A}).
}
\tag{2.7}
\]
Thus the extra `log q` does **not** break the high-q tail; it costs only one poly-`log R` factor and a harmless adjustment of `C_A`.

## 3. Exact actual modulus and nonprimitive residue

Fix a surviving `q<=Q_partial` and a positive `d`. Put
\[
g=(d,q),\qquad a=d/g,\qquad b=q/g.
\]
Then `(a,b)=1`. The equation
\[
dk+qm=N
\]
has no solution unless `g|N`. If `g|N`, division by `g` gives
\[
ak+bm=N/g.
\tag{3.1}
\]
Therefore `m` lies in the single residue class
\[
\boxed{
m\equiv (N/g)\overline b\pmod a.}
\tag{3.2}
\]
This residue may be nonprimitive: its gcd with `a` can be larger than 1 when `N/g` shares factors with `a`. No coprimality may be inserted.

The needed external theorem genuinely allows this.

### Primary-source theorem audit

Primary source inspected directly through the Göttinger Digitalisierungszentrum scan/OCR:

H. Siebert and D. Wolke, **Über einige Analoga zum Bombierischen Primzahlsatz**, *Mathematische Zeitschrift* **122** (1971), 327–341.

- **Korollar 1, printed p. 328.** For the Möbius function, for every fixed `A>0` there is `B=B(A)>0` such that the sum over moduli up to the square-root/logarithmic range of
  `max_{l mod k} max_{y<=x} |sum_{n<=y, n=l mod k} mu(n)|`
  is `<< x/(log x)^A`.
- The maximization is over **all** residue classes `l mod k`; there is no reduced-residue or primitive-class hypothesis.
- The averaging variable is the actual progression modulus `k`; the endpoint is maximal over every `y<=x`.

For readability, the exact modern notation was cross-checked against Murty–Vatwani, *A remark on a conjecture of Chowla*, Proposition 3, printed p. 115, which explicitly restates Siebert–Wolke Corollary 1 as
\[
\boxed{
\sum_{a\le x^{1/2}/(\log x)^{B_{MV}}}
\max_{r\pmod a}\max_{Y\le x}
\left|\sum_{n\le Y,\,n\equiv r\,(a)}\mu(n)\right|
\ll_A x(\log x)^{-A}.
}
\tag{3.3}
\]
Murty–Vatwani is used here only as a legible restatement; the cited theorem is the original Siebert–Wolke Corollary 1.

Thus (3.2), including nonprimitive residues, is legally covered.

## 4. Abel weight audit

For fixed `(q,d)` satisfying `g|N`, write the inner progression as
\[
T_{q,d}
=
\sum_{\substack{m\le (N-d)/q\\m\equiv r_{q,d}\,(a)}}
\mu(m)\log\frac{N-qm}{d}.
\tag{4.1}
\]
On the allowed interval the weight
\[
w(m)=\log((N-qm)/d)
\]
is nonnegative and monotone decreasing. Its supremum and total variation are both `O(L)`; the `k=1` endpoint has weight `log1=0`, so there is no singular endpoint contribution. Abel summation gives
\[
\boxed{
|T_{q,d}|\ll L\max_{Y\le X_q}
\left|\sum_{\substack{m\le Y\\m\equiv r_{q,d}\,(a)}}\mu(m)\right|,
\qquad X_q=N/q.
}
\tag{4.2}
\]
No `k` localization is used.

## 5. gcd multiplicity, overlap, and q-dependent X_q

For fixed `q`, every `d` has the **unique** layer `g=(d,q)`. Writing `d=ga` gives
\[
g|q,\qquad (a,q/g)=1.
\tag{5.1}
\]
If solutions occur, additionally `g|N`. Therefore, after absolute values, the number of `g` layers is at most
\[
\tau((q,N))\le\tau(q).
\tag{5.2}
\]
There is no overlap/double counting: `(g,a)` is uniquely recovered from `(q,d)`. Dropping the condition `(a,q/g)=1` and the coefficient `mu(ga)` only enlarges the absolute bound.

For each fixed `q`, apply (3.3) with the **q-dependent scale**
\[
x=X_q=N/q.
\]
Since `q<=Q_partial=N^{o(1)}`, uniformly in the retained band
\[
X_q=N^{1-o(1)},\qquad \log X_q=(1+o(1))L,
\tag{5.3}
\]
so there is no hidden loss from replacing `log X_q` by `L` up to fixed constants.

Let `A_0` be a spare theorem exponent and let
\[
B=B_{MV}(A_0).
\]
Summing (4.2) over the complete actual-modulus Type-I range
\[
\boxed{
a=\frac d{(d,q)}\le
\frac{X_q^{1/2}}{(\log X_q)^B}}
\tag{5.4}
\]
gives, for each `(q,g)`,
\[
\ll L\,X_q(\log X_q)^{-A_0}.
\]
After the `g` layers and derivative coefficient are restored, the full low-actual-modulus contribution is
\[
\ll
NL\,L^{-A_0+o(1)}
\sum_{q\le Q_\partial}\frac{|c_R(q)|\tau(q)\log q}{q}.
\tag{5.5}
\]
Route118's independently certified coefficient ledger gives
\[
\sum_q\frac{|c_R(q)|\tau(q)}q\ll(\log R)^4.
\]
Since `log q<=log Q_partial=O_A(log R log L)`, (5.5) is
\[
\ll_A N L^{1-A_0+o(1)}.
\]
Choosing `A_0=A+3` (or any fixed larger spare exponent) proves
\[
\boxed{
\text{the complete range (5.4) contributes }O_A(NL^{-A}).
}
\tag{5.6}
\]
The unspecified constant `B_{MV}(A_0)` can be arbitrarily large as a fixed function of `A_0`; the proof does not assume a numerical value for it.

## 6. Exact certified survivor and the alleged above-root gain

Combining the derivative support, high-q tail, and actual-modulus BV deletion gives the certified reduction
\[
\boxed{
\begin{aligned}
\mathcal B_1(N)
&=
\sum_{\substack{R<q\le Q_\partial\\P^+(q)\le R,\,\operatorname{rad}(q)>R}}
 c_R(q)\log q
\sum_{\substack{dk+qm=N\\
d/(d,q)>X_q^{1/2}(\log X_q)^{-B}}}
\mu(d)\mu(m)\log k\\
&\qquad+O_A(NL^{-A}).
\end{aligned}}
\tag{6.1}
\]
This is the exact certified Type-I region. Goldbach is not closed because the complementary actual-modulus Type-II sector remains.

To compare with the naked Route111 collar, let
\[
Q_{111}=\sqrt N\,L^{-B_0}
\]
for any fixed Route111 BV exponent `B_0`. In a layer `g=(d,q)`, the new deletion reaches
\[
d\le g\sqrt{N/q}\,(\log(N/q))^{-B}.
\tag{6.2}
\]
There is a genuinely above-Route111 interval precisely when
\[
\boxed{
\frac{g}{\sqrt q}
>
\frac{(\log X_q)^B}{L^{B_0}}.
}
\tag{6.3}
\]
Because every live derivative `q>R` and
\[
\sqrt R=\exp(\tfrac12(\log\log(3N))^3)
\gg L^C
\]
for every fixed `C`, the logarithmic BV losses do **not** kill the gcd-heavy geometry. In the extremal possible layer `g=q`, (6.3) holds for every fixed `B,B_0` once `N` is large, and (6.2) reaches
\[
\boxed{d\le\sqrt{Nq}\,(\log(N/q))^{-B}.}
\tag{6.4}
\]

Hostile caveat: `g|N` is necessary for any solutions. Thus the `g=q` example is populated only when the fixed adversarial `N` is divisible by that live `q`; it is **not** a claim that every even `N` possesses such a layer. The certified statement is a conditional geometric deletion of whatever gcd-heavy layers occur. This caveat does not affect the validity of (6.1).

There are genuinely live squarefree `q>R` in the selector support as an abstract `q` family (for instance squarefree `q=2p>R` with `R/2<p<=R` gives `c_R(q)=-1`), so the support itself is not formally empty. But whether such a `q` also divides a particular adversarial `N` is target-dependent.

## 7. Route126 atom / localization audit

The proof above does take absolute values after fixing `q` and therefore does not exploit cancellation between different derivative `q` cells. This is nevertheless legal for the claimed Type-I deletion because:

1. the derivative coefficient of `q=1` is exactly `c_R(1)log1=0`;
2. `c_R(q)=0` for every `2<=q<=R`;
3. the proof never localizes `k`; `log k` is handled globally as a monotone Abel weight;
4. no estimate of the original Route118 `q=1` face is inferred from this derivative calculation.

Hence this Type-I proof does **not** secretly reintroduce the Route126 `q=1/k=2` atom. A later theorem for the survivor that were uniform under ordinary `k` localization could of course face a fixed-`k` obstruction, but that is outside the present deletion lemma.

## 8. Independent preliminary verdict (written before G295 unblinding)

**CERTIFY, with one wording caveat.** The derivative actual-modulus Type-I deletion is mathematically valid after restoring every requested ledger item. The extra `log q` is absorbable in the Rankin and reciprocal coefficient budgets; nonprimitive residues are explicitly covered by Siebert–Wolke Corollary 1; the gcd split costs at most `tau(q)` and is disjoint; `X_q=N/q` is uniform because `q=N^{o(1)}`; Abel costs only one `L`; and the above-square-root gcd-heavy region survives every fixed `B_MV` logarithmic loss.

The caveat is semantic: the extreme `g=q` above-root slice requires `q|N`, so it need not be populated for every fixed adversarial target. The uniform theorem is the deletion condition (5.4)/(6.1), not a claim that every `N` gains actual terms above `sqrt N`.

Goldbach remains **OPEN**.

## 9. Post-unblinding comparison with G295

Only after Sections 0–8 and the checker had been written durably did I read `outputs/G295/RESULT.md` and `TRACE.md`.

The independent derivation agrees with G295 on the mathematics of the Type-I deletion:
- identical live q-support and exact absence of q=1;
- identical actual modulus `d/(d,q)` and all-residue use of Möbius-BV;
- identical `tau(q)` gcd-family loss;
- identical `X_q=N/q` scaling and Abel cost;
- identical survivor boundary and coprime-sector obstruction.

Two audit refinements should be retained by the parent:

1. **Primary-source provenance.** G295 labels Murty–Vatwani Proposition 3 as the primary external theorem. It is a secondary restatement explicitly citing Siebert–Wolke. G328 directly checked the actual primary source: Siebert–Wolke, *Math. Z.* 122 (1971), **Korollar 1, p.328**. The theorem content used by G295 is correct, but the provenance should cite Siebert–Wolke first.
2. **Population caveat on the `g=q` illustration.** G295's geometric example is correct, but solvability also forces `g|N`; hence `g=q` requires `q|N`. The above-root region survives every fixed `B_MV` logarithmic loss as a theorem region, but it need not contain terms for every fixed adversarial N.

G295's simpler high-q argument (`log q<=L` on `q<N`, then request spare powers in Route118's absolute tail) is also valid. G328's weighted Rankin calculation (2.3)–(2.7) independently confirms this rather than relying on that shortcut.

No mathematical contradiction with G295 was found. The certification stands with the two refinements above.

## 10. Exact checker

`outputs/G328/checker.py` was written and run before unblinding G295. It checks:
- low-q annihilation and live support implications for `c_R`;
- the exact `g=(d,q)` reduction and residue class for every solution in many small fixed targets;
- uniqueness/disjointness of the gcd partition;
- finite live squarefree derivative slopes.

Execution output:

`PASS: q-support, actual-modulus congruence, and gcd partition checks`.
