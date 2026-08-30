# G60 RESULT — hostile audit of positive-m cross-j cancellation, the Omega=4 boundary, and polylog Route033

Date: 2026-08-29  
Durable child: `goldbach-g60-260829`  
Logical session: `s_afab9b653d014cc56ff215e1`

## Executive verdict

**Route038's positive-`m` finite-difference lemma is mathematically correct, but only as a pre-localization identity. Its strongest tempting localized interpretation is false. The lemma materially removes the low-`Omega` part of G58's positive-`m`, four-effective-factor obstruction, yet the first surviving `Omega(R)=4` sector still reaches only the critical `x/log^2 x` scale under the strongest source roughness available. Route033 itself can be pushed down to a sufficiently large polylogarithmic lower cutoff, but that does not by itself supply the missing little-o.**

More precisely:

1. **VERIFIED:** after fixing `t>=1` non-unit Heath--Brown Möbius-slot values as an **ordered deletion sequence**, the number of placements in the `j` layer is exactly `C(j,t)`. Distinct orderings are distinct sectors; repeated equal values do not create an extra factorial.

2. **VERIFIED:** for `R>1`,
   
   `tau_j(R)/j`
   
   is a polynomial in `j` of degree `Omega(R)-1`. Multiplication by `C(j,t)` supplies the missing zeros at `j=0,...,t-1`. Therefore the standard-sign Heath--Brown sum vanishes exactly whenever
   
   `t + Omega(R) <= K`.

3. **VERIFIED:** unlike Route023's `t=0` sector, there is **no prime-power exception for `t>=1`**. `R=1` is separately zero because the Heath--Brown logarithm is zero.

4. **IMPORTANT LOCALIZATION CORRECTION:** the cancellation is valid only before taking triangle inequalities or inserting arbitrary dyadic weights on the labeled `n_i` slots. It commutes with weights depending only on the total reflected integer, the fixed ordered non-unit `m` values, and external modulus/target variables. Thus it is legitimate inside the Route006 high-divisor aggregate, but it does **not** prove that an already isolated G58 `j=2` dyadic box is zero.

5. **EXACT K=5,t=2 RESULT:** every residual with `Omega(R)<=3` cancels. If
   
   `R = prod_p p^(e_p)`, `Omega(R)=4`,
   
   then the first surviving coefficient is
   
   `mu(a1) mu(a2) * [60 / prod_p(e_p!)] * log R`.
   
   The five exponent types `(4),(3,1),(2,2),(2,1,1),(1,1,1,1)` have coefficients respectively
   
   `5/2, 10, 15, 30, 60`
   
   before the common `mu(a1)mu(a2) log R` factor.

6. **REFUTED:** four residual prime factors do not give four *global* prime-density logarithms after cross-`j` aggregation. If only the total residual `R` is localized, summing its three-dimensional internal factor-scale region recovers three of the four cellwise logarithms, leaving only one `1/log x` globally.

7. **USEFUL REPAIR:** a G58-like two-block divisor-window condition can be imposed as a `j`-independent property of the total `R`. For `Omega(R)=4` this retains two global denominator logarithms. This safely covers totals admitting the original `n_1 n_2` split without pretending that one labeled `j=2` factorization has survived the cross-`j` cancellation unchanged.

8. **RESIDUAL ALL-GAP BOUND:** without using source roughness, the exact-`Omega=4`, two-residual-block all-gap sector is bounded after the two explicit logarithmic weights by
   
   `x (log y)^2 (1+log log y)^2 / log^2 x`.
   
   For `y=exp((log x)^(1/10))` this is
   
   `O(x (log log x)^2 / log^(9/5) x)`,
   
   while for `y=(log x)^C` it is
   
   `O_C(x (log log x)^2 (log log log x)^2 / log^2 x)`.
   
   Thus lowering `y` removes the fixed `log^(2/5)` deficit but leaves an iterated-log deficit.

9. **STRONGER ROUGH-SUPPORTED VERSION:** Lichtman's primary source uses `z0=x^(1/(log log x)^3)` and retains `P^-(n)>=z0` before the HB expansion. Since asymptotically
   
   `y < z0 < z`
   
   both for the parent stretched-exponential `y` and for any fixed polylogarithmic `y`, an all-gap non-unit HB factor on this rough support is actually `z`-rough. In the G58 two-block residual window, the resulting absolute `Omega=4` count is `O(x/log^4 x)` before the two explicit logarithms, hence only
   
   `O(x/log^2 x)`
   
   afterwards. This is the **endpoint**, not the required little-o.

10. **ROUTE033 POLYLOG EXTENSION: VERIFIED QUALITATIVELY.** The G55/G56 weighted Bettin--Chandee cell remains valid with
    
    `y=(log x)^C`
    
    for some sufficiently large fixed `C`. The BC off-diagonal, exact equality, shared-modulus-prime sector, and zero-frequency errors retain fixed power savings. The only term whose saving degenerates is the short-copy diagonal `x S^(-1/2) log^P x`; taking `C` large enough absorbs every fixed fine-cell/Mellin/dyadic loss. The current parents suppress these losses in an unspecified `log^P x`, so no honest minimal numerical `C` can be claimed from the present audit.

11. **OPEN:** none of the above supplies the strict extra saving required at the `Omega=4` endpoint. A further Möbius cancellation, weighted divisor theorem, coupled dispersion estimate, or another structural gain is still needed. Goldbach remains open.

---

## 1. Source normalization and the Heath--Brown identity

The local primary formulations inspected were:

- `literature/lichtman_2309.08522_source.tar`, member `primesAPGold2.tex`;
- `literature/maynard_2006.08250_source.tar`, member `Uniform.tex`.

The recovered TeX contains obvious indexing/sign transcription defects in the displayed HB lemma: it prints a global `(-1)^j`, which already has the wrong sign at `K=1`, and some lines retain `k`-indexed products inside the `j`-sum. The later working formulas make clear that the intended factor count is `j`. G60 therefore uses the standard order-`K` identity

\[
\Lambda(n)=
\sum_{j=1}^{K}(-1)^{j-1}\binom Kj
\sum_{\substack{n=m_1\cdots m_j n_1\cdots n_j\\m_i\le U}}
\mu(m_1)\cdots\mu(m_j)\log n_1,
\qquad U=2x^{1/K}.
\tag{HB}
\]

The global sign is irrelevant to a zero-cancellation statement, but it matters for the sign of the first nonzero survivor, so the standard normalization is used below.

Maynard's primary source also explicitly confirms the general methodological point already used in G52/G53: HB factors are routinely regrouped before applying Type-II estimates. G60's issue is different: whether one may preserve cancellation **between different `j` layers** while doing so.

---

## 2. Exact positive-`m` partition

Fix an integer `t>=1` and an ordered tuple

\[
\mathbf a=(a_1,\ldots,a_t),\qquad 1<a_i\le U.
\]

In the `j` layer of `(HB)`, retain precisely those `m`-tuples for which deleting all unit entries, while preserving slot order, leaves exactly `a_1,...,a_t`.

This is a genuine disjoint partition of all terms having exactly `t` non-unit `m` slots.

- Every original `m`-tuple has one unique deletion sequence.
- A fixed ordered deletion sequence may occupy any `t` positions among the `j` slots, giving exactly
  
  \[
  \binom jt
  \]
  
  placements.
- If `a!=b`, the deletion sequences `(a,b)` and `(b,a)` are different sectors. Summing them later would restore the expected factor `2!` for an unordered pair.
- If `a=b`, there is no second ordering, and the number of placements remains exactly `C(j,2)`.
- No pairwise-coprimality assumption on the `a_i` is needed. If some `mu(a_i)=0`, that sector is trivially zero.

Hence Route038's `C(j,t)` is correct. The early hostile concern that an ordered tuple might overcount repeated values is refuted.

Put

\[
A=a_1\cdots a_t,\qquad R=n/A.
\]

The cutoff `a_i<=U` is stable for every `j>=t`: the extra `m` slots are exactly `1`, so the `m_i<=U` condition does not change when moving between layers.

---

## 3. Summing the `n` slots and the finite difference

For fixed `R`, define

\[
A_j(R)=\sum_{n_1\cdots n_j=R}\log n_1.
\]

By symmetry among the `j` ordered factors,

\[
A_j(R)=\frac{\log R}{j}\tau_j(R).
\tag{1}
\]

Therefore the complete fixed-`a` sector equals

\[
\mu(a_1)\cdots\mu(a_t)\log R
\sum_{j=t}^{K}(-1)^{j-1}\binom Kj\binom jt\frac{\tau_j(R)}j.
\tag{2}
\]

Let

\[
R=\prod_p p^{e_p}>1.
\]

Then

\[
\tau_j(R)=\prod_p\binom{e_p+j-1}{e_p}.
\tag{3}
\]

Because every factor on the right of `(3)` is divisible by `j` at `j=0`,

\[
P_R(j):=\frac{\tau_j(R)}j
\]

extends to a polynomial of degree

\[
\Omega(R)-1.
\]

The polynomial `C(j,t)` has degree `t` and vanishes at every integer

\[
0,1,\ldots,t-1.
\]

Thus

\[
Q_{R,t}(j)=\binom jt P_R(j)
\]

has degree

\[
t+\Omega(R)-1
\]

and its values below `j=t` are all zero. Consequently `(2)` may be extended to the full `j=0,...,K` finite-difference sum. If

\[
\boxed{t+\Omega(R)\le K},
\]

then `deg Q_{R,t}<=K-1`, so its `K`-th finite difference vanishes exactly.

This verifies the core Route038 lemma.

### `R=1`

Do not invoke the polynomial argument. Every `n_i=1`, hence the distinguished logarithm is zero, so the sector vanishes directly.

### Why `t>=1` removes the Route023 prime-power exception

For `t=0`, the original HB identity begins at `j=1`, while `P_R(0)` need not vanish for a prime power. The missing `j=0` term is therefore real; `sector_audit.py` recovers coefficient `1/e` for `R=p^e`, which becomes `log p` after multiplication by `log R`.

For `t>=1`, the polynomial `C(j,t)` itself contributes a factor `j` and all the other required zeros below `t`. There is no analogous prime-power remainder.

---

## 4. What localization commutes with the cancellation

This is the main qualification to Route038.

The identity in Section 3 is pointwise in the **total** HB argument and fixed ordered non-unit `m` values. It therefore remains valid after multiplying by any weight that is independent of `j` and of the individual `n`-slot factorization.

### Safe before cancellation

Examples include:

- the total reflected interval or moving endpoint for the HB argument;
- the Route006 outer high-divisor/modulus coefficient such as `mu(d) log d`;
- a semiprime modulus box;
- coprimality with the external modulus/target when expressed as a condition on the total reflected integer;
- total roughness `P^-(n)>=z0`;
- a dyadic localization of the **ordered deletion values** `a_1,...,a_t`, because these values themselves are fixed across `j`;
- any canonical condition `W(R)` depending only on the integer `R`, including the existence of a divisor in a specified dyadic product window.

In particular, Route006's high-divisor form

\[
-\sum_{d>\alpha}\mu(d)\log d
\sum_{k<N/d}\mu^2(dk)\Lambda(N-dk)
\]

has all its outer weights outside the HB factorization of `Lambda(N-dk)`. The positive-`m` finite difference may therefore be applied pointwise in the reflected integer before summing over `d,k`.

### Unsafe before cancellation

The following generally destroy the finite difference:

- independent dyadic indicators on labeled `n_1,...,n_j`;
- selecting “the first `n_i` containing a medium prime”;
- a support condition whose definition changes with `j`;
- attaching the dyadic `m` intervals to fixed slot labels rather than to the deletion sequence of the non-unit values.

Consequently:

> **A separately localized G58 `j=2` box is not zero merely because its totals belong to an `Omega(R)<=3` cross-`j` sector.**

The valid procedure is the reverse: reorganize the full HB identity by the ordered positive `m` values and the total residual `R`, perform the exact `j`-sum, and only then localize the surviving total-`R` sectors by properties that do not refer to the discarded labeled `n_i` decomposition.

This is a theorem-interface distinction, not a cosmetic bookkeeping issue.

---

## 5. Exact `K=5,t=2` boundary

For the G58 positive-`m` pair, take `K=5,t=2`.

Section 3 gives exact cancellation for

\[
\Omega(R)\le3.
\]

The first possible survivor has `Omega(R)=4`. In that case `Q_{R,2}(j)` has degree exactly five. Its leading coefficient is

\[
\frac1{2\prod_p e_p!}.
\]

The standard-sign fifth finite difference therefore gives

\[
\boxed{
C_{5,2}(R)
=\mu(a_1)\mu(a_2)
\frac{60}{\prod_p e_p!}\log R,
\qquad \Omega(R)=4.
}
\tag{4}
\]

The exact rational script `sector_audit.py` verifies all partitions:

| exponent pattern of `R` | coefficient multiplying `mu(a1)mu(a2) log R` |
|---|---:|
| `p^4` | `5/2` |
| `p^3q` | `10` |
| `p^2q^2` | `15` |
| `p^2qr` | `30` |
| `pqrs` | `60` |

It also verifies every `Omega<=3` partition gives zero.

So the cross-`j` mechanism **materially shrinks** the G58 positive-`m` obstruction: all residual prime, semiprime, and three-prime-factor totals disappear. But `Omega=4` is a genuine nonzero boundary, not an artifact of a loose estimate.

---

## 6. Why four residual primes do not yield four global logs

Suppose a fixed residual prime-scale cell has four power-sized prime factors. Such a cell indeed carries four prime-density factors of order `1/log x`.

But after the valid cross-`j` reorganization, only the total `R` is intrinsically fixed. The four logarithmic prime scales have one total-product relation, leaving three free scale dimensions. Ordinary dyadic aggregation therefore has `O((log x)^3)` possible cells and can recover three logarithms.

This matches a direct global estimate. If `X=x^rho` and every prime factor exceeds `z=x^zeta`, then for fixed `Omega(R)=4`, choose the largest prime factor last. It is at least `X^(1/4)`, so Brun--Titchmarsh supplies a denominator comparable to `log X`; the reciprocal sums over the other three primes are bounded because

\[
\sum_{z<p\le X}\frac1p
=\log\log X-\log\log z+O(1)=O_{\rho,\zeta}(1).
\]

Hence

\[
\#\{R\asymp X:\Omega(R)=4,\ P^-(R)>z\}
\ll_{\rho,\zeta}\frac X{\log X}.
\tag{5}
\]

There is only **one** global prime-density logarithm in `(5)`.

Therefore any argument that keeps `1/log^4 x` after summing all unrestricted four-prime factor scales is invalid.

---

## 7. Safely restoring the G58 two-block geometry

The original G58 open box had two residual product variables `n_1,n_2` in fixed dyadic/power-sized windows. Their labeled factorization cannot be retained through the cross-`j` finite difference, but the following total-`R` property can:

\[
W(R)=1
\quad\Longleftrightarrow\quad
\exists u\mid R:\ u\in I_{N_1},\ R/u\in I_{N_2}.
\tag{6}
\]

Because `W` depends only on `R`, it commutes with the exact `j`-sum. A canonical first admissible divisor/window may be chosen if a disjoint partition is desired.

For `Omega(R)=4`, every decomposition counted by `(6)` has

\[
\Omega(u)=r_1,\qquad \Omega(R/u)=r_2,
\qquad r_1+r_2=4,\quad r_i\ge1.
\]

There are only the three splits `1+3,2+2,3+1`.

For a power-sized block `V`, fixed `r`, and no prime divisor in `[y,z]`, at least one prime factor is `>z` because `y^r=x^{o(1)}<<V`. Choose that large prime last. The remaining `r-1` prime factors have reciprocal mass

\[
O\big((1+\log\log y)^{r-1}\big),
\]

and the final prime contributes `1/log V`. Thus

\[
A_r(V;y,z)
\ll_r
\frac{V}{\log V}(1+\log\log y)^{r-1}.
\tag{7}
\]

If all prime factors are `>z`, the parenthetical factor in `(7)` is `O(1)`.

Multiplying the two residual blocks and summing the three splits gives

\[
\boxed{
\#\{R\text{ in the two-block window}:\Omega(R)=4,\text{ all-gap}\}
\ll
\frac{X}{\log^2 x}(1+\log\log y)^2.
}
\tag{8}
\]

Under `P^-(R)>z`, `(8)` improves to simply `O(X/log^2 x)`.

This is the correct way to recover **two**, but not four, global denominator logarithms from the residual four primes.

---

## 8. The residual all-gap size

Restore the two positive `m` variables and the two explicit logarithmic weights already tracked in G58: one HB logarithm and the Route006 high-divisor/modulus logarithm.

### 8.1 Without using inherited roughness

For a generic positive-length gap-sifted `m` variable of fixed power size,

\[
\#\{m:\ p\mid m\Rightarrow p\notin[y,z]\}
\ll M\frac{\log y}{\log z}
\asymp M\frac{\log y}{\log x}.
\tag{9}
\]

Using `(8)` for `R`, two instances of `(9)`, and then restoring the two logarithmic weights yields

\[
\boxed{
\mathcal E_{\Omega=4}
\ll
\frac{x(\log y)^2(1+\log\log y)^2}{\log^2 x}.
}
\tag{10}
\]

For the original parent value

\[
y=\exp((\log x)^{1/10}),
\]

this becomes

\[
\mathcal E_{\Omega=4}
\ll
\frac{x(\log\log x)^2}{(\log x)^{9/5}},
\tag{11}
\]

up to harmless constants. This is stronger than G58's crude `x/log^(8/5)x` for the entire four-variable gap sector, because the exact `Omega=4` restriction is being used, but it is still too large.

For

\[
y=(\log x)^C,
\]

`(10)` gives

\[
\boxed{
\mathcal E_{\Omega=4}
\ll_C
\frac{x(\log\log x)^2(\log\log\log x)^2}{\log^2 x}.
}
\tag{12}
\]

Thus the fixed logarithmic-power deficit collapses to an iterated-log deficit, but does not disappear.

If only the residual four primes are known to exceed `z`, the `(1+log log y)^2` factor disappears; `(12)` improves to

\[
O_C\left(\frac{x(\log\log x)^2}{\log^2 x}\right),
\]

which is still not enough for a little-o target.

### 8.2 Using the source roughness

Lichtman's primary source fixes

\[
z_0=x^{1/(\log\log x)^3}
\]

and, after proper-prime-power removal, retains `P^-(n)>=z0` before expanding `Lambda` by HB. The resulting non-unit HB factors are all `z0`-rough.

For every fixed `C` and fixed positive `zeta`, asymptotically

\[
(\log x)^C
<\exp((\log x)^{1/10})
<z_0
<x^\zeta.
\tag{13}
\]

Hence, on this rough-supported subproblem, “all-gap in `[y,z]`” implies **all prime factors exceed `z`**.

Then each positive `m` block has the standard absolute rough-number upper bound `O(M/log x)`, and `(8)` gives `O(X/log^2 x)` for the residual two-block sector. Before the two explicit logs the four effective blocks therefore contribute

\[
O\left(\frac{x}{\log^4 x}\right).
\]

After restoring the two logs,

\[
\boxed{
\mathcal E_{\Omega=4,\mathrm{rough}}
\ll \frac{x}{\log^2 x}.
}
\tag{14}
\]

This is exactly the critical endpoint.

No hidden sign from `(4)` improves `(14)`: for squarefree `R` the residual coefficient is the positive constant `60` times `mu(a_1)mu(a_2)log R`. Any further saving would have to exploit cancellation in the two remaining Möbius weights, a genuinely stronger analytic estimate, or some additional structural restriction.

Also, `(14)` is a fixed-cell/divisor-window estimate. Summing many HB/dyadic cells by a crude triangle inequality can only worsen it.

Therefore the `Omega=4` sector remains open.

---

## 9. Route033 at `y=(log x)^C`

G55/G56 proved the specialized medium-prime cell by the published Bettin--Chandee trilinear Kloosterman-fraction estimate after the ABL/Drappeau dispersion normalization. G60 rechecks every part that could fail when the short prime is merely polylogarithmic.

Let

\[
S\ge y=(\log x)^C,
\qquad Q=x^{1/2+\kappa},
\qquad M=x/S.
\]

### 9.1 Bettin--Chandee nonzero frequency

G56's exact second-moment gaps are

\[
g_1=-\frac1{40}+\frac{33}{20}\kappa+\frac95\nu,
\qquad
 g_2=-\frac1{16}+\frac{15}{8}(\kappa+\nu),
\tag{15}
\]

where `nu=log_x S`.

At polylogarithmic `S`,

\[
\nu=O\left(\frac{\log\log x}{\log x}\right)=o(1).
\]

For the root-adjacent application `kappa=o(1)`, the gaps tend to `-1/40` and `-1/16`. After the outer Cauchy inequality the limiting fixed power is `1/80` from the first term.

The published BC theorem is stated directly for arbitrary dyadic sizes and arbitrary coefficient sequences through their `L^2` norms; no hypothesis requires its short/frequency variable to be `x^c` for a fixed `c>0`. Thus no theorem-statement obstruction appears at polylog `S`.

### 9.2 Exact equality

G56 removes `ms=a` before Cauchy and obtains

\[
D_{\mathrm{exact}}\ll Qx^{o(1)}.
\]

This is fixed-power small at root scale and does not depend on a positive-power lower bound for `S`.

### 9.3 Short-copy diagonal

This is the only non-power-saving term:

\[
D_{\mathrm{diag}}\ll xS^{-1/2}(\log x)^P
\tag{16}
\]

for some fixed `P` after all relevant coefficient and decomposition losses are collected.

At `S>=(log x)^C`, `(16)` is

\[
x(\log x)^{P-C/2}.
\]

Hence for any fixed desired logarithmic saving `A`, it suffices to choose

\[
\boxed{C/2>P+A.}
\tag{17}
\]

The parent audits deliberately suppress `P`, so `(17)` proves existence of a sufficiently large fixed `C` but does not justify a numerical minimum.

### 9.4 Shared modulus prime and zero frequency

Nothing degenerates at polylog `S`.

- For `s_1!=s_2`, the shared-prime hard-hard term still vanishes because the balanced modulus prime is much larger than `|s_1-s_2|`.
- The remaining shared-prime centered terms retain a fixed power saving.
- On the coprime sector, the zero-frequency main terms cancel pointwise as `1-1-1+1`.
- The floor errors retain fixed power savings; replacing `nu=1/100` by `nu=o(1)` only improves their exponents.

### 9.5 Fine-cell and collision bookkeeping

Keep G55's

\[
\Delta=(\log x)^{-20}.
\]

The number of multiplicative cells between `y` and a fixed-power `z` remains

\[
O((\log x)^{21}).
\]

At the lower endpoint their additive width is

\[
\Delta S=(\log x)^{C-20}.
\]

Thus any fixed `C>20` makes the width tend to infinity; choosing `C` bounded away from `20` makes the elementary short-interval Brun--Titchmarsh denominator comparable to `log S`.

The repeated-cell main error becomes

\[
\ll
x(\log x)^2\frac{\Delta}{\log y}
=
\frac{x}{C(\log x)^{18}\log\log x},
\tag{18}
\]

and the G58 cell-adapted `z` keeps the `+1` collision errors power-saving.

Mellin separation, short-frequency dissection, and the fine-cell count cost only additional fixed powers of `log x`, already absorbed into `P` in `(16)`.

### 9.6 Low-conductor/Siegel--Walfisz issue

The G56 specialized proof removes the shared-modulus-prime sector before BC and keeps the balanced semiprime arithmetic weight directly inside BC's arbitrary denominator coefficients. On the rough semiprime support there is no leftover low-conductor character piece requiring a separate short-prime Siegel--Walfisz theorem.

Therefore a polylogarithmic `S` introduces no hidden SW barrier.

### Route033 verdict

\[
\boxed{
\text{Route033 remains valid for }y=(\log x)^C
\text{ for some sufficiently large fixed }C.
}
\tag{19}
\]

This extension is qualitative because the existing audited proof compresses fixed log losses into unspecified exponents. It should not be advertised with a numerical minimal `C` until those constants are expanded.

On the source-rough HB sector, note that `y<z0`; lowering `y` below `z0` does not create new actual medium primes there. The polylog extension matters for the broader non-rough partition, and confirms that Route033 itself is not what prevents taking a smaller lower cutoff.

---

## 10. Classification table

| Claim | G60 verdict |
|---|---|
| Fixed ordered non-unit deletion sequences partition the `m` tuples | **verified** |
| Placement multiplicity is `C(j,t)` | **verified**, including repeated equal non-unit values |
| The source/recovered `(-1)^j` sign is the standard HB normalization | **refuted**; standard sign is `(-1)^(j-1)`; zero result unaffected |
| `tau_j(R)/j` has degree `Omega(R)-1` for `R>1` | **verified** |
| `t>=1` supplies the missing `j=0` zero | **verified** |
| Prime powers create a Route023-style exception for `t>=1` | **refuted** |
| `R=1` needs the polynomial argument | **no**; it is directly zero from `log 1` |
| Positive-`m` sector vanishes when `t+Omega(R)<=K` | **verified exactly** |
| Arbitrary labeled-`n_i` dyadic localization preserves the cancellation | **refuted** |
| Total-argument / external modulus weights preserve cancellation | **verified** |
| Route006 high-divisor weight may remain outside the cross-`j` sum | **verified** |
| K=5,t=2 kills `Omega(R)<=3` | **verified exactly** |
| First squarefree `Omega=4` coefficient is `60 log R` times the two Möbius signs | **verified** |
| General `Omega=4` coefficient is `60/prod e_p!` | **verified exactly** |
| Four residual primes supply four global `1/log` factors after unrestricted scale summation | **refuted** |
| Only total `R` localized leaves one residual global log | **verified by scale dimension / BT bound** |
| A `j`-independent two-block divisor window leaves two residual global logs | **verified as an upper-bound localization** |
| Lowering generic `y` to polylog closes `Omega=4` by density alone | **refuted**; iterated-log losses remain |
| Source roughness plus all-gap gives all original nonunit factors `>z` asymptotically | **verified** in the fixed-power G58 cutoff regime |
| Source roughness closes the fixed `Omega=4` cell with little-o | **refuted**; it reaches only `O(x/log^2 x)` |
| BC theorem requires the extracted short prime to have fixed positive-power size | **refuted** |
| Route033 exact/shared/zero-frequency sectors fail at polylog `S` | **refuted** |
| Route033 diagonal can be absorbed for sufficiently large fixed polylog exponent `C` | **verified** |
| Current audits determine the minimal numerical `C` | **no**; fixed log-loss exponent is suppressed |
| G58 four-effective-factor obstruction is completely removed | **not proved** |
| Goldbach conjecture | **open** |

---

## 11. Recommended parent repair

Route038 may safely retain the finite-difference lemma, but the parent statement should explicitly say:

> Fix the ordered sequence of non-unit Möbius-slot values and any weights depending only on those values, the total residual `R`, the total HB argument, and external modulus/target variables. Before localizing the labeled `n_i` slots, the sum over all higher `j` layers obtained only by inserting unit `m` slots vanishes whenever `t+Omega(R)<=K`. For `K=5,t=2`, the first survivor is `Omega(R)=4` with coefficient `60/prod e_p!`. Any subsequent dyadic analysis must be formulated in terms of `j`-independent properties of `R`; one may not reuse the original labeled `j=2` localization after the cancellation.

For the next analytic target, the strongest currently justified fixed-cell statement is:

> In the G58 two-block residual geometry, inherited roughness and the positive-`m` cross-`j` cancellation reduce the all-gap `Omega=4` boundary to an absolute `O(x/log^2 x)` contribution after the two explicit logs. Closing the route requires a strict additional saving beyond this endpoint. Route033 can accommodate a sufficiently large polylogarithmic medium-prime lower cutoff, so the remaining obstruction is the endpoint all-gap cancellation/structure rather than the short-prime BC technology.

That is a substantially narrower target than the original entire `j=2` four-factor box, but it is still nontrivial.

---

## 12. Reproducibility

All task-local artifacts are under `outputs/G60/` only:

- `TRACE.md` — chronological hostile audit and corrections;
- `RESULT.md` — this self-contained result;
- `sector_audit.py` / `sector_audit.txt` — exact rational cross-`j` coefficients, repeated/ordered placement counts, and `t=0` diagnostic;
- `gap_scale_bookkeeping.py` / `gap_scale_bookkeeping.txt` — residual prime-factor scale-volume/logarithm bookkeeping;
- `polylog_route033_audit.py` / `polylog_route033_audit.txt` — symbolic polylog-cutoff conditions.

No Lean/lake command was run. No push was performed.
