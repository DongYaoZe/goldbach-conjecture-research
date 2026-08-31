# G554 PROVISIONAL — blind hostile large-cross-gcd audit

Date: 2026-08-31
Durable child: `goldbach-g554-260831`

## Blind fence

This provisional derivation was written before reading `outputs/G553/RESULT.md`, `outputs/G553/TRACE.md`, Route239, Route240, or any synthesis derived from G553. Inputs used were only `00_RESEARCH_PROTOCOL.md`, Route214/G501, and the independently available G540/G541 second-moment target.

## Provisional verdict

**PASS for the dyadic large-cross-gcd component.**

On the balanced I30 theorem-facing Type-II packet, after all hostile-certified Route214/G501 short/cofactor/twist reductions are frozen, write

\[
W_C=\sum_{l\asymp P^{1/2}}\sum_{m\asymp P^{1/2}}
\alpha_l\beta_m e_C(A\overline{lm}),
\qquad C\asymp P,
\]
with fixed adversarial numerator `A`, divisor-bounded coefficient arrays independent of `C`, and the physical modulus family enlarged only after the already-certified scalar/twist removal. The large-gcd claim concerns the opened second moment

\[
\sum_{C\asymp P}|W_C|^2.
\]

Put `n_i=l_i m_i`. On a dyadic off-diagonal component

\[
g=(n_1,n_2)\asymp G,
\qquad n_1\ne n_2,
\]
write

\[
n_1=g a,
\qquad n_2=g b,
\qquad (a,b)=1.
\]
Then

\[
L=[n_1,n_2]=gab\asymp P^2/G.
\]

For `(C,n_1n_2)=1`, additive reciprocity gives exactly

\[
\boxed{
 e_C\!\left(A(\overline{n_1}-\overline{n_2})\right)
 =e_L\!\left(A(a-b)\overline C\right)
 e\!\left(-\frac{A(a-b)}{CL}\right).
}
\tag{P1}
\]

The second factor is Archimedean-smooth. In the hostile-certified I30 packet one has `|A|<=P^{2+o(1)}`; since `|a-b|<<P/G`, `C~P`, and `L~P^2/G`,

\[
\frac{|A(a-b)|}{CL}\ll P^{o(1)},
\]
so every fixed normalized `C`-derivative costs only `P^{o(1)}`.

Let

\[
B=A(a-b),
\qquad D=(B,L).
\]
Smooth completion of the `C`-interval modulo `L`, retaining the exact unit condition `(C,L)=1`, and the standard Weil bound for the resulting Kloosterman sums give

\[
\boxed{
\sum_{C\asymp P\atop(C,L)=1}
V(C/P)e_L(B\overline C)e(-B/(CL))
\ll P^{o(1)}L^{1/2}D^{1/2}.
}
\tag{P2}
\]

No primitive-numerator assumption is made.

The key hostile point is to average `D^{1/2}` exactly rather than replace it by a worst-case factor. Since `(a,b)=1`,

\[
(a-b,ab)=1.
\]
Hence

\[
D=(A(a-b),gab)
\le (A,ab)\,(A(a-b),g).
\tag{P3}
\]

For fixed `g~G`, with `X=P/g`, coprimality of `a,b` gives

\[
(A,ab)=(A,a)(A,b),
\]
and divisor expansion yields

\[
\sum_{a,b\asymp X}(A,ab)^{1/2}
\ll X^2 P^{o(1)}.
\tag{P4}
\]

For the `g`-part use

\[
(A(a-b),g)^{1/2}
\le\sum_{r\mid g\atop r\mid A(a-b)}r^{1/2}.
\]
Write `r'=r/(r,A)`. The divisibility `r|A(a-b)` implies `r'|a-b`. Because this is the **off-diagonal** component `a!=b`, the number of pairs `a,b~X` with `r'|a-b` is

\[
\ll X^2/r'
\]
with no `+X` floor term: if `r'` exceeds the interval diameter there are no nonzero differences divisible by `r'`. Summing first over `g~G` divisible by `r` gives

\[
\sum_{g\asymp G}\sum_{a,b\asymp P/g}
(A(a-b),g)^{1/2}
\ll
\frac{P^2}{G}P^{o(1)}
\sum_{r\ll G}\frac{(r,A)}{r^{3/2}}.
\]
But

\[
\sum_{r\ge1}\frac{(r,A)}{r^{3/2}}
\le
\sum_{d\mid A}\frac{\varphi(d)}{d^{3/2}}
\sum_{s\ge1}s^{-3/2}
\ll \sum_{d\mid A}d^{-1/2}
\ll P^{o(1)}.
\tag{P5}
\]

Combining the two fixed-`A` gcd factors by divisor expansion/Cauchy at only divisor-function cost gives the weighted pair ledger

\[
\boxed{
\sum_{\substack{n_1,n_2\asymp P\\(n_1,n_2)\asymp G\\n_1\ne n_2}}
|\gamma_{n_1}\gamma_{n_2}|\,(B,L)^{1/2}
\ll \frac{P^{2+o(1)}}{G},
}
\tag{P6}
\]
where

\[
\gamma_n=\sum_{lm=n}\alpha_l\beta_m,
\qquad |\gamma_n|\le P^{o(1)}
\]
by divisor-bounded coefficients and the internal product representation multiplicity.

Since `L^{1/2}\asymp P/G^{1/2}`, (P2) and (P6) imply

\[
\boxed{
M_G^{\rm off}
\ll P^{3+o(1)}G^{-3/2}.
}
\tag{P7}
\]

Therefore for every fixed `eps>0`, the dyadic family

\[
G\ge P^{1/6+\varepsilon}
\]
satisfies

\[
M_G^{\rm off}
\ll P^{11/4-3\varepsilon/2+o(1)},
\]
which beats the G540/G541 sufficient second-moment threshold `P^{11/4-delta}`. Summing dyadic `G` costs only `P^{o(1)}`.

## Audits / guardrails

1. **Diagonal.** `n_1=n_2` is removed before the no-floor congruence count. Its whole second-moment contribution is `P^{2+o(1)}`, as in G540, and is harmless.
2. **Coprimality.** Original inverses require `(C,n_1n_2)=1`, equivalent to `(C,L)=1`; the completed Kloosterman sums are over units modulo `L`. No nonunit completion term is inserted.
3. **Fixed numerator gcd.** No assumption `(A,L)=1` or `(B,L)=1` is used. The Weil gcd factor is paid in the averaged ledger (P3)--(P6).
4. **Archimedean reciprocity factor.** Its normalized derivatives are `P^{o(1)}` from `|A|<=P^{2+o(1)}` and the exact `G` geometry.
5. **Internal `lm` multiplicity.** Compression to `n=lm` costs only divisor-function factors `P^{o(1)}`. This is legal for this positive large-gcd component estimate; no claim is made that compression can solve the remaining small-gcd family.
6. **Physical-modulus enlargement.** After Route214/G501 has frozen short parameters and removed modulus scalars/twists, the physical `C` map is injective and the positive square may be enlarged to all integer `C~P`. The large-gcd lemma is applied after this legal enlargement.
7. **Prime powers / principal / zero / nonprimitive layers.** This lemma acts only on the already-isolated balanced off-zero Type-II packet. It does not reclassify or absorb the separately audited Route214/G501 exceptional layers.
8. **Signs.** The arbitrary divisor-bounded Type-II arrays are retained through the `C`-oscillation. Absolute values are taken only after the reciprocal `C` sum is estimated; no false Möbius/kappa cancellation is asserted.

## Scope

The result deletes only the dyadic **large cross-product gcd** portion of the G540/G541 second moment. The small-gcd range

\[
G<P^{1/6+\varepsilon}
\]
remains a separate obstruction. This is not a proof of the whole `P^{11/4-delta}` second moment, not an I30 deletion, and not a Goldbach proof.

**Goldbach remains OPEN.**
