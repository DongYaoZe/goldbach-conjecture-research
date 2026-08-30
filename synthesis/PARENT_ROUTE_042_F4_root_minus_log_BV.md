# Parent Route 042 — localized F4 has root-minus-log Bombieri–Vinogradov by binary-divisor + large-sieve splitting

Date: 2026-08-29

Status: **[candidate proved lemma; primitive-residue localized F4 root-minus-log range]**.

## 1. Statement

Let
\[
F_{4,\mathbf W}(n)
=\sum_{b_1b_2b_3b_4=n}
(\log b_1)\prod_{i=1}^4 W_i(b_i/N_i),
\qquad N_1N_2N_3N_4\asymp x,
\]
where the `W_i` are fixed smooth dyadic weights with polylogarithmic derivative losses allowed.  Then for every fixed `A>0` there is a fixed `B=B(A)>0` such that
\[
\boxed{
\sum_{q\le x^{1/2}(\log x)^{-B}}
\max_{(a,q)=1}
|\Delta(F_{4,\mathbf W};x,q,a)|
\ll_A \frac{x}{(\log x)^A}.
}
\tag{F4-BV}
\]
The same holds for any fixed finite linear combination of such cells and for the exact pure HB `F_4` after the usual fixed-polylog dyadic/smooth partition.

This does **not** yet assert the non-reduced-residue raw low-divisor term in Route041 is closed; see Section 6.

## 2. Sort the four lengths

Relabel the dyadic scales so that
\[
N_1\le N_2\le N_3\le N_4.
\]
Put
\[
U=N_1N_2,\qquad V=N_3N_4.
\]
Then
\[
U\le x^{1/2+o(1)},\qquad V\ge x^{1/2-o(1)},\qquad UV\asymp x.
\tag{1}
\]
The distinguished logarithm may be moved among the four variables by symmetry/partial summation at a fixed logarithmic cost, so its position is harmless below.

## 3. Range I: use Maynard's individual DoubleDivisor

Fix `b_1,b_2`.  For a reduced target residue `(a,q)=1`, if `(b_1b_2,q)>1`, both the progression contribution of this fixed pair and its reduced-residue mean vanish.  Otherwise invert `b_1b_2 (mod q)` and apply Maynard's individual binary-divisor lemma `lmm:DoubleDivisor` to the two remaining smooth interval variables `b_3,b_4`.

For
\[
q\le V^{2/3-\varepsilon}
\]
it gives, uniformly in the transformed primitive residue,
\[
E_q(b_1,b_2)
\ll_A \frac{V}{q(\log x)^A}.
\tag{2}
\]
Summing the fixed pair and its logarithmic weight costs only fixed powers of `log x`; equivalently
\[
\sum_{b_1\sim N_1}\sum_{b_2\sim N_2}
\frac{x}{b_1b_2}
\ll x(\log x)^{O(1)}.
\]
Then summing `1/q` costs another logarithm.  Thus Range I contributes
\[
\ll_A x(\log x)^{-A+O(1)}.
\tag{3}
\]
Sharp product/end-point conditions are removed by Maynard's standard partition/separation lemma, again at fixed polylogarithmic cost.

## 4. Range II: 2+2 character large sieve

It remains to consider dyadic modulus blocks `q\sim Q` with
\[
Q>V^{2/3-\varepsilon}.
\tag{4}
\]
Group the variables as
\[
A(u)=\sum_{b_1b_2=u}(\log b_1)W_1W_2,
\qquad
B(v)=\sum_{b_3b_4=v}W_3W_4.
\]
The localized divisor-coefficient second moments satisfy
\[
\sum_u|A(u)|^2\ll U(\log x)^C,
\qquad
\sum_v|B(v)|^2\ll V(\log x)^C
\tag{5}
\]
for an absolute fixed `C` depending only on the smooth decomposition.

For `(a,q)=1`, character orthogonality gives the centered discrepancy exactly as a sum over nonprincipal characters.  Taking the maximum over `a` costs nothing because `|\chi(a)|=1`.  After the standard primitive/imprimitive reduction (a fixed polylog loss), Cauchy and the multiplicative large sieve give
\[
\sum_{q\sim Q}\max_{(a,q)=1}|\Delta_q|
\ll
\frac{(\log x)^C}{Q}
\sqrt{(Q^2+U)U}\sqrt{(Q^2+V)V}.
\tag{6}
\]
Since `U\le V`, condition (4) implies `Q^2\gg V^{4/3-2\varepsilon}\gg U` for fixed sufficiently small `\varepsilon` and all relevant large `x` (the only potentially delicate endpoint `U\asymp V\asymp x^{1/2}` is even easier).

There are two subranges.

### IIa. `Q^2<V`

Using `Q^2\gg U`, (6) becomes
\[
\ll (\log x)^C\sqrt{xV}.
\tag{7}
\]
But (4) together with `Q\le x^{1/2}` implies
\[
V\le Q^{3/2+O(\varepsilon)}\le x^{3/4+O(\varepsilon)},
\]
so
\[
(7)\ll x^{7/8+O(\varepsilon)}(\log x)^C,
\tag{8}
\]
a fixed power saving.

### IIb. `Q^2\ge V`

Now (6) is
\[
\ll Q\sqrt{x}(\log x)^C.
\tag{9}
\]
For
\[
Q\le D:=x^{1/2}(\log x)^{-B}
\]
this is
\[
\ll x(\log x)^{-B+C}.
\tag{10}
\]
Summing `O(log x)` dyadic `Q`-blocks and choosing `B>B(A,C)` proves (F4-BV).

## 5. Consequence for the stable F4 theorem target

G62's safe missing input was a localized balanced-semiprime F4 discrepancy theorem at the root scale.  Route042 shows that the genuinely new part can be restricted to a root endpoint strip.  For every desired final log accuracy, all primitive-residue moduli
\[
q\le \frac{\sqrt x}{(\log x)^B}
\]
are already controlled with arbitrary log saving by published Maynard binary-divisor input plus the classical multiplicative large sieve.

Thus a future `Needed-F4` theorem need only address the remaining root-adjacent strip (and, in the original Route006 complementary variable, the polylogarithmically super-root side), rather than all `q\ll\sqrt x`.

## 6. Caveat: Route041 raw low-divisor term is not yet fully closed

Route041's exact raw complement contains
\[
\sum_{d\le\alpha}\mu(d)\log d
\sum_{m:\ d\mid m}\mu^2(m)F_4(N-m).
\]
Expanding `\mu^2(m)=\sum_{b^2\mid m}\mu(b)` produces moduli `[d,b^2]`; truncating `b` at a polylogarithmic bound keeps these moduli inside the root-minus-log range if `L` is chosen sufficiently large, and the `b`-tail is harmless by divisor-function mean bounds.

However `[d,b^2]` need not be coprime to `N`.  Unlike the original von-Mangoldt low-divisor term, a non-reduced F4 progression is not supported only on prime powers.  One must either:

1. extend (F4-BV) to arbitrary residues by a careful gcd/dilation decomposition with divisor-bounded local coefficients; or
2. keep the nonprimitive sectors coupled to the other HB effective-factor layers, where the original `Lambda` prime-power cancellation is available.

Until that bookkeeping is completed, Route042 should be cited as a **primitive-residue localized F4 root-minus-log theorem**, not as a proof that the whole raw low-divisor term of Route041 is evaluated.

## 7. Reproducibility / proof ingredients

Only standard exact inequalities are used:

- Maynard, `Uniform.tex`, individual `lmm:DoubleDivisor`, with arbitrary interval-restricted two divisor variables and `q\le X^{2/3-\varepsilon}`;
- character orthogonality on reduced residues;
- the classical multiplicative large sieve;
- standard localized divisor second moments `\sum_{n\sim X}\tau_C(n)^2\ll X(\log X)^{O_C(1)}`;
- fixed-polylog smoothing / partial summation.

No Lean/lake command is involved.
