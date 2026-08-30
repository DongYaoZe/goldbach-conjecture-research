# G503 RESULT — hostile primary-source audit of G486 positive-cofactor Irving proof

Date: 2026-08-31
Durable child: `goldbach-g503-260830`

## Verdict

**REPAIR — G486 is mathematically valid, but its advertised `(beta,rho)` region is not maximal for the source-level Irving/Vaughan cofactor insertion.**

The independent source-first audit finds that G486 makes two legal but avoidable dense-support enlargements after inserting the fixed residual cofactor `r`. If the sparse `r`-multiple support is retained inside Irving's actual proofs of Lemmas 3.2 and 3.4, the same mechanism proves the strictly larger fixed-power component region

\[
\boxed{
\frac9{16}<\beta<\frac47,
\qquad
0\le \rho<\frac{4-7\beta}{2}.
}
\tag{503.1}
\]

By contrast, G486's

\[
0\le \rho<\frac{4-7\beta}{6}
\]

is a genuine valid subregion. The repair is a correctness-preserving strengthening, not a refutation.

At the lower wall `beta downarrow 9/16`, the source-legal residual ceiling is

\[
\boxed{\rho<1/32,}
\]

rather than G486's `rho<1/96`.

This is only a Route205/213 off-zero component theorem. Equality/moving collars, the remaining larger-residual core, whole U1, and Goldbach remain open.

## Independence and primary-source gate

Before reading either G486 file, G503 independently inspected A. J. Irving, *Average Bounds for Kloosterman Sums Over Primes*, arXiv:1301.6372v2 (2013), including:

- Theorem 1.3 and its full Vaughan proof;
- Lemma 3.2 and its proof;
- Lemma 3.4 and its proof;
- the prime-power subtraction and partial-summation passage.

Local primary copies inspected:

- PDF SHA-256 `e33ce581863d13081bde2f7da03b3e798c237dca9c553c7710b917c96f8eb810`;
- author TeX SHA-256 `23b836b587bc53733baa04a97f37615cf9c96ad5095e58e7e00642f9ca2f4c8e`.

The independent pre-G486 derivation was frozen read-only as `PROVISIONAL.md` before unblinding, SHA-256

`4b4d1d2cbac39214b077b378ca76b179bce638d397b59c8f9a09be6133c104bb`.

Only after that freeze were `outputs/G486/RESULT.md` and `TRACE.md` read.

## 1. Exact Irving interfaces

Irving Theorem 1.3 is a **fixed positive integer numerator** theorem. In source notation,

\[
\sum_{q\sim Q}|S_q(a;x)|
\ll_\epsilon
\left(1+\frac{a}{xQ}\right)^{1/2}
\left(Q^{1/2}x^{11/8}+Q^{7/6}x^{2/3}\right)(aQ)^\epsilon,
\]

for

\[
Q^{1/2}\le x\le Q^{4/3}.
\]

Two proof interfaces matter here:

1. Lemma 3.2 permits arbitrary bounded Type-II coefficient sequences and does **not** require the fixed numerator to be primitive modulo every theorem modulus.
2. Lemma 3.4 is genuinely Type I: the long-variable coefficient must remain literally `beta_m=1`.

The second point determines where a fixed cofactor may be placed without changing the Type-I architecture.

## 2. Fixed-cofactor Type II with sparse support retained

For fixed `r>=1`, a fixed numerator `A>0`, and `LM~X`, consider

\[
W_{r,A,q}
=
\sum_{l\sim L,m\sim M\atop (rlm,q)=1}
\alpha_l\beta_m
 e_q(A\overline{rlm}),
\qquad |\alpha_l|,|\beta_m|\le1.
\]

Rerun Irving Lemma 3.2 literally. After fixing `l`, applying Cauchy, expanding in `m_1,m_2`, and using additive reciprocity, Irving's short Kloosterman modulus becomes

\[
c=rlm_1m_2.
\]

The diagonal is unchanged. The Weil square-root branch picks up only `r^{1/2}` before the final square root, hence `r^{1/4}` in the final bilinear estimate. The gcd average

\[
\sum_{m_1\sim M}\sum_{0<h\ll M}(h,rlm_1^2)
\]

costs only a divisor/subpower factor.

Thus the actual proof gives

\[
\boxed{
\sum_{q\sim Q}|W_{r,A,q}|
\ll_\epsilon
\left(1+\frac{A}{rXQ}\right)^{1/2}
\left(
QLM^{1/2}
+Q^{1/2}r^{1/4}L^{5/4}M^{3/2}
\right)(ArQ)^\epsilon.
}
\tag{503.2}
\]

In particular, the first Type-II branch has **no fixed positive power of `r`**.

The case `rLM^2>=Q^2` needs no extra source hypothesis: there the trivial bilinear estimate is already dominated by the second term in (503.2), since the ratio is `(rLM^2/Q^2)^{1/4}>=1`.

## 3. Type I and the `beta_m=1` guardrail

For Type I, do not put `r` into the coefficient-free long variable as a sparse coefficient. Keep the original short Vaughan variable `l` and write

\[
e_q(A\overline{rlm}).
\]

For each fixed `l`, the inner `m`-sum is exactly Irving's Lemma 3.4 short Kloosterman sum, now with numerator `A\overline{rl}`. Since `(rl,q)=1`,

\[
(A\overline{rl},q)=(A,q).
\]

Therefore the source proof gives

\[
\boxed{
\sum_{q\sim Q}|W^I_{r,A,q}|
\ll_\epsilon
(LM+Q^{3/2}L)(ArQ)^\epsilon,
}
\tag{503.3}
\]

with **no fixed-power `r` loss** and with the long-variable coefficient still literally `1`.

Equivalently, if one formally writes `l'=rl`, the coefficient on `l'` is nonzero only at multiples of `r`. Irving's proof sums the actual support, containing `~L` values. Replacing that support by every integer in an interval of length `~rL` is permitted but loses a factor `r` unnecessarily.

## 4. Numerator gcds, conductor, and admissible Vaughan cutoff

If `g=(A,r)`, then for theorem moduli coprime to `r`,

\[
A\overline{rlm}
\equiv
(A/g)\overline{(r/g)lm}\pmod q.
\]

Thus common factors of `A` and `r` cancel exactly before Irving's argument. Irving's own final gcd decomposition handles the remaining common factors with `l,m`, costing only `(Ar)^epsilon`-type divisor losses.

The Route205/213 material numerator satisfies

\[
|A|\ll rXQ(\log N)^C,
\]

so the conductor factor

\[
\left(1+\frac{|A|}{rXQ}\right)^{1/2}
\]

is uniformly subpower.

Orient Type II with `L>=sqrt(X)`. Combining (503.2) and (503.3), the same source-optimal cutoff as Irving is

\[
\boxed{U=Q^{-1/3}X^{2/3}.}
\tag{503.4}
\]

It obeys `1<=U<=X^(1/3)` whenever `X>=Q^(1/2)`. In the Route213 strip,

\[
X=N^{1/2-\rho},
\qquad Q=N^\beta,
\qquad \rho\le2\beta-1,
\]

and `beta<7/12<3/5`, so the source range `X>=Q^(1/2)` is automatic with fixed margin on compact cells.

The resulting fixed-residual prime bound is

\[
\boxed{
\sum_{q\sim Q}|S_{q,r}(A;X)|
\ll
\left(1+\frac{|A|}{rXQ}\right)^{1/2}
\left(
Q^{7/6}X^{2/3}
+Q^{1/2}r^{1/4}X^{11/8}
+X
\right)N^{o(1)}.
}
\tag{503.5}
\]

## 5. Residual-family restoration and exponent ledger

Insert the Route205/213 scales

\[
Q=N^\beta,
\qquad r\asymp R=N^\rho,
\qquad X=N^{1/2-\rho}.
\]

The giant-prime/residual representation is unique. G503 claims no cancellation in `mu(r)`; restore the residual family absolutely, costing exactly `R=N^{rho+o(1)}`.

The three restored powers from (503.5) are

\[
\boxed{F_1=\frac76\beta+\frac13+\frac\rho3,}
\tag{503.6}
\]

\[
\boxed{F_2=\frac12\beta+\frac{11}{16}-\frac\rho8,}
\tag{503.7}
\]

and

\[
\boxed{F_3=\frac12.}
\tag{503.8}
\]

For `beta<7/12`, both `F_2` and `F_3` are uniformly below `1`. The only binding condition is

\[
F_1<1
\iff
\boxed{7\beta+2\rho<4.}
\]

Hence, within this exact Irving/Vaughan positive-cofactor mechanism, the maximal explicit strict fixed-power polygon is (503.1).

The Route213 ambient ceiling `rho<=2beta-1` is weaker everywhere in this polygon.

## 6. Exact comparison with G486

G486 is not invalid. It performs two legal enlargements:

- Type II: set `m'=rm`, regard the sparse coefficient supported on multiples of `r` as a coefficient on a full interval of length `rM`, and apply the **printed** Lemma 3.2. This produces its `r^{1/2}` and `r^{3/2}` branches.
- Type I: set `l'=rl` and apply the printed Type-I bound at full interval length `rL`, producing `rx+rQ^{3/2}U`.

Those enlargements yield G486's cutoff

\[
U=r^{-1/3}Q^{-1/3}X^{2/3}
\]

and restored exponents

\[
J_1=\frac76\beta+\frac13+\rho,
\qquad
J_2=\frac12\beta+\frac{11}{16}+\frac98\rho,
\qquad
J_3=\frac12+\rho.
\]

Thus G486 correctly obtains

\[
\rho<\frac{4-7\beta}{6}.
\]

G503's repair is to use Irving's **proof**, rather than a dense-support black-box application of its printed lemmas, after the cofactor is inserted.

A concrete separating cell is

\[
\beta=113/200,
\qquad \rho=1/100.
\]

There G486's binding exponent is

\[
J_1=401/400>1,
\]

whereas the sparse-support proof gives

\[
F_1=239/240<1.
\]

At `rho=0` the two arguments coincide, explaining why both obtain `95/96` and `31/32` at the limiting lower corner.

## 7. Prime powers, dyadic weights, signs, and zero/principal components

**Prime powers.** After replacing the prime indicator by `Lambda`, the restored prime-power contribution has exponent

\[
\beta+\frac14+\frac\rho2<1
\]

throughout (503.1), so it is fixed-power negligible.

**`q/r` dyadic weights.** For each fixed `r`, the physical condition `pr~N^(1/2)` is simply an `r`-dependent dyadic prime interval of scale `X_r~N^(1/2)/r`. The theorem is used after fixing `r`; ordinary partial summation and bounded-variation localization cost only `N^{o(1)}`.

**Reciprocity smooth factor.** The factor `e(A/(rpn))` is removed before theorem use by the already audited Route205 two-variable Abel/Mellin separation. Its scaled derivatives are polylogarithmic on the material range, so no polynomial cofactor loss is hidden here and the theorem-facing coefficient remains independent of `n`.

**Sign and exact family count.** On the squarefree structural complement, `mu(pr)=-mu(r)`. The unique giant prime gives one physical `p*r` representation. The sign is preserved until the final absolute residual restoration; no `r`-Möbius cancellation is claimed.

**Principal/nonprimitive numerator.** Irving's fixed-numerator proof permits it. If `n|A`, the exceptional theorem-modulus family is divisor-bounded and can also be isolated trivially.

**Zero frequency.** `h=0` is not part of this positive-numerator Irving attachment. The pre-existing Route125/135 zero/principal bookkeeping remains untouched.

## 8. Epsilon/divisor margins

All omitted losses are subpower:

- Irving `(aQ)^epsilon` and the fixed-cofactor divisor extension;
- Vaughan/divisor/log coefficients;
- gcd-decomposition counts;
- smooth/tensor/Abel separation;
- dyadic subdivision and partial summation.

Therefore (503.1) is certified only on compact cells with a fixed positive distance from every equality surface. The proof does **not** promote equality lines, polylogarithmic moving collars, or any shrinking zero-margin neighborhood.

## Reusable statement

**Sparse fixed-cofactor Irving lemma (G503).** Let `r>=1` be fixed during theorem use. In Irving's fixed-numerator prime reciprocal architecture, retain the actual sparse `r`-multiple support when the phase is `e_q(A overline{rp})`. Rerunning Lemmas 3.2/3.4 and the Theorem 1.3 Vaughan proof gives (503.5), rather than the denser G486 bound. Applied to the Route205/213 structural core and restoring the unique residual family absolutely, this deletes every compact cell satisfying

\[
\boxed{
9/16<\beta<4/7,
\qquad
0\le\rho<(4-7\beta)/2.
}
\]

This statement is a proof-level consequence of Irving's published argument, not a verbatim printed theorem statement.

## Goldbach

The audit strengthens a tagged analytic component only. It does not close the residual complement outside (503.1), factorization/equality collars, other U1 components, or the full conjecture.

\[
\boxed{\text{Goldbach remains OPEN.}}
\]
