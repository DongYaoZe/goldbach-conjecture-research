# G242 RESULT — hostile audit of G238 / Route117 transformed Type-I elimination

**Status:** reductions (1) and (2) are valid; the weighted maximal Möbius–BV deletion in (3) is also valid after a fully legal `tau(q)` argument. However, Route117's final inference that the surviving transformed sector is *entirely a balanced square-root-scale Type-II core* is false. The surviving constraints are one-sided and still admit highly unbalanced large-`bd` / tiny-`m` slices. **Goldbach remains OPEN.**

Let
\[
L:=\log(3N),\qquad Q:=N^{1/2}L^{-B_0},
\]
and recall
\[
\mathcal R(N)=
\sum_{b\ge2}(\log b)
\sum_{Q<a<(N-R)/b}\mu(a)\mu(N-ba).
\tag{1}
\]

## 1. Exact reassembly and endpoint strips: VALID

Define
\[
F_Q(x):=\sum_{\substack{a\mid x\\a>Q}}\mu(a)\log(x/a).
\]
Then, coefficientwise,
\[
\boxed{\mathcal R(N)=\sum_{\substack{x+y=N\\y>R}}F_Q(x)\mu(y).}
\tag{2}
\]
Indeed `x=ab`, `a>Q`, and `y=N-ab>R` are exactly the original constraints; the `b=1` term vanishes because `log 1=0`.

Also
\[
|F_Q(x)|\le \sum_{d\mid x}\log d=\frac12\tau(x)\log x.
\tag{3}
\]
For `X_0=Y_0=N/L^C`, the standard divisor first moment gives
\[
\sum_{x\le X_0}|F_Q(x)|\ll X_0L^2,
\tag{4}
\]
and the divisor summatory formula on the interval `(N-Y_0,N]` gives
\[
\sum_{N-Y_0<x<N}|F_Q(x)|
\ll Y_0L^2+N^{1/2}L.
\tag{5}
\]
Hence, for every fixed `A>0`, `C=A+4` is more than sufficient:
\[
\boxed{
\mathcal R(N)=
\sum_{\substack{x+y=N\\x,y>N/L^{A+4}}}
F_Q(x)\mu(y)+O_A(NL^{-A}).}
\tag{6}
\]
For sufficiently large `N`, `N/L^{A+4}>R`, so the old `y>R` condition is automatic in the central sum. Equivalently one may impose
\[
N/L^{A+4}<ab<N-N/L^{A+4}
\tag{7}
\]
at arbitrary logarithmic cost.

## 2. Square-divisor/Liouville expansion: VALID, including the tail under all inherited constraints

The identity
\[
\boxed{\mu(n)=\sum_{d^2\mid n}\mu(d)\lambda(n/d^2)}
\tag{8}
\]
is exact prime-power by prime-power. Substituting into the first Möbius factor gives
\[
\mathcal R(N)=
\sum_{d\ge1}\mu(d)
\sum_{b\ge2}(\log b)
\sum_{\substack{m\ge1\\d^2m>Q\\bd^2m<N-R}}
\lambda(m)\mu(N-bd^2m).
\tag{9}
\]
If the central restriction (7) has already been imposed, it merely adds further restrictions and can only decrease the following absolute tail bound.

For `d>D`, discard every lower/product restriction except positivity. Then
\[
\begin{aligned}
|T_{d>D}|
&\le \sum_{d>D}\sum_{b\le N/d^2}(\log b)
\Big\lfloor\frac{N}{bd^2}\Big\rfloor\\
&\ll N\sum_{d>D}\frac1{d^2}
\sum_{b\le N/d^2}\frac{\log b}{b}
\ll \frac{NL^2}{D}.
\end{aligned}
\tag{10}
\]
Thus `D=L^{A+3}` gives
\[
\boxed{T_{d>L^{A+3}}=O_A(NL^{-A-1}).}
\tag{11}
\]
So G238/Route117's reduction to `d<=polylog N` is legal. What remains is a mixed affine `lambda(m) mu(N-bd^2m)` problem; no current logarithmically averaged Chowla result deweights it to the required fixed-target Cesàro estimate.

## 3. Proper-divisor expansion and weighted maximal Möbius–BV: VALID

For `a>1`,
\[
\boxed{\mu(a)=-\sum_{\substack{dm=a\\m\ge2}}\mu(d)}
\tag{12}
\]
because `sum_{d|a} mu(d)=0`. Therefore
\[
\boxed{
\mathcal R(N)=
-\sum_{b\ge2}(\log b)
\sum_{d\ge1}\mu(d)
\sum_{\substack{m\ge2\\dm>Q\\bdm<N-R}}
\mu(N-bdm).}
\tag{13}
\]

Let
\[
E_N(q):=
\max_{r\bmod q}\max_{Y\le N}
\left|\sum_{\substack{n\le Y\\n\equiv r\pmod q}}\mu(n)\right|.
\tag{14}
\]
Murty–Vatwani Proposition 3 (quoting Siebert–Wolke) says: for every `K>0`, there is `B_MV(K)` such that
\[
\sum_{q\le N^{1/2}L^{-B_{MV}(K)}}E_N(q)
\ll_K NL^{-K}.
\tag{15}
\]
The maximum is over all residue classes and all endpoints.

### Exact interval after `dm>Q` and `bdm<N-R`

Fix `(b,d)` and put `q=bd`. Then
\[
M_0(d)=\max\{2,\lfloor Q/d\rfloor+1\},
\qquad
M_1(q)=\Big\lceil\frac{N-R}{q}\Big\rceil-1.
\tag{16}
\]
The inner sum is empty if `M_0>M_1`; otherwise, under `n=N-qm`, it is exactly a finite interval in the one residue class `n\equiv N (mod q)`. Consequently
\[
\left|\sum_{m=M_0}^{M_1}\mu(N-qm)\right|\le 2E_N(q).
\tag{17}
\]
If the central cutoff (7) is retained, it only replaces `M_0,M_1` by tighter interval endpoints; the same `2E_N(q)` bound remains valid.

Grouping by `q=bd` yields
\[
|T_{bd\le Q_*}|
\le 2L\sum_{q\le Q_*}\tau(q)E_N(q).
\tag{18}
\]
This is where Route117 needed a genuine weighted consequence, not the phrase “absorbed by spare powers.”

### Legal removal of the `tau(q)` weight

Use the standard moments
\[
\sum_{q\le X}\tau(q)^2\ll X\log^3(2X),
\qquad
\sum_{q\le X}\frac{\tau(q)^2}{q}\ll \log^4(2X).
\tag{19}
\]
(The first follows, for example, from `sum tau(n)^2 n^{-s}=zeta(s)^4/zeta(2s)` and the usual fourth-divisor bound; the second follows by partial summation.)

Fix the desired final `A`. Choose
\[
J=A+6,\qquad K=2A+8,
\qquad Q_*:=N^{1/2}L^{-B_{MV}(K)}.
\tag{20}
\]
Split moduli according to `tau(q)<=L^J` or `>L^J`.

For the low-divisor part, (15) gives
\[
2L\sum_{\substack{q\le Q_*\\\tau(q)\le L^J}}	au(q)E_N(q)
\ll N L^{1+J-K}
=NL^{-A-1}.
\tag{21}
\]
For the high-divisor part, use the completely uniform trivial estimate
\[
E_N(q)\le N/q+1.
\tag{22}
\]
Since `tau(q)>L^J` implies `tau(q)<=tau(q)^2/L^J`, (19) gives
\[
\begin{aligned}
2L\sum_{\substack{q\le Q_*\\\tau(q)>L^J}}	au(q)E_N(q)
&\ll L^{1-J}
\left(N\sum_{q\le Q_*}\frac{\tau(q)^2}{q}
+\sum_{q\le Q_*}\tau(q)^2\right)\\
&\ll NL^{5-J}+Q_*L^{4-J}\\
&\ll NL^{-A-1}+Q_*L^{-A-2}.
\end{aligned}
\tag{23}
\]
This explicitly includes the `+1` in (22). The range near `q=1` causes no issue (in fact `q=1` has no factorization `q=bd` with `b>=2`), while the range near `Q_*` is covered uniformly by (22) and the second moments.

Therefore
\[
\boxed{T_{bd\le Q_*}=O_A(NL^{-A-1}).}
\tag{24}
\]
One spare logarithm is available, enough to absorb the project singular-series factor `\mathfrak S(N)\ll\log\log(3N)` if needed.

## 4. First failing claim: the survivor is NOT forced to be a balanced square-root Type-II core

After (24), the exact surviving transformed constraints are only
\[
\boxed{
\begin{gathered}
b\ge2,\quad d\ge1,\quad m\ge2,\\
dm>Q=N^{1/2}L^{-B_0},\\
q:=bd>Q_*=N^{1/2}L^{-B_{MV}(2A+8)},\\
qm=bdm<N-R.
\end{gathered}}
\tag{25}
\]
If endpoint centralization is also imposed, add
\[
\boxed{N/L^{A+4}<qm<N-N/L^{A+4}.}
\tag{26}
\]
The only square-root upper bound forced by `q>Q_*` is
\[
\boxed{m<(N-R)/q<N^{1/2}L^{B_{MV}(2A+8)}.}
\tag{27}
\]
There is **no** corresponding upper bound `q<=N^{1/2}polylog N`, and there is **no** lower bound `m>=N^{1/2}/polylog N`. In particular `m=2` is compatible with (25): then one merely requires `d>Q/2`, `bd>Q_*`, and `2bd<N-R`. Even after (26), one can have `m=2` and `q` of order `N` (for example the inequalities admit `b=2`, `m=2`, `d` of order `N`, chosen so that `qm` lies in a fixed central proportion of `N`). Thus the post-BV region still contains large-modulus/tiny-quotient slices.

Accordingly, the first false step is **not** the exact expansion (13) and **not** the weighted BV deletion (24). It is the inference made immediately afterward in G238/Route117 that (roughly) “`bd>sqrt(N)/polylog` and `m<sqrt(N)polylog`” means *all that survives is a balanced square-root-scale Type-II core*.

What is actually proved is a **one-sided transformed Type-I elimination**. The unresolved remainder still includes highly unbalanced sectors and, on those sectors, the remaining coefficient `mu(d)` keeps the problem at a genuine two-sign affine-correlation level.

## 5. Strongest corrected parent theorem

For every fixed `A>0`, let
\[
C=A+4,\qquad D=L^{A+3},\qquad
B_*(A):=B_{MV}(2A+8).
\tag{28}
\]
Then the following statements are all rigorous:

1. both additive endpoint strips can be deleted with error `O_A(NL^{-A})`;
2. in the square-divisor/Liouville expansion, `d>D` contributes `O_A(NL^{-A-1})`;
3. in the proper-divisor expansion,
\[
\boxed{
\mathcal R(N)=
-\!\!\sum_{\substack{b\ge2,d\ge1,m\ge2\\
dm>Q,\ bd> N^{1/2}L^{-B_*(A)}\\
bdm<N-R}}
(\log b)\mu(d)\mu(N-bdm)
+O_A(NL^{-A-1}),}
\tag{29}
\]
and the same statement remains true after intersecting the sum with the central condition (26), with the endpoint-removal error added.

Equation (29), not “balanced Type-II only,” is the strongest certified transformed-sector conclusion supplied by current maximal Möbius–BV.

## Verdict

- exact reassembly: **CERTIFIED**;
- arbitrary-log endpoint removal: **CERTIFIED**;
- `mu=sum mu*lambda` square-divisor identity: **CERTIFIED**;
- `d>polylog` tail: **CERTIFIED**;
- proper-divisor expansion of `mu(a)`: **CERTIFIED**;
- full `tau(q)`-weighted maximal Möbius–BV deletion for `bd<=sqrt(N)/log^{B_*}N`: **CERTIFIED**, with explicit choices `J=A+6`, `K=2A+8` and `B_*(A)=B_MV(2A+8)`;
- claim that a genuinely balanced square-root Type-II core is *all* that remains: **REFUTED**;
- Goldbach conjecture: **OPEN**.
