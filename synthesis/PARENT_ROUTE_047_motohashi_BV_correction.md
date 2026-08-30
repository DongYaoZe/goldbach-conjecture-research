# Parent Route 047 — Motohashi root-minus-log BV correction and the stable-tail sign

Date: 2026-08-29

Status: **[primary-source correction + exact sign lemma; low-divisor transfer with reflected squarefree weight reduced to standard square-divisor truncation]**.

This route explicitly **withdraws the negative theorem claim in Route044**.  Route044 confused the fixed-power exponent-of-distribution convention used in later tables with the classical root-minus-polylog Bombieri--Vinogradov endpoint.

## 1. Motohashi's actual property (C)

Motohashi (1976), *An Induction Principle for the Generalization of Bombieri's Prime Number Theorem*, defines property (C) as
\[
\sum_{q<x^{1/2}(\log x)^{-B}}
\max_{y<x}\max_{(q,l)=1}|E(y;q,l;f)|
=O_A(x(\log x)^{-A}),
\tag{C}
\]
where `B=B(A)` may be taken sufficiently large.  Theorem 1 states that if `f,g` satisfy his growth, Siegel--Walfisz, and (C) properties, then their Dirichlet convolution does also.  He then explicitly notes that `f=1` has the three properties, so induction gives the analogue of Bombieri's theorem for every `tau_k`.

Nguyen's later introduction likewise states that analogues of the classical root-minus-log BV formula are known for every `tau_k`.  Thus the statement in Route044 that no generic `tau_4` root-minus-log theorem exists is **refuted/withdrawn**.  What remains open in Nguyen's fixed-power tables is reaching a literal fixed exponent `theta>=1/2`, a different quantifier.

## 2. The stable pure tail and the sign in the actual S2 functional

Route045 proves
\[
G(n):=\sum_{s\ge4}(-1)^{s-1}F_s(n)=-(\Lambda*H^{*3})(n).
\]
Put
\[
Q:=\Lambda*H^{*3}\ge0,
\qquad G=-Q.
\]
For any component `f` of the reflected prime weight, the Route006 high-divisor functional is
\[
S_2[f]
=\sum_{n<N}f(n)\mu^2(m)
\sum_{d\mid m,d>\alpha}\mu(d)\log(1/d)
=-\sum_{n<N}f(n)\mu^2(m)C_\alpha(m),
\tag{1}
\]
where `m=N-n` and
\[
C_\alpha(m)=\sum_{d\mid m,d>\alpha}\mu(d)\log d.
\]
Therefore the stable tail contributes
\[
\boxed{
S_{2,\mathrm{st}}
=+\sum_{n<N}Q(n)\mu^2(m)C_\alpha(m).
}
\tag{2}
\]
Using
\[
C_\alpha(m)=-\Lambda(m)-\sum_{d\mid m,d\le\alpha}\mu(d)\log d,
\]
we get the exact complement identity
\[
\boxed{
S_{2,\mathrm{st}}
=-\sum_{p<N}(\log p)Q(N-p)
-\sum_{d\le\alpha}\mu(d)\log d
 \sum_{m<N,d\mid m}\mu^2(m)Q(N-m).
}
\tag{3}
\]
Thus the prime--triple-divisor term is **non-positive**.  The fleeting parent idea that the stable tail becomes automatically favorable after complementing had one missing minus sign and is withdrawn.

## 3. Motohashi applies to Q

`Lambda` has the classical growth, Siegel--Walfisz, and BV property (C).  The constant-one function has them, hence so does `H=1_{n>1}=1-delta_1`.  By Motohashi convolution closure,
\[
Q=\Lambda*H^{*3}
\]
has property (C), with arbitrary logarithmic saving and the maximal `y` uniformity required for localized interval endpoints.

## 4. Reflected squarefree factor in the low-d term

The low-divisor term in (3) is not literally an unweighted Q progression because of `mu^2(N-n)`.  Expand
\[
\mu^2(N-n)=\sum_{b^2\mid N-n}\mu(b).
\]
For `b\le B=(\log N)^J`, fixed `d,b` force
\[
n\equiv N\pmod{[d,b^2]}.
\]
If
\[
\alpha=\sqrt N/(\log N)^L
\]
and `L` is chosen larger than `2J+B_Q(A')`, all these moduli satisfy Motohashi's property-(C) range for `Q`.  The number of `(d,b)` representations of a given lcm and the factor `log d` cost only fixed divisor/polylog powers, absorbed by choosing the property-(C) accuracy `A'` sufficiently large.

For `b>B`, the same square-divisor tail argument used in the Route006/Huang--Li low-divisor analysis applies to the divisor-bounded weight `Q(n)`: `Q(n)<= (log n) tau_4(n)`, its fixed second moments are `N(log N)^{O(1)}`, and the large-square-divisor incidence has a `B^{-c}` saving after Cauchy/divisor switching.  Taking `J` sufficiently large therefore makes the tail `O_A(N/log^A N)`.

Consequently the low-d term in (3) is reducible to Motohashi (C) plus standard square-divisor-tail bookkeeping and is **not** a new tau4 endpoint obstruction.  A separate hostile audit should verify the exact chosen powers, but the theorem-interface obstruction asserted in Route044 is gone.

## 5. Correct remaining stable-tail problem

Modulo that low-d transfer,
\[
\boxed{
S_{2,\mathrm{st}}
=-\sum_{p<N}(\log p)(\Lambda*H^{*3})(N-p)
+O_A(N/log^A N).
}
\tag{4}
\]
This is a negative fixed-reflection prime--triple-divisor correlation.  It is generally large and cannot be estimated in isolation by an absolute small-o argument without destroying its cancellation with the lower effective-factor layers.  Summing the entire pure expansion simply reconstructs `Lambda` and becomes circular.

The useful next question is therefore not an F4-only BV theorem.  It is whether a finite Bonferroni/effective-factor partial sum can be combined with (C) and the sign of the prime-complement term to give a genuine lower bound before the full prime detector is reconstructed.

No Goldbach conclusion follows here.


## CORRECTION TO SECTIONS 4--5 (2026-08-29)
Motohashi (C) controls the AP discrepancy, not the AP main term. The low-d complement is generally main-order. The statement reducing S2_stable to the raw negative prime--triple-divisor correlation plus o(.) is withdrawn. Correct form: low-d = explicit Motohashi coprime main + arbitrary-log-saving error; see Route048.
