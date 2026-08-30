# G231 RESULT — hostile audit of Route105 small-prime-radical / Rankin boundary decomposition

Date: 2026-08-30  
Durable child: `goldbach-g231-260830`

## Verdict

**PASS on the Route105 algebra and reciprocal Rankin lemma, with a major scope repair on fixed-N insertion.**

The exact identities

\[
s_R(m)=\prod_{p\mid m,\,p\le R}p,
\qquad
M_R(m)=B_R(s_R(m)),
\qquad
B_R(s)=\sum_{d\mid s,\,d\le R}\mu(d)
\]

are correct, including all repeated-prime cases. The canonical factorization

\[
m=s\,h\,u
\]

with squarefree R-smooth `s`, repeated-small-prime factor `h`, and R-rough `u` is unique. Route105 is fully compatible with the corrected radicalized Route102 recursion.

The quantitative reciprocal claims also survive. In particular, with

\[
\delta=\frac1{2\log(2R)},
\]

one has the robust h-inclusive tail

\[
\boxed{
\sum_{\substack{s>S\\s\ {m sf},\ P^+(s)\le R}}
\frac{|B_R(s)|}{s}
\prod_{p\mid s}(1-p^{-1})^{-1}
\ll
S^{-\delta}(\log R)^6.
}
\tag{G231.1}
\]

For

\[
R=\exp((\log\log(3N))^3),
\qquad \ell=\log\log(3N),
\qquad S=R^{C_A\ell},
\]

this gives

\[
\boxed{
T_h(S)\ll \ell^{18}e^{-C_A\ell/4}.
}
\tag{G231.2}
\]

Thus for every fixed `A`, taking `C_A` sufficiently large gives arbitrary-log reciprocal decay. A crude explicit asymptotic choice `C_A=4(A+3)` suffices for the bare tail; fixed additional `(log N)^J` losses can be absorbed by replacing this with `4(A+J+3)`.

However, Route105's reciprocal tail is **not** permission to insert a `1/s` factor into an arbitrary fixed-N Route102/106 kernel. The `1/s` must be produced by the actual order of summation. This distinction is decisive.

Two legal applications are certified here:

1. the **centered Route102 kernel** has a genuine `1/m` factor after summing its prime-power quotient, so its large-small-radical tail is arbitrarily logarithmically small;
2. the **ordinary two-outer Route102 kernel** admits the same `exp(O_A(ell^4))` radical truncation on long-quotient blocks where the relevant quotient length is at least `R`.

The global ordinary short-quotient endpoint is **not** covered by this reciprocal lemma alone. Route105 therefore supplies a real truncation tool, but not a complete fixed-N kernel estimate.

Goldbach remains **OPEN**.

---

## 1. Exact algebra and support

Only squarefree divisors have nonzero Möbius weight. Hence a divisor `d<=R` contributing to `M_R(m)` uses only primes `<=R`, and is exactly a divisor of `s_R(m)`. Conversely every `d|s_R(m)` with `d<=R` contributes to `M_R(m)`. Therefore

\[
\boxed{M_R(m)=B_R(s_R(m))}
\tag{G231.3}
\]

for every integer `m>=1` and real cutoff `R>=1`.

Writing `s=s_R(m)` gives the exact trichotomy:

\[
\boxed{
M_R(m)=
\begin{cases}
1,&s=1,\\
0,&1<s\le R,\\
B_R(s),&s>R.
\end{cases}}
\tag{G231.4}
\]

The last branch does not assert `B_R(s)\ne0`; it only identifies the sole non-rough region where nonzero support can occur.

This yields Route105's exact indicator form

\[
M_R(m)=1_{s_R(m)=1}+1_{s_R(m)>R}B_R(s_R(m)).
\tag{G231.5}
\]

## 2. Repeated primes and unique m=s h u

For

\[
m=\prod_p p^{v_p(m)},
\]

define

\[
s=\prod_{p\mid m,\,p\le R}p,
\qquad
h=\prod_{p\mid s}p^{v_p(m)-1},
\qquad
u=\prod_{p\mid m,\,p>R}p^{v_p(m)}.
\]

Then uniquely

\[
\boxed{m=s h u.}
\tag{G231.6}
\]

Here `s` is squarefree and R-smooth, every prime of `h` already divides `s`, and `u` is R-rough. The factors `s` and `h` are deliberately not coprime.

Since exponents are invisible to Möbius-supported low divisors,

\[
\boxed{M_R(shu)=B_R(s).}
\tag{G231.7}
\]

This immediately includes G226's high-prime invariance: multiplying by any R-rough factor leaves `M_R` unchanged.

## 3. Compatibility with corrected Route102 recursion

Because only squarefree divisors contribute,

\[
M_R(m)=M_R(\operatorname{rad}m).
\tag{G231.8}
\]

Let `D=rad(m)` and `p|D`. Splitting the squarefree divisors of `D` according to whether they contain `p` gives

\[
\boxed{
M_R(m)=M_R(D/p)-M_{R/p}(D/p).
}
\tag{G231.9}
\]

This is exactly the repetition-safe Route102 recursion. The naive formula on `m/p` when `p^2|m` is false, as G225 already found. Route105 therefore agrees with the corrected radicalized Route102 structure rather than replacing it.

## 4. Reciprocal mass

For squarefree `s`,

\[
|B_R(s)|\le2^{\omega(s)}.
\]

Hence

\[
\sum_{s\ {m sf},\,P^+(s)\le R}\frac{|B_R(s)|}{s}
\le
\prod_{p\le R}\left(1+\frac2p\right)
\ll(\log R)^2.
\tag{G231.10}
\]

So Route105's unspecified polylogarithmic exponent is valid.

With

\[
\delta=\frac1{2\log(2R)},
\]

we have `p^delta<sqrt(e)<2` for all `p<=R`. Rankin therefore yields

\[
\sum_{s>S}\frac{|B_R(s)|}{s}
\ll
S^{-\delta}\prod_{p\le R}(1+2p^{-1+\delta})
\ll
S^{-\delta}(\log R)^4.
\tag{G231.11}
\]

## 5. Repeated-small-prime h factor

For fixed squarefree `s`,

\[
\sum_{p\mid h\Rightarrow p\mid s}\frac1h
=\prod_{p\mid s}(1-p^{-1})^{-1}.
\tag{G231.12}
\]

Thus

\[
\sum_s\frac{|B_R(s)|}{s}\prod_{p\mid s}(1-p^{-1})^{-1}
\le
\prod_{p\le R}\left(1+\frac2{p-1}\right)
\ll(\log R)^{O(1)}.
\tag{G231.13}
\]

After Rankin,

\[
T_h(S)
\le
S^{-\delta}
\prod_{p\le R}\left(1+\frac{2p^\delta}{p-1}\right).
\]

For `p>=3`, the local increment is at most `6/p`; `p=2` contributes an absolute constant. Therefore

\[
\boxed{T_h(S)\ll S^{-\delta}(\log R)^6.}
\tag{G231.14}
\]

This proves that repeated powers are harmless **only in a reciprocal-weighted context**. There is no corresponding claim for an unweighted `h` sum.

## 6. Constants for R=exp(ell^3)

Let

\[
\ell=\log\log(3N),
\qquad R=e^{\ell^3}.
\]

For `R>=2`,

\[
\delta\log R=\frac{\log R}{2\log(2R)}\ge\frac14.
\]

If

\[
S=R^{C_A\ell},
\]

then

\[
S^{-\delta}\le e^{-C_A\ell/4}.
\]

Together with `(log R)^6=ell^18`, this proves (G231.2). Since every fixed power of `ell` is eventually smaller than `e^{3ell}`, the crude choice

\[
\boxed{C_A=4(A+3)}
\tag{G231.15}
\]

is asymptotically sufficient for the bare tail `T_h(S)<<_A(log N)^{-A}`. If the kernel analysis introduces a fixed extra loss `(log N)^J`, one may take `C_A=4(A+J+3)`.

No effective numerical `N_0(A)` is claimed.

## 7. Exact hypothesis for a usable Route105 truncation

The legal abstract statement is:

> If, after summing the actual fixed-N constraints in a justified order, the contribution attached to a radical `s` is majorized by
> \[
> \frac{Z_N}{s}\prod_{p\mid s}(1-p^{-1})^{-1},
> \]
> with only allowable fixed-logarithmic losses in `Z_N`, then the range `s>R^{C_A\ell}` is negligible by (G231.14).

A genuine `1/m` factor for `m=shu` is sufficient, because summing `h` and `u` harmonically produces this envelope up to fixed logarithmic factors.

What is **not** legal is to see `M_R(m)=B_R(s_R(m))` and then replace the fixed-N kernel coefficient by `|B_R(s)|/s` without deriving the reciprocal factor.

## 8. Centered Route102 kernel: valid global tail truncation

Route102's centered term is

\[
E_R(N)
=-\sum_{m>1}M_R(m)
\sum_{mr+y=N,\,y>R}\Lambda(r)\mu(y).
\tag{G231.16}
\]

For fixed `m`,

\[
\left|\sum_{mr+y=N}\Lambda(r)\mu(y)\right|
\le\sum_{r\le N/m}\Lambda(r)
\le\frac Nm\log N.
\tag{G231.17}
\]

The reciprocal factor is therefore real and comes from the actual equation.

Using `m=shu`,

\[
\sum_{m\le N,\,s_R(m)>S}\frac{|M_R(m)|}{m}
\le
(1+\log N)T_h(S).
\tag{G231.18}
\]

Hence

\[
\boxed{
|E_R^{>S}(N)|
\ll N(\log N)^2T_h(S).
}
\tag{G231.19}
\]

Therefore, for every fixed `A`, a sufficiently large `C_A` gives

\[
\boxed{
|E_R^{>R^{C_A\ell}}(N)|
\ll_A \frac{N}{(\log N)^A}.
}
\tag{G231.20}
\]

This is a genuine new usable truncation statement. It does not estimate the remaining centered kernel with `s_R(m)<=R^{C_Aell}`.

## 9. Ordinary Route102 kernel: direct reciprocal insertion is false as a method

The ordinary packet is

\[
H_R^{(0)}(N)=
\sum_{m_1,m_2>1}M_R(m_1)M_R(m_2)
\sum_{m_1r+m_2s=N}\Lambda(r)\Lambda(s).
\tag{G231.21}
\]

The inner lattice sum has no literal factor `1/s_R(m_i)`. Its elementary pointwise lattice count is only

\[
\#\{r,s:m_1r+m_2s=N\}
\ll \frac{N(m_1,m_2)}{m_1m_2}+1.
\tag{G231.22}
\]

The `+1` is the short-quotient endpoint and prevents a global termwise reciprocal insertion.

Thus Route105's (G231.14) cannot be substituted directly into (G231.21).

## 10. Ordinary kernel: legal long-quotient truncation

There is a partial positive result. Fix `m_1`, and put

\[
X=\left\lfloor\frac{N-1}{m_1}\right\rfloor.
\]

After taking absolute values only on the tail being discarded, expand

\[
|M_R(m_2)|\le\sum_{d\mid m_2,\,d\le R}1.
\]

For `t=N-m_1r`, the opposite side satisfies

\[
\sum_{m_2\mid t}|M_R(m_2)|\Lambda(t/m_2)
\le
(\log N)D_R(t),
\tag{G231.23}
\]

where `D_R(t)=#{d<=R:d|t}`. This uses exactly

\[
\sum_{e\mid n}\Lambda(n/e)=\log n.
\]

If

\[
\boxed{X\ge R,}
\tag{G231.24}
\]

then for every `d<=R`, the congruence `m_1r=N (mod d)` has at most `2X(m_1,d)/d` solutions. Hence

\[
\sum_{r\le X}D_R(N-m_1r)
\le2X C_R(m_1),
\qquad
C_R(m)=\sum_{d\le R}\frac{(m,d)}d.
\tag{G231.25}
\]

For `m=shu`,

\[
C_R(sh)
\le(1+\log R)
\prod_{p^e\parallel sh}[1+e(1-1/p)].
\tag{G231.26}
\]

The repeated-power harmonic sum is exactly

\[
\sum_h\frac1h
\prod_{p^e\parallel sh}[1+e(1-1/p)]
=
\prod_{p\mid s}\frac{2p}{p-1}.
\tag{G231.27}
\]

After `|B_R(s)|<=2^{omega(s)}` and Rankin, the relevant shifted Euler product is

\[
\prod_{p\le R}\left(1+\frac{4p^\delta}{p-1}\right)
\ll(\log R)^{12}.
\tag{G231.28}
\]

Therefore, on long-quotient blocks satisfying (G231.24), the one-sided radical tail is

\[
\boxed{
\ll N(\log N)^3(\log R)^{13}S^{-\delta}.
}
\tag{G231.29}
\]

Thus `S=R^{C_Aell}=exp(O_A(ell^4))` is a legal arbitrary-log truncation there after enlarging `C_A`.

## 11. Short-quotient endpoint is not covered

If `X<R`, the congruence count contains an unavoidable elementary `+1` per `d`, giving a raw `O(R)` loss in this method. Since

\[
R=e^{\ell^3}
\]

while the advertised tail only gives

\[
S^{-\delta}=e^{-\Theta(C_A\ell)},
\]

no fixed `C_A` can absorb an `R` loss.

Therefore the full ordinary fixed-N kernel does **not** follow from Route105's `exp(O_A(ell^4))` reciprocal tail alone. The short-quotient endpoint needs a separate argument, stronger averaging, or a coarser still-subpower cutoff. For example, paying an explicit `R^c` loss would require `K` of order `ell^3`, corresponding to a much larger `S=exp(O(ell^6))`.

## 12. Route105 versus Route106 / G221

The two support decompositions are compatible but not termwise identical.

- Route105 decomposes the **Route102 convolution variable** `m` by its small-prime radical.
- Route106 decomposes a **high Möbius divisor** `c|rad(y)` in the direct divisor-cube formula for `Q_R(y)` into cutoff-crossing incidences.

A macroscopic Route106 crossing has

\[
c=pm,\qquad m\le R<pm,
\]

with the crossing prime `p>R`. If `1<m<=R`, then as an `M_R` argument

\[
s_R(c)=m\le R,
\qquad M_R(c)=0.
\]

Yet the Route106 crossing is a genuine term in its different representation of `Q_R(y)`. This is not a contradiction; it proves that the variables must not be identified.

The correct relationship is only after full recombination:

\[
\text{Route102: }Q_R=\Lambda-M_R*\Lambda,
\]

Route105 gives support anatomy of `M_R`, while Route106/G221 gives cutoff-crossing anatomy of `Q_R` itself.

Route105 is therefore neither contradicted by nor a replacement for Route106.

## 13. Compatibility with G226 / Route103

G226's hostile facts remain intact:

- `M_R=1` on all R-rough integers is exactly Route105's `s_R=1` branch;
- the linear-scale second moment is compatible with a reciprocal weighted tail;
- giant-prime invariance follows from `s_R(pu)=s_R(u)`.

Thus Route105 does **not** neutralize G226's warning that Cauchy/absolute values destroy the main signed `M_R` cancellation.

Likewise Route103's tiny complete first moment is an unweighted signed cancellation statement. Route105's absolute reciprocal tail cannot replace it unless the actual summation first supplies the needed reciprocal density.

## 14. Independent checker

The parent checker was rerun and passed, but it only tests `M=B(s_R)` and the first two support branches.

A new independent checker was written at

`outputs/G231/independent_check.py`.

It does not import the parent checker and uses formal prime-log vectors for exact `Q_R` comparisons. It verifies:

- `M_R=B_R(s_R)`;
- full support trichotomy;
- canonical `m=s h u` and repeated powers;
- radicalized Route102 recursion;
- direct `Q_R` = Route102 `M_R*Lambda` form;
- Route105 rough/boundary split;
- Route106 two-toggle compatibility;
- R-rough collar;
- noninteger cutoffs;
- finite complete-smooth-set Rankin inequalities.

Preserved output:

`G231 independent exact identities: PASS (9900 (R,n) pairs)`

`Finite complete-smooth-set Rankin diagnostics: PASS (20 cases)`.

## Final classification

- `M_R(m)=B_R(s_R(m))`: **EXACT / PROVED**.
- rough / complete-small-radical / threshold-crossing trichotomy: **EXACT / PROVED**, with the caveat that `s>R` need not imply nonzero `B_R(s)`.
- unique `m=s h u`: **EXACT / PROVED**.
- repeated-prime handling: **EXACT / PROVED**.
- compatibility with radicalized Route102 recursion: **EXACT / PROVED**.
- reciprocal mass `sum |B_R(s)|/s << (log R)^C`: **PROVED**.
- shifted Rankin product at `delta=1/(2log(2R))`: **PROVED**.
- h-inclusive reciprocal tail: **PROVED**, e.g. (G231.14).
- tail beyond `s>R^{C_A loglog(3N)}` arbitrary-log at `R=exp(ell^3)`: **PROVED**.
- direct insertion of this reciprocal tail into an arbitrary fixed-N kernel: **NOT VALID**.
- centered Route102 large-radical truncation at `exp(O_A(ell^4))`: **PROVED**.
- ordinary Route102 long-quotient-block large-radical truncation at `exp(O_A(ell^4))`: **PROVED**.
- global ordinary short-quotient endpoint from Route105 alone: **OPEN / NOT PROVED**.
- Route105 threshold-radical support = Route106 cutoff-crossing support: **FALSE identification**; the decompositions use different variables.
- Goldbach conjecture: **OPEN**.

## Bottom line

Route105 is a sound structural and reciprocal-tail lemma, and its repeated-prime Euler factors are harmless under genuine reciprocal weighting. The most important correction is methodological: **the reciprocal weight must be earned from the actual fixed-N summation.**

That requirement is met globally for the centered Route102 kernel and on ordinary long-quotient blocks, but not by the elementary argument at the ordinary short-quotient endpoint. Hence Route105 gives a useful subpower radical truncation tool without closing the remaining fixed-N prime correlation problem.
