# G387 TRACE — two-residual / balanced-factor direct reciprocal attack

Date: 2026-08-30
Durable child: `goldbach-g387-260830`
Logical session: `s_4dc60565ec1317c385bf8ac6`
Owned write scope: `outputs/G387` only.

## 0. Protocol and source discipline

Read before substantive work:

- `00_RESEARCH_PROTOCOL.md`;
- `tasks/G387.md`;
- `synthesis/PARENT_ROUTE_125_log_lift_BC_central_offzero_candidate.md`;
- current H5 maps/routes 145, 147, 149, 150, 152;
- cited project source `outputs/G356/RESULT.md` for the exact balanced factorization being tested.

Primary source independently read from the cached PDF (not from a sibling conclusion):

Étienne Fouvry and Igor E. Shparlinski,
**On a ternary quadratic form over primes**, Acta Arithmetica 150.3 (2011), 285–314,
DOI `10.4064/aa150-3-5`.
Local primary PDF used: `outputs/G355/sources/fouvry_shparlinski_2011.pdf`.
SHA-256:
`dff49b00d5e506a73ecfeab2fd4ab3ccfdc8ed6f5774c939538ebfedae707cff`.

The exact Section-2 statements were extracted directly from printed pp.294–296. No unrelated sibling `RESULT.md` or `TRACE.md` was opened. No Lean/lake command, push, reset, clean, or shared-file write was used.

## 1. Exact primitive all-small target inherited from G356 / Route125

Route125's exact logarithmic lift is

\[
-\sum_{ab+mf=N}\mu(a)\kappa(m)\frac{\log b\log f}{\log(mf)}W,
\qquad \kappa=\mu*\mu.
\]

After the hostile-certified smooth separation, gcd extraction, and nonzero Poisson transform, the primitive root-scale phase is

\[
e_a(K\bar u),\qquad K=Nj,
\]

with

\[
A=N^\alpha,\qquad M=N^\beta,\qquad H\asymp AM/N.
\]

G356 proves that in the strict primitive all-small squarefree core one may choose canonically

\[
u=de,\qquad u^{1/3}\le d,e\le u^{2/3},\qquad(d,e)=1,
\]

and

\[
\kappa(u)=\kappa(d)\kappa(e).
\]

After dyadic separation write

\[
D=N^\delta,\qquad E=N^{\beta-\delta},\qquad DE\asymp M,
\]

with

\[
\beta/3\le\delta\le2\beta/3.
\]

The exact selector-coupled primitive block has the schematic form

\[
\boxed{
\mathcal T_\Xi
=\frac1H\sum_{j\asymp H}
\sum_{a\asymp A}\mu(a)
\sum_{d\asymp D}\kappa(d)
\sum_{e\asymp E}\kappa(e)\Xi(d,e)
W(a,d,e,j)
 e_a(K\bar d\bar e),
}
\tag{T1}
\]

where `Xi(d,e)` is the exact canonical one-pair-per-product selector. In the primitive numerator layer we also have `(K,a)=1`, and `(de,a)=1` from the Route125 phase gcd split. The zero mode is already closed by Route135/G323; G387 concerns only the live nonzero H5 exterior.

At the root

\[
\alpha=1/2,
\]

Route135's complete Bettin–Chandee frontier is

\[
\beta<10/19.
\]

The live all-small core is therefore tested for `beta>10/19` with fixed margin.

## 2. Exact Fouvry–Shparlinski Section-2 interface

### 2.1 Cayley energy — Lemmas 2.2 and 2.3, printed p.294

For `K<=q`, `J_K(q)` denotes the number of quadruples `1<=n_i<=K`, `(n_i,q)=1`, satisfying Cayley's reciprocal congruence

\[
\bar n_1+\bar n_2\equiv\bar n_3+\bar n_4\pmod q.
\]

Lemma 2.2 gives

\[
J_K(q)\ll (K^{7/2}q^{-1/2}+K^2)q^\varepsilon.
\tag{FS2.2}
\]

Lemma 2.3 gives the stronger modulus average

\[
\boxed{
\sum_{q\sim Q}J_K(q)
\ll (K^2Q+K^4)K^\varepsilon
}
\tag{FS2.3}
\]

for all `K,Q>=1`.

### 2.2 Double reciprocal sum — Lemma 2.4, printed p.295

The source defines

\[
S(a,q,\beta,L,M,(M_\ell))
=
\sum_{1\le\ell\le L\atop(\ell,q)=1}
\left|
\sum_{1\le m\le M_\ell\atop(m,q)=1}
\beta_m e_q(a\bar\ell\bar m)
\right|,
\tag{FS-S}
\]

where

- `(a,q)=1`;
- `1<=M_ell<=M` may depend on `ell`;
- the complex coefficient sequence `beta_m` depends on `m` **only**;
- `L,M<=q`.

Lemma 2.4 states

\[
\boxed{
S\ll \|\beta\|_\infty q^\varepsilon
\min\left\{
q^{1/8}L^{1/2}M^{1/2}J_L(q)^{1/8}J_M(q)^{1/8},
q^{1/4}L^{3/4}J_M(q)^{1/4},
q^{1/4}M^{3/4}J_L(q)^{1/4}
\right\}.
}
\tag{FS2.4}
\]

This coefficient geometry is the decisive G387 issue: all outer-variable dependence of the **inner support** must be through a terminal cutoff `M_ell`; the arithmetic coefficient inside is one-variable.

### 2.3 Corollary 2.5, printed p.295

Using Lemma 2.2, the source obtains in particular, when

\[
q^{1/3}\le L,M\le q,
\]

\[
\boxed{
S\ll \|\beta\|_\infty q^\varepsilon L^{15/16}M^{15/16}.
}
\tag{FS2.5a}
\]

### 2.4 Corollary 2.6, printed pp.295–296

Using the **third** branch of Lemma 2.4 and Lemma 2.3 plus Hölder,

\[
\boxed{
\sum_{q\sim Q}\max_{(a,q)=1}S(a,q,\beta,L,M,(M_\ell))
\ll
\|\beta\|_\infty Q^\varepsilon
\left(Q^{5/4}L^{1/2}M^{3/4}+QLM^{3/4}\right),
}
\tag{FS2.6}
\]

for `L,M<=Q`.

The source explicitly notes that using the full power of Lemma 2.4 gives further estimates. Repeating the same Hölder step with the **second** branch gives the symmetric derived estimate

\[
\boxed{
Q^{5/4}L^{3/4}M^{1/2}+QL^{3/4}M.
}
\tag{FS2.6'}
\]

This last display is **derived from the published Lemma 2.4 + Lemma 2.3**, not a separately numbered source corollary.

## 3. If the selector were FS-admissible, the published exponents are already strong enough

The key test is deliberately optimistic but exact:

> suppose the exact selector/weight in (T1), after the already-audited Route125 Mellin/tensor separations, is a sum of only `N^{rho+o(1)}` FS-admissible pieces in which the inner coefficient is one-variable and the outer dependence is through terminal cutoffs (or differences of two such cutoffs).

All remaining one-variable factors have `N^{o(1)}` sup norm because on squarefree support

\[
|\kappa(n)|=2^{\omega(n)}\le\tau(n)=n^{o(1)}.
\]

The outer `kappa(d)` sign may be lost only **after** fixing an FS-admissible piece: Lemma 2.4 already sums absolute values over the outer reciprocal variable. The inner `kappa(e)` is placed in the arbitrary `beta_e` slot. The orientation may be swapped.

The Poisson normalization is exact:

\[
P_0\asymp N/(AM),\qquad H\asymp AM/N,\qquad P_0H\asymp1.
\]

Equivalently, in the G356 normalized target (T1) there is a factor `1/H`; summing the `j` family and using the source bound uniformly in the numerator costs no power of `H`.

### 3.1 Fixed-q Corollary 2.5 route

In H5, `beta>alpha=1/2`, so every balanced factor satisfies

\[
D,E\ge M^{1/3}>A^{1/3}
\]

with fixed margin, while `D,E<A` in the relevant range. Therefore (FS2.5a) is legal on a hypothetical FS-admissible selector piece.

For fixed `a,j`,

\[
S\ll (DE)^{15/16}N^{o(1)}=M^{15/16}N^{o(1)}.
\]

Restoring `a~A` and the normalized `j` family gives

\[
\boxed{
\mathcal T_\Xi
\ll N^{\alpha+15\beta/16+\rho+o(1)}.
}
\tag{G387.1}
\]

At `alpha=1/2`, zero selector cost `rho=0` is power-saving exactly for

\[
\boxed{\beta<8/15.}
\tag{G387.2}
\]

Thus the older fixed-modulus Cayley bound alone would already cross the BC wall if the selector were compatible.

### 3.2 Corollary 2.6 modulus-average route

Put

\[
t=\min(\delta,\beta-\delta),
\qquad \beta/3\le t\le\beta/2.
\]

Orient the smaller balanced factor as source `L=N^t` and the larger as source `M=N^{\beta-t}`; use the symmetric orientation when needed.

From (FS2.6), the two exponents are

\[
E_{26,1}=\frac54\alpha+\frac34\beta-\frac14t,
\]

\[
E_{26,2}=\alpha+\frac34\beta+\frac14t.
\tag{G387.3}
\]

Over the **entire** G356 balanced envelope, the first is worst at `t=beta/3` and the second at `t=beta/2`. Hence

\[
\boxed{
E_{26}^{\rm full}(\alpha,\beta)
=
\max\left\{
\frac54\alpha+\frac23\beta,
\alpha+\frac78\beta
\right\}.
}
\tag{G387.4}
\]

At `alpha=1/2` and `beta<3/5`, the first branch dominates, so

\[
\boxed{
\mathcal T_\Xi
\ll N^{5/8+2\beta/3+\rho+o(1)}.
}
\tag{G387.5}
\]

With `rho=0`, this is power-saving for

\[
\boxed{\beta<9/16.}
\tag{G387.6}
\]

This is substantially beyond both the Route135 wall `10/19` and the current `13/24` component scale.

Exact zero-cost margins are

\[
\beta=10/19:\quad E_{26}=445/456,
\qquad 1-E_{26}=11/456,
\]

\[
\beta=8/15:\quad E_{26}=353/360,
\qquad 1-E_{26}=7/360,
\]

\[
\beta=13/24:\quad E_{26}=71/72,
\qquad 1-E_{26}=1/72.
\tag{G387.7}
\]

Therefore an exact selector decomposition of complexity `N^{rho+o(1)}` would still suffice provided

\[
\boxed{
\rho<3/8-2\beta/3
}
\tag{G387.8}
\]

in this root H5 range.

### 3.3 First Lemma-2.4 branch + both Cayley energies

For completeness, sum the first branch of Lemma 2.4 over `q~Q` and use Hölder with Lemma 2.3 on both `J_L,J_M`:

\[
\sum_{q\sim Q}S_q
\ll N^{o(1)}\left(
Q^{9/8}(LM)^{3/4}
+Q(L^{3/4}M+LM^{3/4})
+Q^{7/8}LM
\right).
\tag{G387.9}
\]

Over the full balanced envelope this gives

\[
\boxed{
E_{24}^{\rm full}(\alpha,\beta)
=
\max\left\{
\frac98\alpha+\frac34\beta,
\alpha+\frac{11}{12}\beta,
\frac78\alpha+\beta
\right\}.
}
\tag{G387.10}
\]

At `alpha=1/2`, the binding H5 term is

\[
1/2+11\beta/12,
\]

so this route reaches

\[
\boxed{\beta<6/11.}
\tag{G387.11}
\]

It is a genuine extension beyond `10/19`, but weaker than Corollary 2.6.

At the test points:

\[
10/19:\ E_{24}=56/57,
\quad
8/15:\ E_{24}=89/90,
\quad
13/24:\ E_{24}=287/288.
\]

### 3.4 Lemma 2.7 does not improve H5

The source's Lemma 2.7 gives, for fixed `q`,

\[
S\ll \|\beta\|_\infty q^\varepsilon
(LM^{1/2}+q^{1/4}L^{1/2}M).
\]

After summing moduli and optimizing over balanced ratios, the second term has root exponent at least

\[
5/8+5\beta/6,
\]

which is already `25/24` at `beta=1/2`. Thus this branch cannot enter H5.

## 4. The exact blocker: the G356 selector is not a source coefficient slot

The conditional gains above are **not** a proof for (T1). The source hypothesis is narrower than “any bounded two-variable selector”.

### 4.1 What the source allows

For each outer reciprocal variable `ell`, the source allows only

\[
1\le m\le M_\ell
\]

with a common one-variable sequence `beta_m`. Differences of two applications allow an interval with endpoints depending on `ell`. A polylogarithmic sum of such row-cutoff pieces would also be harmless.

### 4.2 What the exact canonical factorization supplies

G356's proof selects **one particular factorization** of each physical squarefree `u` by inspecting its complete prime anatomy:

- if a prime lies in `[u^{1/3},u^{1/2})`, choose one by a fixed rule;
- otherwise multiply prime factors in a fixed order until the product first reaches `u^{1/3}`.

The resulting predicate `Xi(d,e)` says not merely that `d,e` are balanced; it says that this is the **chosen** pair among the balanced divisor pairs of `de`. That is a joint arithmetic property of `(d,e)`. G356 proves no representation of this predicate by `N^{o(1)}` row cutoffs with a one-variable inner coefficient.

Consequently the literal substitution

\[
\beta_e=\kappa(e)\Xi(d,e)
\]

is illegal: the source `beta_e` may not depend on `d`.

### 4.3 Dropping the selector is not a positive domination

For squarefree all-small `u`, define its balanced divisor set

\[
\mathcal B(u)=\{d\mid u:\ u^{1/3}\le d\le u^{2/3}\},
\qquad r_B(u)=|\mathcal B(u)|.
\]

Since `u` is squarefree, every balanced split has `(d,u/d)=1` and

\[
\kappa(d)\kappa(u/d)=\kappa(u).
\]

Therefore one has the exact symmetrization

\[
\boxed{
\kappa(u)
=\frac1{r_B(u)}
\sum_{d\in\mathcal B(u)}
\kappa(d)\kappa(u/d).
}
\tag{G387.12}
\]

This restores all factor-selection multiplicities exactly. It also exposes why the obvious relaxation fails: replacing the canonical pair by **all** balanced pairs inserts the multiplicity `r_B(u)`; correcting it inserts the coupled product weight

\[
w_B(d,e)=1/r_B(de).
\]

Although

\[
1\le r_B(u)\le\tau(u)=N^{o(1)},
\]

this is not a harmless `N^{o(1)}` factor in a signed exponential sum. One cannot pass from

\[
\sum_u\kappa(u)e_a(K\bar u)
\]

to

\[
\sum_u r_B(u)\kappa(u)e_a(K\bar u)
\]

by a monotonicity inequality. The correction `1/r_B(de)` remains a genuinely two-variable arithmetic coefficient, outside Lemma 2.4.

The multiplicity is not merely a function of `omega(u)`: exact finite examples are

\[
r_B(30)=2,
\qquad
r_B(70)=4,
\]

while both are squarefree all-small integers with `omega=3`. `CHECKER.py` verifies (G387.12) for every squarefree all-small `u<5000`.

An FS theorem uniform for **arbitrary** bounded product weights `w(de)` would also be false in principle: for a fixed modulus/numerator one could choose a phase-conjugating product weight. Thus the missing result must use the specific arithmetic selector/normalizer, not merely add an arbitrary two-variable coefficient slot.

## 5. Other arithmetic layers are not the power obstruction

This audit separately restored the apparently dangerous families.

### 5.1 Squarefree / all-small one-variable support

The restrictions

\[
P^+(d),P^+(e)<A^{1/2}
\]

and individual squarefree support are one-variable. They can be placed in the inner `beta_e` sequence or, on the outer side, simply retained as a restriction before the source outer absolute value. Their coefficient sizes are divisor-bounded and cost only `N^{o(1)}`.

### 5.2 Coprimality `(d,e)=1`

If one first studies an FS-admissible rectangular selector, exact coprimality may be inserted by

\[
1_{(d,e)=1}=\sum_{r\mid d,e}\mu(r).
\]

After `d=rd_1,e=re_1`, the Corollary-2.5 bound gains `r^{-15/8}`, while the two Corollary-2.6 terms gain respectively `r^{-5/4}` and `r^{-7/4}`. Hence the `r` family is absolutely summable. Coprimality is not the missing power.

### 5.3 Frequency family

The normalized target carries `1/H`. Corollary 2.6 has a maximum over the reduced numerator, so each `j` is handled uniformly and the `j` count cancels against `1/H`. Fixed-q Corollary 2.5 is also uniform in the coprime numerator. No hidden positive power of `H` remains.

### 5.4 Dyadic factor families

Because `DE~M`, there are only `N^{o(1)}` dyadic/Mellin pieces. The canonical selector itself has multiplicity one per physical `u`; the symmetrized form (G387.12) restores its exact `r_B(u)` multiplicity rather than dropping it.

### 5.5 Source size conditions

In the current root H5 range, for every balanced factor

\[
M^{1/3}\le D,E\le M^{2/3}.
\]

For `beta<3/5`,

\[
D,E\le N^{2/5}<A=N^{1/2},
\]

so Lemma 2.4/Corollary 2.6 satisfy `L,M<=q`. Since `beta>1/2`,

\[
D,E>N^{1/6}=A^{1/3}
\]

with fixed margin, so Corollary 2.5(a) is also legal.

Thus the published exponent geometry really is available once the selector interface is solved.

## 6. Why obvious attempts to remove the selector fail

### 6.1 Collapse one balanced factor into an outer family count

If one freezes a row and treats the other residual by the one-variable FS bound, the best balanced exponent from the Corollary-2.5(b)/rowwise Corollary-2.6 shape is

\[
5/8+5\beta/6.
\]

Already at `beta=1/2` this is

\[
25/24>1.
\]

So the task instruction “before collapsing one balanced factor into an outer family count” is quantitatively essential: doing so destroys the H5 gain.

### 6.2 Reciprocity with modulus `d` or `e`

From

\[
e_a(K\overline{de})
=e\!\left(\frac{K}{ade}\right)e_{de}(-K\bar a)
\]

and CRT, the modulus `de` phase splits into simultaneous phases modulo `d` and `e`. Taking `d` alone as the FS modulus leaves an extra unit phase modulo `e` depending jointly on the source outer/inner variables. It cannot be inserted in a one-variable `beta_m` slot. The same failure occurs with `d,e` interchanged.

Using modulus `de` collapses the two residual factors back to the original `u` variable. In H5 `u~M>A`, so the Section-2 condition that each reciprocal variable be at most the modulus is no longer the balanced-factor mechanism being sought.

### 6.3 Generic Hölder/Cauchy to erase row dependence

Once `Xi(d,e)` is allowed to vary arbitrarily with both variables, opening a Hölder moment produces selector products such as

\[
\Xi(d,e_1)\Xi(d,e_2)\Xi(d,e_3)\Xi(d,e_4)
\]

inside the reciprocal sum over `d`. Lemma 2.3 controls the **unweighted one-variable Cayley energy** `J_D(q)`; it gives no bound for this selector-weighted mixed energy. Taking absolute values to remove these weights destroys precisely the reciprocal cancellation. A new selector-weighted Cayley/box-energy theorem would therefore be a genuinely new input, not a hidden corollary of Lemma 2.3.

## 7. Exact missing gain

G356's optimistic coefficient-blind separated two-factor orthogonality scale is

\[
N^{E_{\rm orth}+o(1)},
\qquad
E_{\rm orth}=3/4+\beta/2
\]

at the root `alpha=1/2`.

Suppose a genuinely selector-aware two-residual theorem supplies a uniform extra saving `N^{-sigma}` over this scale. Then

\[
3/4+\beta/2-\sigma<1
\iff
\boxed{\beta<1/2+2\sigma.}
\tag{G387.13}
\]

Exact requirements are

\[
\beta=10/19:\quad \sigma>1/76,
\]

\[
\beta=8/15:\quad \sigma>1/60,
\]

\[
\beta=13/24:\quad \sigma>1/48.
\tag{G387.14}
\]

Hence a quarter-power saving `sigma=1/4` is vastly more than necessary. Even a fixed saving slightly above `1/48` would cover the entire current `10/19<beta<=13/24` root strip in this normalization.

Equivalently, if one obtains a selector decomposition and then uses Corollary 2.6, the allowable **selector complexity exponent** is

\[
\rho<3/8-2\beta/3,
\]

namely

\[
\rho<11/456\quad(\beta=10/19),
\]

\[
\rho<7/360\quad(\beta=8/15),
\]

\[
\rho<1/72\quad(\beta=13/24).
\tag{G387.15}
\]

A polylogarithmic / `N^{o(1)}` selector decomposition would therefore be more than sufficient; the current exact G356 construction supplies no such theorem-facing decomposition.

## 8. Sharp conclusion

The Fouvry–Shparlinski Section-2 machinery is **not exponent-limited** on the two-residual balanced geometry. It is **selector-interface limited**.

What is proved in G387:

1. If the exact G356 selector has `N^{o(1)}` FS row-cutoff complexity, the published fixed-q Cayley estimate already gives the primitive all-small core through `beta<8/15`.
2. Under the same selector hypothesis, Corollary 2.6 plus the symmetric Lemma-2.4 orientation gives the **entire balanced envelope** through `beta<9/16` at `alpha=1/2`.
3. A two-Cayley-energy Hölder use of the first Lemma-2.4 branch gives the intermediate frontier `beta<6/11`.
4. Every gcd, dyadic, `j`, squarefree, and all-small one-variable family can be restored with only `N^{o(1)}` or absolutely convergent cost in the primitive core.
5. The canonical selector / exact balanced multiplicity cannot be dropped or replaced by unrestricted balanced convolution without inserting a new coupled arithmetic weight.
6. No published or internally derived selector-aware extension of Lemma 2.4 was found; therefore no complete H5 deletion is claimed.

The exact next theorem target is not “improve Fouvry–Shparlinski by another quarter power”. It is:

> prove an FS-strength reciprocal/Cayley estimate for the specific canonical/symmetrized G356 balanced selector, or prove that this selector has sufficiently small FS row-cutoff complexity.

If that interface is solved at `N^{o(1)}` cost, the existing 2011 exponents are already strong enough to cross H5 substantially.

Goldbach remains **OPEN**.
## 9. Freeze record

- RESULT frozen read-only at: 2026-08-30T16:58:38+08:00
- RESULT SHA-256: `20df242af9b7fdd8e8992ec35d8be2011ac6d9e57690652778b8756808e7ca36`
- Exact checker and strict UTF-8 validation rerun immediately before freeze: PASS.
