# G93 RESULT — exact composite excision is real, but the maximal safe set already stops at scale-integrated Omega=3

Date: 2026-08-29
Durable child: `goldbach-g93-260829`
Logical session: `s_97dec7f73745b918d43ab3f3`

**Status: hostile obstruction certificate with positive partial result. Route056's pointwise composite-sector excision identity is correct. Quantitatively narrow raw composite root cells are safely excisable. But the full scale-integrated raw Omega=3 root-semiprime sector already has positive low-side price of order `N/log N` on infinitely many even targets, so it cannot be deleted uniformly for `o(N/log N)` cost. A broad raw Omega=4 all-gap/root-pair sector has the same obstruction. Generic HB F4 factors are not raw complement factors and cannot be excised by Route056 merely by naming them. Goldbach remains open.**

No Lean/lake command was run. No push was performed. This child writes only under `outputs/G93/`.

## 1. What Route056 gets exactly right

For every squarefree composite complement `m`,

\[
-\sum_{d\mid m}\mu(d)\log d=\Lambda(m)=0.
\]

With the Route006 split at

\[
\alpha=\sqrt N/(\log N)^L,
\]

this gives pointwise

\[
\boxed{W_{\rm low}(m)+W_{\rm high}(m)=0.}
\tag{1.1}
\]

Therefore any set `B_N` of **raw squarefree composite complements** may be removed exactly from `S1+S2`; the reflected weight `Lambda(N-m)` is common to both sides and does not disturb the cancellation.

The only price is the positive/low-side mass removed from `S1`. Since the guaranteed Route008 reserve is only

\[
\boxed{\gg N/\log N,}
\tag{1.2}
\]

an admissible excision must have aggregate low-side price

\[
\boxed{S_{1,B}=o(N/\log N)}
\tag{1.3}
\]

uniformly. An `O(N/log N)` price is not harmless: it can consume the entire guaranteed reserve.

## 2. Fixed raw factor cells are cheap

For one fixed multiplicative factor cell

\[
m=p_1\cdots p_r,
\qquad r\ge3,
\]

fix `r-1` complement primes and apply the standard two-linear-form upper sieve to the last prime `t` and `N-At`. The outer complement primes contribute `r-1` prime-density logarithms, the pair sieve contributes two more, while `Lambda(N-m)` and `W_low(m)` cost at most two logarithms.

Thus, up to the usual local `O((loglog N)^C)` factors,

\[
\boxed{
S_{1,B}(\text{one factor cell})
\ll \frac{N(\log\log N)^C}{(\log N)^{r-1}}.}
\tag{2.1}
\]

Consequently:

- a fixed raw `Omega=3` cell costs `N/log^2N` up to iterated logs;
- a fixed raw `Omega=4` cell costs `N/log^3N`;
- higher fixed-`Omega` microcells are smaller still.

This validates the **local** intuition behind Route056.

The danger is factor-scale aggregation.

## 3. The literal narrow quarter Omega=3 core is safely excisable

Take a quantitatively narrow raw complement core

\[
p_1,p_2=N^{1/4}(\log N)^{O(1)},
\qquad
p_3=N^{1/2}(\log N)^{O(1)},
\]

with `p1p2>alpha` and `p3>alpha`. Its only nontrivial low divisors are `p1,p2`, so

\[
W_{\rm low}(m)=\log(p_1p_2)>0.
\]

There are only `(loglog N)^O(1)` factor cells. By (2.1),

\[
\boxed{
S_{1,B_3^{\rm narrow}}
\ll_L \frac{N(\log\log N)^C}{\log^2N}
=o(N/\log N).}
\tag{3.1}
\]

Hence Route056 may indeed delete this **polylogarithmically narrow** quarter-quarter-half core.

A notation warning is essential: the bare phrase `N^(1/4+o(1))` is too weak unless the `o(1)` window is quantified. A slowly shrinking exponent window can contain far more than `(loglog N)^O(1)` factor cells.

## 4. First dense sector: the full scale-integrated raw Omega=3 root family

This is where the ambitious excision fails.

G79's canonical/Wu root split has

\[
g=1/2-3/11.49=0.238903394\ldots
\]

and a positive internal semiprime scale integral

\[
\int_g^{1/4}\frac{dt}{t(1/2-t)}>0.
\]

Thus the full root semiprime `p1p2` carries one genuine logarithmic scale degree. Summing the `N/log^2N` microcell price across `Theta(log N)` internal factor scales is naturally critical.

The following PNT averaging construction proves that this is a real main-scale price, not merely an upper-bound artifact.

### 4.1 Varying-target construction

Let `X->infinity`. Choose primes

\[
X^{0.240}\le p_1\le X^{0.245},
\]

\[
0.40\sqrt X\le p_1p_2\le0.41\sqrt X,
\]

\[
0.45\sqrt X\le p_3\le0.46\sqrt X,
\]

and a prime

\[
X\le q\le1.01X.
\]

Set

\[
m=p_1p_2p_3,
\qquad
N=m+q.
\]

Then

\[
0.18X\le m\le0.1886X,
\qquad
1.18X\le N\le1.1986X.
\]

For large `X`, `N` is even and the factorization is uniquely ordered. The `p1` exponent interval lies strictly inside the current canonical/Wu range `g<t<1/4`; the induced `p2` exponent lies in `[0.255,0.260]`.

Because `alpha=o(sqrt X)`, we have

- `p1,p2<alpha`;
- `p1p2>alpha`;
- `p3>alpha`;
- every divisor involving `p3` is high.

Hence the only low divisors contributing a logarithm are `p1,p2`, and

\[
\boxed{
W_{\rm low}(m)=\log(p_1p_2)=(1/2+o(1))\log X>0.}
\tag{4.1}
\]

Also `q>m`, so the reflected von Mangoldt value is the proper prime weight `Lambda(q)=log q`.

### 4.2 How many such complements exist?

For fixed `p1`, PNT in the interval

\[
0.40\sqrt X/p_1\le p_2\le0.41\sqrt X/p_1
\]

gives

\[
\#p_2\gg\frac{\sqrt X}{p_1\log X}.
\]

Mertens/PNT gives

\[
\sum_{X^{.240}\le p_1\le X^{.245}}\frac1{p_1}
\to\log(0.245/0.240)>0.
\]

Therefore

\[
\#\{(p_1,p_2)\}\gg\frac{\sqrt X}{\log X}.
\]

There are also `>>sqrt(X)/log X` choices for `p3`. Thus

\[
\boxed{\#\{m\}\gg X/\log^2X.}
\tag{4.2}
\]

Finally PNT gives

\[
\sum_{X\le q\le1.01X\atop q\ {
m prime}}\log q\asymp X.
\]

Summing the selected positive low-side mass over the `O(X)` even targets in `[1.18X,1.1986X]` yields

\[
\sum_N S_{1,B_3^{\rm broad}}(N)
\gg
\frac{X}{\log^2X}\cdot\log X\cdot X
=rac{X^2}{\log X}.
\]

Hence some even `N` in the interval satisfies

\[
\boxed{
S_{1,B_3^{\rm broad}}(N)\gg N/\log N.}
\tag{4.3}
\]

Using disjoint growing `X` gives infinitely many such even targets.

Therefore

\[
\boxed{
S_{1,B_3^{\rm broad}}=o(N/\log N)
\quad\text{uniformly in even }N
\quad\text{is false}.}
\tag{4.4}
\]

No fixed-target prime-pair lower bound or conjectural distribution input is used. The target is varied and defined by independent primes.

### 4.3 Consequence

This is the **first dense sector in the G93 hierarchy**. Exact excision remains algebraically possible, but its price is already of the same order as the entire guaranteed Route008 reserve.

So Route056's critical factor-box question has a negative answer: once the whole root semiprime factor split is included, the box-volume loss can be a full `log N`, not merely `(loglog N)^O(1)`.

## 5. Raw Omega=4: narrow quarter core is cheap, broad all-gap root-pair family is not

### 5.1 Narrow quarter core

A polylogarithmically narrow raw `Omega=4` quarter shell has `(loglog N)^O(1)` cells. From (2.1),

\[
\boxed{
S_{1,B_4^{\rm quarter}}
\ll \frac{N(\log\log N)^C}{\log^3N}
=o(N/\log N).}
\tag{5.1}
\]

This is consistent with Route035/G57, where the corresponding canonical physical `Omega=4` high sector is already below the dyadic endpoint.

### 5.2 A broad all-gap raw-complement analogue of the F4 geometry

Choose primes

\[
X^{.170}\le p_1\le X^{.175},
\qquad
X^{.185}\le p_2\le X^{.190},
\]

and choose `p4,p3` by

\[
.40\sqrt X\le p_1p_4\le.41\sqrt X,
\qquad
.40\sqrt X\le p_2p_3\le.41\sqrt X.
\]

Then

\[
p_3=X^{.310\text{--}.315},
\qquad
p_4=X^{.325\text{--}.330},
\]

with `p1<p2<p3<p4`. Let `q in [X,1.01X]` be prime and put

\[
m=p_1p_2p_3p_4,
\qquad
N=m+q.
\]

All four complement primes exceed the Route032/037 medium cutoff `z=x^.01`, so this is a raw all-gap sector.

The low divisors are the four single primes and precisely the pairs `p1p2,p1p3`; the root pairs `p1p4,p2p3` are high. Thus

\[
\boxed{
W_{\rm low}(m)
=\log(p_4/p_1)
\ge(0.15+o(1))\log X>0.}
\tag{5.2}
\]

Each root-pair family has `>>sqrt(X)/log X` choices, hence `#m>>X/log^2X`. Averaging over the independent reflected prime `q` exactly as in Section 4 gives infinitely many even `N` for which

\[
\boxed{
S_{1,B_4^{\rm broad}}(N)\gg N/\log N.}
\tag{5.3}
\]

Thus broad raw `Omega=4` all-gap sectors are not automatically cheaply excisable either.

## 6. HB F4 is not a raw complement sector

This is the most important categorical distinction in G93.

Route056's identity is indexed by the actual complement

\[
m=N-n.
\]

By contrast, Routes039/040/051 use a four-effective-factor Heath–Brown convolution on the **prime-side summation variable**. Those HB factors are decomposition variables of the prime-detecting identity.

Therefore:

\[
\boxed{\text{HB F4 }\neq\text{ raw }\Omega(m)=4.}
\]

Consequences:

1. A raw `Omega(m)=4` excision does not delete the generic F4 endpoint.
2. One cannot define an excision set by HB artificial factor labels and invoke (1.1); (1.1) is a divisor identity in `m`.
3. Route035's canonical raw `Omega=4` quarter-shell result does not globalize to the full F4 parity layer.
4. Maynard's primary text directly identifies the difficult four-factor object as a convolution arising from a combinatorial decomposition of the primes; G61 independently shows the stable F4 layer has a relative-open nonquarter factor region.

The raw `Omega=4` construction in Section 5 is therefore an **analogue showing the same scale-volume danger**, not an identification of the complement with F4.

## 7. Higher fixed-Omega sectors: Omega count alone is not the criterion

Let a raw `Omega=r` candidate require `s` independent logarithmic factor-scale parameters after all root/product constraints are imposed. Combining the microcell bound (2.1) with `Theta(log^s N)` possible cells gives the ledger

\[
S_{1,B}
\lesssim
\frac{N(\log\log N)^C}{(\log N)^{r-1-s}}.
\tag{7.1}
\]

Hence:

- if `s<r-2`, the sector is safely excisable under ordinary fixed polylog losses;
- if `s=r-2`, the sector is at the critical `N/log N` price;
- if `s>r-2`, fixed-`Omega` density alone is even less useful.

The broad raw `Omega=3` root sector has `(r,s)=(3,1)` and is critical. The broad raw `Omega=4` root-pair example has `(r,s)=(4,2)` and is critical.

Thus the maximal excisable set is **scale-local**, not describable merely as “all fixed composite Omega sectors.”

## 8. Relation to G80 and why there is no contradiction

G80 proves by a varying-target PNT construction that a fixed-ratio canonical `Omega=3` low-complement remainder reaches `N/log^2N` for infinitely many even targets.

That does not contradict the safe narrow excision in Section 3, because

\[
N/\log^2N=o(N/\log N).
\]

G93 integrates one additional genuine internal semiprime factor scale. That extra `Theta(log N)` scale volume promotes the price to `N/log N`, which is exactly where Route056 stops being harmless.

## 9. Final classification

| Candidate excision set | Low-side price verdict | G93 status |
|---|---:|---|
| Any selected raw squarefree composite `B` | exact `S1^B+S2^B=0` | **algebraically valid** |
| One fixed raw `Omega=3` factor cell | `N/log^2N` up to iterated logs | **safe** |
| Polylog-width quarter-quarter-half `Omega=3` core | `N polyloglog/log^2N` | **safe** |
| Full fixed-exponent root-semiprime-times-prime `Omega=3` family | `Omega(N/log N)` infinitely often | **first dense obstruction** |
| One fixed raw `Omega=4` factor cell | `N/log^3N` up to iterated logs | **safe** |
| Polylog-width canonical quarter `Omega=4` core | `N polyloglog/log^3N` | **safe** |
| Broad raw `Omega=4` all-gap/root-pair family | `Omega(N/log N)` infinitely often | **not safely excisable** |
| Generic HB F4 effective-factor layer | not a raw complement factorization | **Route056 does not apply by factor label** |
| Higher raw fixed `Omega=r` | depends on scale dimension `s` | **safe only after aggregate price proof** |
| All present composite root survivors | cannot all be removed at `o(N/log N)` price | **refuted** |
| “After excision only prime/prime-power complements remain” | not reached | **refuted as current route conclusion** |
| Goldbach conjecture | open | **not proved** |

## 10. Parent-facing conclusion

Route056 should be retained, but in a strictly **selective** form.

It is a useful exact cleanup operation for raw composite cells whose **fully aggregated** positive low-side price has already been proved `o(N/log N)`. This includes the narrow quarter `Omega=3` core and canonical quarter `Omega=4` core.

It cannot be used to delete the whole present parity/root endpoint. The first failure is already the scale-integrated raw `Omega=3` root family: its internal semiprime factor scale supplies the missing logarithm, and a PNT averaging construction proves a genuine `N/log N` low-side price on infinitely many even targets. Broad raw `Omega=4` all-gap root sectors can do the same.

So the parity obstruction has **not** been reduced to prime/prime-power complements. The remaining composite survivors must be kept in a larger signed/counterexample-specific organization, or controlled by a theorem that exploits more than absolute positive low-side mass.

## Primary-source provenance

- J. Maynard, *Primes in arithmetic progressions to large moduli III: Uniform residue classes*, local source `literature/maynard_2006.08250_source.tar` (`Uniform.tex`): HB decomposition and explicit four-long-factor limitation in the uniform setup.
- J. D. Lichtman, *Primes in arithmetic progressions to large moduli, and Goldbach beyond the square-root barrier*, local source `literature/lichtman_2309.08522_source.tar` (`primesAPGold2.tex`): rough support and HB/dispersion framework.
- J.-J. Huang and H. Li, *On a variant of the Elliott-Halberstam conjecture and the Goldbach conjecture*, primary TeX preserved at `outputs/G35/hl_v2_src/Huang-Li_CANT_2019_updated.tex`: singular-series initial sums / `S1` framework used by the parent route.
- Standard two-linear-form Selberg/Brun upper-sieve local calculation, independently audited in G57 against Vaughan's Selberg-sieve notes.

Task-local artifacts:

- `outputs/G93/TRACE.md`
- `outputs/G93/RESULT.md`
