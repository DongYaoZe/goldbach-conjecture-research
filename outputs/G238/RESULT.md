# G238 RESULT — Route111 affine two-Möbius residual

**Status:** completed research child; certified reductions obtained, but no unconditional closure of the residual. **Goldbach remains OPEN.**

Let

\[
L:=\log(3N),\qquad
Q:=Q_{\rm BV}=N^{1/2}L^{-B_0},
\]

and consider the Route111 remainder

\[
\mathcal R(N)=
\sum_{2\le b\le N^{1/2}L^{B_0}}(\log b)
\sum_{Q<a<(N-R)/b}\mu(a)\mu(N-ba).
\tag{1}
\]

The task was to test whether current Chowla/Elliott, multiplicative-function, Möbius-AP, or dispersion results actually control (1) for **every fixed target `N`**, with **unweighted `a` averaging** and **growing slope `b`**. They do not. However, three exact transformations give useful new information about where the true obstruction lies.

## 1. Certified result I: exact convolution reassembly and arbitrary-log endpoint removal

Define

\[
F_Q(x):=\sum_{\substack{a\mid x\\a>Q}}
\mu(a)\log(x/a).
\tag{2}
\]

Because `a>Q` and `x=ab<N` imply `b<N/Q=N^{1/2}L^{B_0}`, while `b=1` contributes `log 1=0`, (1) is exactly

\[
\boxed{
\mathcal R(N)=
\sum_{\substack{x+y=N\\y>R}}F_Q(x)\mu(y).
}
\tag{3}
\]

Moreover

\[
|F_Q(x)|\le \sum_{d\mid x}\log d
=\frac12\tau(x)\log x.
\tag{4}
\]

Using

\[
\sum_{n\le X}\tau(n)=X\log X+(2\gamma-1)X+O(X^{1/2}),
\]

one obtains, for `X_0=Y_0=N/L^C`,

\[
\sum_{x\le X_0}|F_Q(x)|\ll X_0L^2,
\tag{5}
\]

and

\[
\sum_{N-Y_0<x<N}|F_Q(x)|
\ll Y_0L^2+N^{1/2}L.
\tag{6}
\]

Therefore, for every fixed `A>0`, choosing `C=C(A)>=A+4`,

\[
\boxed{
\mathcal R(N)=
\sum_{\substack{x+y=N\\x,y>N/L^{C(A)}}}
F_Q(x)\mu(y)
+O_A(NL^{-A}).
}
\tag{7}
\]

For large `N`, the condition `y>N/L^C` already implies `y>R`. Thus one may impose in the original variables

\[
\boxed{N/L^C<ab<N-N/L^C}
\tag{8}
\]

at arbitrary fixed logarithmic cost. This is a genuine nontrivial subrange reduction: the surviving problem may be assumed to have both additive sides of size at least `N/polylog N`.

## 2. Certified result II: a legal one-Möbius expansion reduces to a mixed affine Elliott correlation with only polylogarithmic square parameter

Use the exact identity

\[
\boxed{
\mu(n)=\sum_{d^2\mid n}\mu(d)\lambda(n/d^2).
}
\tag{9}
\]

Substituting (9) into the first Möbius factor of (1) gives

\[
\mathcal R(N)=
\sum_{d\ge1}\mu(d)
\sum_{b\ge2}(\log b)
\sum_{\substack{m\ge1\\d^2m>Q\\bd^2m<N-R}}
\lambda(m)\mu(N-bd^2m).
\tag{10}
\]

The tail `d>D` is absolutely bounded by

\[
\begin{aligned}
|T_{d>D}|
&\le
\sum_{d>D}\sum_{b\le N/d^2}(\log b)\frac{N}{bd^2}\\
&\ll NL^2\sum_{d>D}d^{-2}
\ll NL^2/D.
\end{aligned}
\tag{11}
\]

Hence, for every fixed `A`, taking `D=L^{A+3}`,

\[
\boxed{
\mathcal R(N)=
\sum_{d\le L^{A+3}}\mu(d)
\sum_{b\ge2}(\log b)
\sum_m\lambda(m)\mu(N-bd^2m)
+O_A(NL^{-A}),
}
\tag{12}
\]

with the inherited inequalities on `m`.

Thus a clean missing theorem would be an **unweighted affine Elliott estimate** for

\[
\sum_m\lambda(m)\mu(N-cm),
\qquad c=bd^2,\quad d\le L^{O_A(1)},
\tag{13}
\]

uniform for a fixed intercept `N` and a growing coefficient `c`. The `d=1` term already contains `sum_m lambda(m)mu(N-bm)`, so fixed-shift logarithmic Chowla results do not close the problem.

## 3. Certified result III: after a second legal expansion, every small product modulus `bd` is negligible by maximal Möbius BV

For `a>1`,

\[
\boxed{
\mu(a)=-\sum_{\substack{dm=a\\m\ge2}}\mu(d).
}
\tag{14}
\]

Therefore

\[
\mathcal R(N)=
-\sum_{b\ge2}(\log b)
\sum_{d\ge1}\mu(d)
\sum_{\substack{m\ge2\\dm>Q\\bdm<N-R}}
\mu(N-bdm).
\tag{15}
\]

Murty–Vatwani Proposition 3, quoting Siebert–Wolke, supplies the maximal Möbius Bombieri–Vinogradov estimate: for every `K>0` there is `B(K)` such that

\[
\sum_{q\le N^{1/2}L^{-B(K)}}
\max_{r\bmod q}\max_{Y\le N}
\left|\sum_{n\le Y\atop n\equiv r(q)}\mu(n)\right|
\ll_K NL^{-K}.
\tag{16}
\]

Set

\[
Q_*:=N^{1/2}L^{-B_*(A)}
\]

with enough spare logarithmic strength in (16). For fixed `b,d`, the inner `m`-sum in (15) is an interval of the progression

\[
n\equiv N\pmod{bd}.
\]

Writing `E(q)` for the maximal progression sum in (16), the part of (15) with `bd<=Q_*` satisfies

\[
|T_{bd\le Q_*}|
\le 2L\sum_{q\le Q_*}\tau(q)E(q).
\tag{17}
\]

The divisor weight can be absorbed with spare logarithms: split at `tau(q)<=L^J`; on the complement use `E(q)<=N/q+1` together with

\[
\sum_{q\le X}\tau(q)^2\ll X(\log X)^3,
\qquad
\sum_{q\le X}\frac{\tau(q)^2}{q}\ll(\log X)^4.
\tag{18}
\]

Choosing `J` and the exponent requested from (16) sufficiently large in terms of `A` gives

\[
\boxed{T_{bd\le Q_*}=O_A(NL^{-A}).}
\tag{19}
\]

This statement concerns a subsum of the **exact transformed expansion** (15), not a literal subset of the original `(a,b)` pairs.

Every remaining transformed term therefore has

\[
\boxed{bd>N^{1/2}L^{-B_*(A)}}
\tag{20}
\]

and consequently

\[
\boxed{m<N/(bd)\le N^{1/2}L^{B_*(A)}}.
\tag{21}
\]

So the residual is forced into a balanced square-root-scale **Type-II affine two-sign problem** after all currently available one-Möbius progression cancellation is exhausted. This is a sharper barrier statement than “Route111 stops beyond the BV collar.”

## 4. Why the current main theorem families do not bridge the remaining gap

### Averaged Chowla

Matomäki–Radziwiłł–Tao (arXiv:1503.05121) prove ordinary Chowla after averaging additive shifts. The G238 average is instead over the **coefficient** `b` in the form `N-ba`, with the intercept `N` fixed. The theorem does not provide the required uniformity in this geometry.

### Tao–Teräväinen almost-all-scale Chowla

Tao–Teräväinen (arXiv:1809.02518) obtain ordinary two-point Chowla outside an exceptional set of scales of zero logarithmic density. G238 requires every fixed Goldbach target `N`, so that exceptional set cannot be discarded; the coefficients here also grow with `N`.

### Logarithmically averaged Chowla, including the newest growing-shift result

Guo (arXiv:2608.23500, submitted 2026-08-24) proves a power-log estimate for

\[
\sum_{n\le x}\frac{\lambda(n)\lambda(n+h)}n
\]

uniformly only for `h<= (log x)^kappa`, `kappa<1/700`, and explicitly notes that this does **not** prove ordinary Cesàro two-point Chowla. A logarithmically weighted estimate cannot be reversed by partial summation into the required unweighted bound without substantially stronger uniform endpoint information. The G238 coefficient also reaches `N^{1/2}polylog N`, not a polylogarithmic additive shift.

### KMT arithmetic-progression variance

Klurman–Mangerel–Teräväinen (arXiv:1909.12280; PLMS 127 (2023)) give strong variance results for multiplicative functions in AP for almost all moduli up to very large ranges. But their main quantity averages over **all residue classes**. G238 selects the specific class `N mod q` for each modulus. Extracting one residue by square-rooting their variance gives a bound of size roughly `x/sqrt(q)`, which is too weak near `q~sqrt x`; their maximal-residue theorem has extra smooth-support restrictions and remains below the square-root range. Thus this does not extend (16) into the required post-square-root region.

### Fouvry–Radziwiłł / Wright dispersion

Fouvry–Radziwiłł's unbalanced-convolution theorem and Wright's 2026 refinement control outer-modulus averages of AP discrepancies for a convolution `alpha*beta`, with a Siegel–Walfisz input on one sequence. In (1), changing variables to expose such a progression leaves an additional Möbius sign depending on the same quotient or reflected variable. The resulting object is no longer their AP discrepancy. Their machinery is a plausible model for a future dispersion proof, but the existing theorem is not a closure lemma here.

### Almost-all-interval higher uniformity

Matomäki–Radziwiłł–Shao–Tao–Teräväinen (arXiv:2411.05770v2) give very strong nilsequence/Gowers-uniformity estimates on almost all short intervals. The second coefficient `mu(N-ba)` is not a fixed-complexity nilsequence, and the target `N` fixes the location rather than permitting an almost-all-location exception.

## 5. Dispersion / large-sieve barrier in exact algebraic form

On a dyadic rectangle `a~A`, `b~B`, let

\[
C_b:=\sum_{a\sim A}\mu(a)\mu(N-ba)
\]

with the central cutoffs from (7). Then

\[
\sum_{b\sim B}|C_b|^2
=
\sum_{a_1,a_2\sim A}\mu(a_1)\mu(a_2)
\sum_{b\sim B}
\mu(N-ba_1)\mu(N-ba_2).
\tag{22}
\]

The diagonal `a_1=a_2` has the expected size, but the off-diagonal is itself a two-Möbius correlation in two varying affine forms. Thus Cauchy/large sieve does not remove the difficult sign; it merely exposes the precise second-moment theorem that is missing.

The same obstruction appears under reciprocity. Writing `y=N-ab` gives `b|(N-y)` but introduces the quotient coefficient

\[
\mu((N-y)/b),
\]

which is not a fixed coefficient sequence in `y` to which standard AP dispersion can be applied.

## 6. A hard slice: even `b=2` is already pointwise affine Chowla

Any approach that estimates slopes separately must handle

\[
\sum_{Q<a<(N-R)/2}\mu(a)\mu(N-2a).
\tag{23}
\]

For the even Goldbach target `N=2M`,

\[
\mu(N-2a)
=-\mu(M-a)\mathbf1_{M-a\text{ odd}},
\tag{24}
\]

so (23) is a parity-restricted **pointwise additive two-Möbius convolution at the fixed target `M`**. No audited unconditional theorem supplies an arbitrary-log saving for every `M`. Hence a route that treats each `b` independently already encounters binary affine-Chowla difficulty at the first slope. A genuinely aggregate argument across slopes is the only conceivable way to avoid proving such slices individually.

## 7. Minimal new theorem interface

Two useful formulations isolate exactly what a future argument would need.

### 7.1 Minimal signed dyadic affine-Chowla aggregate

For each admissible dyadic `B`, let `I_b` be the corresponding central `a` interval. A bound

\[
\boxed{
\sum_{B<b\le2B}(\log b)
\sum_{a\in I_b}\mu(a)\mu(N-ba)
\ll N L^{-3}
}
\tag{25}
\]

uniformly in every fixed `N` and all

\[
2\le B\le N^{1/2}L^{B_0}
\]

would suffice: there are only `O(L)` dyadic `b` blocks, so (25) gives `o(N/L)`. This statement permits cancellation between slopes and is close to the weakest natural theorem matching the actual residual.

### 7.2 BDH-style affine Chowla second moment

A cleaner, stronger theorem would be

\[
\boxed{
\sum_{b\sim B}
\left|
\sum_{a\in I_b}\mu(a)\mu(N-ba)
\right|^2
\ll_\varepsilon N^\varepsilon AB.
}
\tag{26}
\]

Indeed, Cauchy gives on one dyadic rectangle

\[
\ll
L\sqrt B\,(N^\varepsilon AB)^{1/2}
=N^{\varepsilon/2}L B\sqrt A.
\]

Since `AB<<N` and `B<=N^{1/2}polylog N`, this is at most

\[
N^{3/4+\varepsilon}\operatorname{polylog}N,
\]

and summing all `O(L^2)` dyadic rectangles is still `o(N/L)`. Formula (22) shows why (26) is exactly an affine-Chowla/BDH input rather than an ordinary large-sieve consequence.

## 8. Bottom line

G238 yields a real narrowing of the Route111 obstruction:

1. the residual is exactly an additive convolution of `mu(N-x)` with the truncated coefficient `F_Q(x)`;
2. both endpoint strips `x<N/polylog N` and `N-x<N/polylog N` are negligible to **arbitrary logarithmic order**;
3. a legal square-divisor expansion reduces the first Möbius sign to `d<=polylog N` plus Liouville, with an arbitrary-log tail;
4. a different legal divisor expansion plus maximal Möbius BV kills the **entire transformed Type-I sector** `bd<=sqrt(N)/polylog N` to arbitrary logarithmic order;
5. the genuine remainder is therefore a balanced square-root-scale affine two-sign/Type-II problem;
6. current averaged Chowla, logarithmic Chowla, almost-all-scale Chowla, KMT AP variance, and FR/Wright dispersion theorems all miss at least one indispensable feature: fixed target, unweighted average, growing affine slope, selected residue, or the second multiplicative sign.

No unconditional current theorem identified in this audit proves

\[
\mathcal R(N)=o(N/L)
\]

for every fixed even `N`. The next mathematically meaningful target is (25), or more structurally the affine-Chowla second moment (26), after incorporating the exact centralization and Type-I elimination above.

## Primary sources independently checked

- M. Ram Murty, Akshaa Vatwani, *A remark on a conjecture of Chowla*; cached PDF SHA-256 `8C24673584E4BF71975467B39B33B48806A1DCE410510A262D4B81D102E6257E`.
- Kaisa Matomäki, Maksym Radziwiłł, Terence Tao, *An averaged form of Chowla's conjecture*, arXiv:1503.05121.
- Terence Tao, Joni Teräväinen, *The structure of logarithmically averaged correlations of multiplicative functions...*, arXiv:1708.02610.
- Terence Tao, Joni Teräväinen, *The structure of correlations ... at almost all scales...*, arXiv:1809.02518.
- Oleksiy Klurman, Alexander P. Mangerel, Joni Teräväinen, *Multiplicative functions in short arithmetic progressions*, arXiv:1909.12280; fetched source archive SHA-256 `FD7F866A7A9FEB16A2341FBB62B66E1272CAE6401A3B8AAD963CFECC026CC7B6`.
- Étienne Fouvry, Maksym Radziwiłł, *Level of distribution of unbalanced convolutions*; cached TeX SHA-256 `6206814742ED079D75742556D0A214F3E8DB97419AA813D4C0CB4E6ACB052CB7`.
- Thomas Wright, *Trilinear Kloosterman fractions I: partially fixed moduli and unbalanced convolutions*; cached 2026 TeX SHA-256 `C6A06C2815985F94BB9EAFDAC9CD02242ACED193CF3DD6FA7073BD679DB28D7F`.
- Kaisa Matomäki, Maksym Radziwiłł, Xuancheng Shao, Terence Tao, Joni Teräväinen, *Higher uniformity of arithmetic functions in short intervals II. Almost all intervals*, arXiv:2411.05770v2.
- Siddarth Menon, *Improved bounds for multiplicative functions in almost all short intervals*, arXiv:2607.15574.
- Jizhou Guo, *Quantitative Logarithmic Chowla Correlations Uniformly over Growing Shifts*, arXiv:2608.23500 (2026-08-24).

Full provenance, theorem-interface notes, derivations, and caveats are preserved in `outputs/G238/TRACE.md`.
