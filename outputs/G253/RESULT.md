# G253 RESULT — hostile audit of Route121 q=1 isolation and Route111/117 unification

Date: 2026-08-30  
Durable child: `goldbach-g253-260830`  
Logical session: `s_81471a63a1696e06ed00035c`

## Verdict

**PASS WITH PRECISE CAVEATS. No counterexample was found to Route121's coefficientwise selector projection or to the claim that the Route118 `q=1` hard slice is the Route111 affine two-Möbius core after aligning the Bombieri–Vinogradov cutoff and removing the tiny `y<=R` endpoint. Goldbach remains OPEN.**

The strongest safe conclusion is not a termwise merger of Routes117 and 118. It is a **hybrid scalar decomposition**: one may replace the `q=1` component of the Route118 residual by the exactly equivalent Route111 residual (up to an arbitrary-log-small endpoint), and then by Route117's legal proper-divisor transform plus its separately proved transformed Type-I error, while leaving the `q>R` Route118 correction band in its own coordinates. No estimate from the two transformed coordinate systems may be intersected termwise without a new proof.

Let
\[
L:=\log(3N),\qquad R:=\exp((\log\log(3N))^3),
\]
\[
\nu_R(y)=\mu(y)1_{s_R(y)\le R},\qquad
s_R(y)=\prod_{p\mid y,\ p\le R}p,
\]
and
\[
c_R(q)=1_{P^+(q)\le R}\sum_{\substack{s\mid q\\s\le R}}\mu(s),
\qquad \nu_R=c_R*\mu.
\]

## 1. The selector support implication is exact, including repeated-prime q

Route118 proves
\[
c_R(q)\ne0,\ q>1
\quad\Longrightarrow\quad
P^+(q)\le R,\qquad \operatorname{rad}(q)>R.
\tag{1}
\]
If in addition `q|y`, then every prime divisor of `q` is `<=R` and divides `y`, hence
\[
\boxed{\operatorname{rad}(q)\mid s_R(y).}
\tag{2}
\]
Therefore
\[
\boxed{c_R(q)\ne0,\ q>1,\ q\mid y\Longrightarrow s_R(y)>R.}
\tag{3}
\]

Repeated prime powers do not create an exception: only the radical is used in (2). For example, with toy `R=5`, `q=12=2^2\cdot3` has `c_R(12)=-1`, `rad(q)=6>5`, and every multiple `y` of `12` has `s_R(y)>=6>5`. An independent finite checker found no failure for several toy cutoffs and thousands of repeated-prime examples; this is corroboration only, while (1)–(3) are the proof.

Consequently, on every selector-retained additive share `y` with `s_R(y)<=R`, no nonzero `q>1` correction can occur. Coefficientwise,
\[
\boxed{
\sum_{q\mid y}c_R(q)\mu(y/q)=\mu(y)
\qquad(s_R(y)\le R).
}
\tag{4}
\]
For selector-excluded shares `s_R(y)>R`, the full undeleted correction band instead satisfies
\[
\boxed{
\mu(y)+\sum_{q\mid y,\ q>R}c_R(q)\mu(y/q)=0.
}
\tag{5}
\]
Thus Route121's same-share isolation statement is exact.

## 2. The `y<=R` endpoint omitted by Route111 is genuinely negligible

The Route118 `q=1` hard slice after its Type-I deletion has the form
\[
U_1(D):=
\sum_{dk+y=N\atop d>D}\mu(d)\mu(y)\log k,
\tag{6}
\]
where `D=sqrt(N)L^{-B}` after choosing a common Möbius-BV exponent as explained below.

Route111's residual with the same cutoff is
\[
\mathcal R_{111}(N;D):=
\sum_{dk+y=N\atop y>R,\ d>D}\mu(d)\mu(y)\log k.
\tag{7}
\]
The difference is exactly
\[
E_{\le R}:=
\sum_{1\le y\le R}\mu(y)
\sum_{dk=N-y\atop d>D}\mu(d)\log k.
\tag{8}
\]
For each `n=N-y`,
\[
\left|\sum_{dk=n}\mu(d)\log k\right|
\le \tau(n)L\le 2\sqrt N\,L.
\]
Hence
\[
|E_{\le R}|\le 2R\sqrt N\,L.
\tag{9}
\]
Since `R=exp((loglog(3N))^3)=N^{o(1)}`, for every fixed `A>0`,
\[
\boxed{E_{\le R}=O_A(NL^{-A}).}
\tag{10}
\]
No unproved cancellation is used. In particular, the phrase “harmless `y<=R` endpoint” in Route121 is justified.

## 3. Route111 and Route118 use the same q=1 core only after cutoff alignment

The archived routes use Bombieri–Vinogradov exponents chosen for different bookkeeping losses. They must not be declared literally identical with their original symbols `B` left unrelated.

The repair is simple and exact. Murty–Vatwani Proposition 3 (Siebert–Wolke) states that for every fixed saving exponent `K` there is a fixed `B=B(K)` such that
\[
\sum_{a\le X^{1/2}(\log X)^{-B}}
\max_{r\bmod a}\max_{Y\le X}
\left|\sum_{n\le Y\atop n\equiv r(a)}\mu(n)\right|
\ll_K X(\log X)^{-K}.
\tag{11}
\]
The primary cached PDF was independently checked; the maxima are over **all residue classes** and **all endpoints**.

Choose one `K=K(A)` strong enough for the larger of the Route111 and Route118 loss ledgers, set one common
\[
\boxed{D:=N^{1/2}L^{-B(K)}.}
\tag{12}
\]
Then:

- Route111's direct high-divisor collar proof is valid with this `D`;
- Route118 at `q=1` has `X_1=N` and the actual modulus `d/(d,1)=d`, so its Type-I boundary is exactly the same `D`.

With this coordinated choice,
\[
\boxed{U_1(D)=\mathcal R_{111}(N;D)+O_A(NL^{-A}).}
\tag{13}
\]

If one insists on comparing two already-written formulas with different admissible cutoffs `D_1,D_2`, their difference is a square-root collar between the two thresholds; it is not zero termwise. It is again controlled by a suitable maximal Möbius-BV application after requesting enough spare logarithms. Thus the correct statement is “canonically alignable up to controlled collar error,” not “the archived cutoffs are literally equal.”

The harmless difference between conventions `log N` and `log(3N)` should be treated the same way: choose one convention before applying the theorem rather than identifying two numerical thresholds after the fact.

## 4. Exact effect of Route118 Type-I deletion: aggregate, not coefficientwise

Before deletion, for fixed `(d,k)` and `y=N-dk`, the q-sum is exactly
\[
\sum_{q\mid y}c_R(q)\mu(y/q)=\nu_R(y).
\tag{14}
\]
After Route118 deletes
\[
\frac d{(d,q)}\le
D_q:=\frac{(N/q)^{1/2}}{(\log(N/q))^B},
\tag{15}
\]
the survivor indicator depends on `q`, so (5) is no longer an exact identity **inside the survivor on an excluded share**.

Globally, however, write `S_q=S_q^{I}+S_q^{II}`. With the high-q cutoff `Q_A`, Route118 proves
\[
\sum_{q\le Q_A}c_R(q)S_q^{I}=O_A(NL^{-A}),
\qquad
\sum_{q>Q_A}c_R(q)S_q=O_A(NL^{-A}).
\tag{16}
\]
Therefore
\[
\boxed{
(\Lambda\oplus\nu_R)(N)
=
\sum_{q\le Q_A}c_R(q)S_q^{II}(N)
+O_A(NL^{-A}).
}
\tag{17}
\]
In this precise **aggregate** sense, the deletion mismatch is entirely contained in the already-controlled Type-I and high-q errors.

Caveat: (16) does **not** imply that the mismatch is small on each additive share, each `d/k` box, or under an arbitrary new localizer. Such localized error estimates would require a separate proof. Route121 is safe only when “contained in the error” is read globally at the original summed theorem scale.

On retained shares `s_R(y)<=R`, no such caveat is needed: (3) says there is no `q>R` correction term at all, with or without any survivor indicator.

## 5. Same-share isolation does not forbid global cross-share cancellation

Equation (3) proves only that `q>R` cannot cancel `q=1` **at the same retained share**. It does not imply
\[
T_1(N)\quad\text{and}\quad T_{>R}(N)
\]
cannot cancel after summing different shares.

Indeed the correction terms live on selector-excluded shares, while the q=1 slice contains both retained and excluded shares. Their final scalar totals can cancel numerically across different `(d,k,y)` without violating any support statement. No sign, orthogonality, or positivity principle in Routes111/117/118/121 rules this out.

Thus the following stronger assertion would be illicit:

> “Because `q>R` is absent on retained shares, the global `q>R` total cannot neutralize the global `q=1` total.”

Route121 itself correctly avoids that assertion. G253 confirms that this caveat is essential.

## 6. Route117 and Route118 cannot be intersected termwise after their different transformations

After common-cutoff identification, the q=1 Route111 core is
\[
\mathcal R_{111}(N;D)
=\sum_{dk+y=N\atop y>R,\ d>D}\mu(d)\mu(y)\log k.
\tag{18}
\]
Route117 now applies the proper-divisor identity, valid because `d>1`,
\[
\mu(d)=-\sum_{et=d,\ t\ge2}\mu(e),
\tag{19}
\]
obtaining the exact transformed scalar
\[
\boxed{
\mathcal R_{111}(N;D)
=-\sum_{\substack{k\ge2,e\ge1,t\ge2\\
et>D,\ ket<N-R}}
(\log k)\mu(e)\mu(N-ket).
}
\tag{20}
\]
Route117 then proves, with another admissible cutoff
\[
D_*:=N^{1/2}L^{-B_*(A)},
\]
that the transformed part `ke<=D_*` is arbitrary-log negligible. Hence
\[
\boxed{
\mathcal R_{111}(N;D)
=-\!\!\sum_{\substack{k\ge2,e\ge1,t\ge2\\
et>D,\ ke>D_*,\ ket<N-R}}
(\log k)\mu(e)\mu(N-ket)
+O_A(NL^{-A}).
}
\tag{21}
\]
(Using Route117/G242's stronger spare-log estimate if desired.)

This is **not** a termwise subset of the Route118 survivor. One original `d` term is replaced by a signed sum over factorizations `d=et`; Route117's progression modulus is `ke`, whereas Route118 for general q uses the actual modulus `d/(d,q)`. The maps are many-to-one and the two survivor indicators live on different coordinates.

Therefore one may substitute the scalar identity (21) for the scalar q=1 component, but one may not write a single termwise region satisfying both Route117's `ke>D_*` and Route118's `d/(d,q)>D_q` and claim it is the intersection of two proved estimates. That would be an unsupported transformation.

## 7. Strongest exact unification lemma

A parent-safe formulation is the following.

> **Hybrid q=1/selector unification lemma.** Fix `A>0`. Choose one common all-residue maximal Möbius-BV exponent `B=B(A)` strong enough for both the direct Route111 collar and the Route118 selector Type-I loss ledger, and put
> \[
> D=N^{1/2}L^{-B},\qquad
> D_q=(N/q)^{1/2}(\log(N/q))^{-B}.
> \]
> Choose Route118's subpower cutoff
> \[
> Q_A=\exp(O_A((\log\log N)^4)).
> \]
> Then
> \[
> \begin{aligned}
> (\Lambda\oplus\nu_R)(N)
> &=\mathcal R_{111}(N;D)\\
> &\quad+
> \sum_{\substack{R<q\le Q_A\\P^+(q)\le R\\\operatorname{rad}(q)>R}}
> c_R(q)
> \sum_{\substack{dk+qm=N\\d/(d,q)>D_q}}
> \mu(d)\mu(m)\log k\\
> &\quad+O_A(NL^{-A}),
> \end{aligned}
> \tag{22}
> \]
> where
> \[
> \mathcal R_{111}(N;D)
> =\sum_{dk+y=N\atop y>R,\ d>D}\mu(d)\mu(y)\log k.
> \]
> Moreover Route117 may be substituted into the first scalar term only, yielding
> \[
> \begin{aligned}
> (\Lambda\oplus\nu_R)(N)
> &=-\!\!\sum_{\substack{k\ge2,e\ge1,t\ge2\\
et>D,\ ke>D_*,\ ket<N-R}}
> (\log k)\mu(e)\mu(N-ket)\\
> &\quad+
> \sum_{\substack{R<q\le Q_A\\P^+(q)\le R\\\operatorname{rad}(q)>R}}
> c_R(q)
> \sum_{\substack{dk+qm=N\\d/(d,q)>D_q}}
> \mu(d)\mu(m)\log k\\
> &\quad+O_A(NL^{-A}).
> \end{aligned}
> \tag{23}
> \]
> The error absorbs the Route118 Type-I aggregate, its high-q tail, the `y<=R` q=1 endpoint, and Route117's transformed Type-I deletion.

Formula (23) is the strongest unification justified by the audited inputs. It keeps the two theorem-facing coordinates separate while proving that they surround the same q=1 scalar obstruction.

## 8. Classification

| challenged statement | G253 verdict |
|---|---|
| `c_R(q)!=0, q>1, q|y => s_R(y)>R` | **VALID**, repeated-prime q included via `rad(q)|s_R(y)` |
| q>R absent on selector-retained share | **VALID / exact** |
| undeleted q>R band cancels q=1 on selector-excluded share | **VALID / exact** |
| `y<=R` omission between Route118 q=1 and Route111 | **ARBITRARY-LOG NEGLIGIBLE**, by the absolute divisor bound (9) |
| archived Route111 and Route118 BV cutoffs literally identical | **NO**; align one common exponent or pay a controlled collar error |
| q=1 Route118 hard slice equals Route111 residual after alignment | **YES**, up to `y<=R` arbitrary-log error |
| Type-I deletion mismatch lies in controlled errors | **YES GLOBALLY / AGGREGATELY**; not coefficientwise or under arbitrary new localization |
| q>R cannot cancel q=1 globally across different shares | **NO SUCH CONCLUSION**; global scalar cancellation remains logically possible |
| Route117 and Route118 survivor estimates can be intersected termwise | **NO**; different exact transformations and moduli |
| Route117 can replace the Route118 q=1 scalar component | **YES**, by exact reassembly plus its separately proved error |
| final hybrid aggregate is known `o(N/L)` | **NO / OPEN** |
| Goldbach conjecture | **OPEN** |

## Bottom line

Route121's core structural message survives hostile audit. The selector correction band is an exact exclusion projector: on retained shares it is absent, and on excluded shares it cancels the undeleted q=1 coefficient. The isolated q=1 post-BV component is genuinely the Route111 affine two-Möbius core once a common Möbius-BV cutoff is chosen; the only extra Route118 q=1 terms have `y<=R` and are absolutely negligible to arbitrary logarithmic order.

The safe unification stops there. Route117 is a second coordinate transform of that q=1 scalar core, not a termwise refinement of Route118's full q-aggregate. Its deletion condition cannot be intersected mechanically with Route118's q-dependent actual-modulus condition. And the support separation is local to additive shares: it does not rule out global cancellation between totals supported on different shares. The remaining fixed signed aggregate is still open, so Goldbach remains OPEN.
