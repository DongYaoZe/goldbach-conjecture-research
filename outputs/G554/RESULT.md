# G554 RESULT — G553 large-cross-gcd I30 lemma survives blind hostile/source audit

Date: 2026-08-31  
Durable child: `goldbach-g554-260831`

## Verdict

**PASS.** G554 independently reproduces and source-audits the G553 large-cross-product-gcd second-moment component.

On the hostile-certified balanced I30 packet

\[
W_C=
\sum_{l,m\asymp P^{1/2}}
\alpha_l\beta_m e_C(A\overline{lm}),
\qquad C\asymp P,
\]

open the modulus second moment, put

\[
n_i=l_i m_i,
\qquad
G\asymp(n_1,n_2),
\]

and restrict to the off-diagonal `n_1!=n_2`. Then

\[
\boxed{
\mathcal M_G^{\rm off}
\ll P^{3+o(1)}G^{-3/2}.
}
\tag{1}
\]

Consequently, for every fixed `epsilon>0`, all dyadic layers

\[
\boxed{
G\ge P^{1/6+\varepsilon}
}
\tag{2}
\]

satisfy

\[
\boxed{
\mathcal M_G^{\rm off}
\ll
P^{11/4-(3/2)\varepsilon+o(1)},
}
\tag{3}
\]

so this component beats the G540/G541 sufficient second-moment threshold with

\[
\boxed{\delta=3\varepsilon/2}.
\]

No repair to the G553 large-cross-gcd proof was found. The maintained Route239/240 candidate can therefore be promoted by the parent **at the level of this component lemma** on the strength of an independent blind hostile replay plus direct primary-source verification.

This does **not** close the whole balanced I30 second moment. The small-cross-gcd range remains open. Goldbach remains **OPEN**.

---

## 1. Blindness discipline

The G554 task required a strict blind fence. Before freezing its own provisional derivation, G554 did not read G553 RESULT/TRACE, Route239, Route240, or any G553-derived synthesis.

The independent provisional used only:

- the research protocol;
- hostile-certified Route214/G501;
- the independently available G540/G541 second-moment target.

It was then frozen read-only as

`outputs/G554/PROVISIONAL.md`

with SHA-256

`04F7C0016C8878F69FB0539EF19738737E71FFED3C0E8ADABF8660B9C79BF083`.

Only after that freeze were G553 and Routes239/240 opened for comparison.

---

## 2. Exact lcm reciprocity

Compress only for bookkeeping:

\[
n=lm,
\qquad
\gamma_n=\sum_{lm=n}\alpha_l\beta_m,
\qquad
|\gamma_n|\le P^{o(1)}.
\]

On one dyadic off-diagonal layer write

\[
g=(n_1,n_2)\asymp G,
\qquad
n_1=ga,
\qquad
n_2=gb,
\qquad
(a,b)=1.
\]

Then

\[
\boxed{
L=[n_1,n_2]=gab\asymp P^2/G.
}
\tag{4}
\]

For `(C,n_1n_2)=1`, additive reciprocity gives exactly

\[
 e_C(A\bar n_1)e_C(-A\bar n_2)
 =e_L(A(a-b)\bar C)
 e\!\left(-\frac{A(a-b)}{CL}\right).
\tag{5}
\]

The common cross gcd therefore shortens the reciprocal conductor from the generic `P^2` scale to `P^2/G`.

The original unit condition is unchanged:

\[
(C,n_1n_2)=1\iff(C,L)=1.
\]

No nonunit contribution is silently inserted.

---

## 3. Archimedean factor is harmless

Route214/G501 gives the fixed packet numerator bound

\[
|A|\le P^{2+o(1)}.
\]

Since

\[
|a-b|\ll P/G,
\qquad
C\asymp P,
\qquad
L\asymp P^2/G,
\]

one has

\[
\frac{|A(a-b)|}{CL}=P^{o(1)}.
\]

Every fixed normalized derivative in the dyadic `C` variable is also `P^{o(1)}`. Partial summation therefore removes the continuous reciprocity factor at only subpower cost.

There is no hidden fast weight or extra family restoration.

---

## 4. Irving Lemma 2.1 really permits nonprimitive numerator

G554 directly checked the cached primary source:

A. J. Irving, *Average Bounds for Kloosterman Sums Over Primes*, arXiv:1301.6372v2, Lemma 2.1.

For integers `a,q`, with no `(a,q)=1` hypothesis, it states

\[
\sum_{Y<n\le Z\atop(n,q)=1}e_q(a\bar n)
\ll_\varepsilon
\left(
(a,q)\left(\frac{Z-Y}{q}+1\right)+q^{1/2}
\right)q^\varepsilon.
\tag{6}
\]

Put

\[
B=A(a-b),
\qquad
D=(B,L).
\]

The `C` interval has length `P<=L` on every effective layer. Since `1<=D<=L`, (6), followed by partial summation, gives

\[
\boxed{
\sum_{C\asymp P\atop(C,L)=1}
V(C/P)e_L(B\bar C)e(-B/(CL))
\ll
P^{1+o(1)}G^{-1/2}D^{1/2}.
}
\tag{7}
\]

Thus neither G553 nor G554 assumes primitive numerator. The fixed adversarial numerator gcd is the remaining item to pay.

---

## 5. Fixed-adversarial numerator gcd is averageable

Because `(a,b)=1`,

\[
(a-b,ab)=1.
\]

Valuation by valuation,

\[
oxed{
D=(A(a-b),gab)
\le
(A,ab)\,(A(a-b),g).
}
\tag{8}
\]

Let `X=P/G` at dyadic scale and define

\[
S_1=
\sum_{g\asymp G}
\sum_{a,b\asymp X}(A,ab),
\]

\[
S_2=
\sum_{g\asymp G}
\sum_{a,b\asymp X\atop a\ne b}(A(a-b),g).
\]

For `S_1`, expand

\[
(A,ab)=\sum_{d\mid(A,ab)}\varphi(d).
\]

If `d|ab`, distribute the prime powers of `d` among `d_1|a`, `d_2|b`, `d_1d_2=d`. Every effective `d_i` is at most a fixed multiple of `X`, so the endpoint terms are absorbed and

\[
\#\{a,b\asymp X:d|ab\}
\ll X^2\tau(d)/d.
\]

The divisor sum over the fixed integer `A` is `P^{o(1)}`. Hence

\[
\boxed{S_1\ll P^{2+o(1)}/G.}
\tag{9}
\]

For `S_2`, expand the gcd over `d|g` and set

\[
h=d/(d,A).
\]

The condition `d|A(a-b)` forces `h|a-b`. Since the diagonal was removed first, `a-b` is nonzero. Therefore:

- if `h` exceeds the interval diameter, there are no solutions;
- otherwise
  \[
  \#\{a,b\asymp X:a\ne b,\ h|a-b\}
  \ll X^2/h.
  \]

This is the hostile floor check: **there is no surviving `+X` term.**

Summing `g~G` divisible by `d` costs `O(G/d+1)`. Standard divisor expansion of `(d,A)` then gives

\[
\boxed{S_2\ll P^{2+o(1)}/G.}
\tag{10}
\]

Combining (8)--(10) by Cauchy,

\[
\boxed{
\sum_{g\asymp G}
\sum_{a,b\asymp X\atop a\ne b}D^{1/2}
\ll P^{2+o(1)}/G.
}
\tag{11}
\]

So even a maximally adversarial fixed `A` creates only divisor-type losses after averaging; no primitive or generic-target assumption is required.

---

## 6. Product multiplicity and the final \(G^{-3/2}\)

The balanced factorization `n=lm` has only divisor-function multiplicity. Since the Type-II arrays are divisor-bounded,

\[
|\gamma_n|\le P^{o(1)}.
\]

Thus product compression on this positive dyadic component restores no fixed power.

Multiply the reciprocal completion factor (7) by the weighted pair mass (11):

\[
\mathcal M_G^{\rm off}
\ll
P^{1+o(1)}G^{-1/2}
\cdot
P^{2+o(1)}G^{-1},
\]

which proves

\[
\boxed{
\mathcal M_G^{\rm off}
\ll P^{3+o(1)}G^{-3/2}.
}
\]

At

\[
G=P^{1/6+\varepsilon},
\]

the exponent is exactly

\[
3-\frac32\left(\frac16+\varepsilon\right)
=
\frac{11}{4}-\frac32\varepsilon.
\]

Hence (2)--(3).

---

## 7. Diagonal, physical family, and exceptional layers

The diagonal `n_1=n_2` is not included in the off-diagonal congruence count. It contributes only

\[
P\sum_n|\gamma_n|^2=P^{2+o(1)},
\]

well below the second-moment target.

The physical modulus enlargement is legal at this stage because Route214/G501 has already:

1. frozen all short/cofactor packet parameters;
2. removed/bounded modulus scalars and character twists;
3. produced coefficient arrays independent of the transformed modulus;
4. made the physical modulus map injective.

The second moment is positive, so

\[
\sum_{C\in\mathcal C_{phys}}|W_C|^2
\le
\sum_{C\asymp P}|W_C|^2.
\]

The lemma acts only on the already-isolated balanced off-zero Type-II packet. Principal, zero, nonprimitive-descended, prime-power, endpoint and physical correction layers retain the existing Route214/G501 ledgers and are not being absorbed into (1).

At the second-moment stage the physical Möbius/kappa sign has already been removed by the positive operation. G554 does not claim fake signed cancellation afterward.

---

## 8. Post-freeze comparison with G553

After freezing the independent provisional, G554 opened G553 and Routes239/240.

The two independent derivations agree on every task-critical point:

- exact lcm conductor `P^2/G`;
- exact nonprimitive incomplete reciprocal estimate;
- fixed-target numerator gcd split;
- absence of the off-diagonal `+X` floor;
- `P^(2+o(1))/G` weighted pair ledger;
- `P^(3+o(1))G^(-3/2)` final bound;
- `P^(1/6+epsilon)` threshold and `delta=3epsilon/2`;
- strict component-vs-whole scope.

G554 found **no counterexample, missing restoration, or source-interface flaw** in the G553 large-cross-gcd lemma.

G554 does not certify G553's separate Type-II imbalance or internal `(l,m)`-gcd observations; they were outside this child task.

---

## 9. Finite guardrails

`outputs/G554/checker.py` passed:

- 101,620 exact finite lcm-reciprocity checks;
- 1,445,068 fixed-numerator gcd inequality checks;
- 1,848 off-diagonal congruence/no-floor checks;
- 3,600 lcm-scale checks;
- exact rational verification of
  \[
  3-(3/2)(1/6+\varepsilon)=11/4-(3/2)\varepsilon.
  \]

These checks are diagnostics only; the proof is the argument above.

---

## Classification

- Route214/G501 balanced theorem-facing packet: **hostile-certified imported input**;
- G540/G541 second-moment target: **independent imported project input**;
- lcm reciprocity: **proved_lemma / finite_verified**;
- Irving Lemma 2.1 interface: **primary-source verified literature input**;
- fixed-adversarial numerator gcd ledger: **proved_lemma**;
- Archimedean-weight and coprimality audit: **proved_lemma**;
- internal product multiplicity: **proved elementary bound**;
- `M_G^off << P^(3+o(1))G^(-3/2)`: **PASS — blind hostile duplicate/source audit**;
- `G>=P^(1/6+epsilon)` component deletion: **PASS with `delta=3epsilon/2`**;
- remaining small-cross-gcd balanced second moment: **OPEN**;
- whole I30/H4/Goldbach route: **OPEN**.

**Goldbach remains OPEN.**
