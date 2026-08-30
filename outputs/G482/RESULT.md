# G482 RESULT — blind hostile certification of factorable-modulus Irving deletion

Date: 2026-08-30
Durable child: `goldbach-g482-260830`

## Verdict

**PASS — G471/Route205 survives blind hostile duplication and primary-source audit, with one wording guardrail. Goldbach remains OPEN.**

On the Route200 primitive squarefree residual-free balanced Type-III off-zero packet

\[
Q=N^{1/2},\qquad P=N^\beta,\qquad \frac9{16}<\beta<\frac7{12},
\]

with

\[
n=d\ell k\asymp P,
\qquad d,\ell,k\asymp P^{1/3},
\]

a factorable physical modulus

\[
q=ab,
\qquad A=N^x,
\qquad B=N^{1/2-x}
\]

is fixed-power negligible whenever the selected divisor exponent lies, by fixed positive margin, in

\[
\boxed{
2\beta-1<x<\frac32-2\beta.
}
\tag{1}
\]

The decisive identity is additive reciprocity:

\[
\boxed{
 e_{ab}(K_h\overline n)
 =e_n(-K_h\overline{ab})
 e\!\left(\frac{K_h}{abn}\right).
}
\tag{2}
\]

This turns the balanced Type-III product `n=d ell k` into Irving's averaged modulus and the factors `a,b` of the original square-root modulus into Irving's reciprocal variables.

The one-count factor selector is genuinely nonseparable. A direct citation of the **printed** separated-coefficient statement of Irving Lemma 3.2 would therefore be insufficient. However, the primary proof extends verbatim to arbitrary bounded joint pair coefficients independent of the theorem modulus. G471 explicitly proved this extension, and G482 independently rediscovered and verified the same proof before reading G471. Hence the deterministic one-count mask is legal.

The exact no-window complementary modulus anatomy is

\[
\boxed{
q=pr,
\qquad p\text{ prime and unique},
\quad p\ge N^{3/2-2\beta-o(1)},
\quad r\le N^{2\beta-1+o(1)},
}
\tag{3}
\]

away from theorem-boundary collars. Thus Route205 is a genuine component advance, but the giant-prime/tiny-residual modulus core remains.

---

## 1. Blind-audit integrity

G482's task required that G471 RESULT/TRACE and Route205 not be read until an independent provisional result was frozen.

That fence was obeyed.

The blinded provisional file was frozen read-only before comparison:

`outputs/G482/PROVISIONAL.md`

SHA-256:

`297baa027550ced11c099d974b035ea2ced094d673d5bcc1523c781edf876ef2`.

Its verdict, derived only from Route200, Route125, and Irving's primary Lemma 3.2, was already:

**PASS WITH EXPLICIT INTERFACE REPAIR** — the exact same reciprocal orientation, divisor window, joint-pair lemma, and complementary anatomy later found in G471/Route205.

Only after the freeze were the blinded sources opened.

---

## 2. Primary Irving interface

Primary source independently inspected:

A. J. Irving, *Average Bounds for Kloosterman Sums Over Primes*, arXiv:1301.6372.

G482 local PDF:

`outputs/G482/sources/irving_1301.6372.pdf`

SHA-256:

`e33ce581863d13081bde2f7da03b3e798c237dca9c553c7710b917c96f8eb810`.

Irving Lemma 3.2 gives, for fixed positive numerator `C`, bilinear lengths `L,M`, and modulus scale `R`,

\[
\sum_{r\sim R}|W_{C,r}|
\ll_\varepsilon
\left(1+\frac{|C|}{LMR}\right)^{1/2}
\left(
RLM^{1/2}+R^{1/2}L^{5/4}M^{3/2}
\right)(|C|R)^\varepsilon.
\tag{4}
\]

No numerator-primitivity assumption is required.

---

## 3. Proved joint-pair extension

### Lemma G482-A

The same estimate (4) holds if Irving's separated coefficient `alpha_l beta_m` is replaced by any bounded pair array

\[
\gamma_{l,m},\qquad |\gamma_{l,m}|\le1,
\]

provided the array is independent of the theorem modulus.

### Proof

For fixed `l`, Irving triangle-sums over `l` and applies Cauchy to the modulus average of the inner `m`-sum. After expansion the coefficient occurs only as

\[
\gamma_{l,m_1}\overline{\gamma_{l,m_2}},
\]

whose modulus is at most one. All later estimates in the primary proof depend only on the reciprocal phase, the diagonal/off-diagonal split, Lemma 2.1, and gcd sums. None uses factorization of the coefficient.

In the final removal of coprimality with `C`, Irving writes gcd factors out of both variables; the transformed coefficient is still just a bounded joint array. The same `C^epsilon` divisor loss results.

Therefore G482-A follows directly from the primary proof.

This is precisely the theorem-interface fact needed for the deterministic one-count pair mask.

---

## 4. Exact one-count selector

For each selected squarefree physical modulus `q`, choose exactly one ordered divisor pair

\[
q=a(q)b(q)
\]

in a fixed strict divisor cell inside (1). Define

\[
\Gamma(a,b)
=
\mu(ab)1_{ab\sim Q}1_{a=a(ab)}.
\tag{5}
\]

Then

\[
|\Gamma(a,b)|\le1.
\]

Because `mu(q)` forces squarefree support, `(a,b)=1` and

\[
\mu(q)=\mu(a)\mu(b).
\]

Every physical `q` is represented exactly once. No divisor multiplicity, `omega(q)`, or normalization denominator appears.

The mask (5) is nonseparable, but Lemma G482-A makes it legal.

---

## 5. Route125 frequency and conductor ledger

At the primitive Route125 root,

\[
H=\frac{QP}{N}=N^{\beta-1/2}.
\tag{6}
\]

The Poisson prefactor is `H^{-1}` at power scale. For a nonzero material frequency,

\[
K_h\asymp Nh.
\]

After reciprocity and setting

\[
L=A,
\qquad M=B,
\qquad R=P,
\]

Irving's conductor factor is

\[
\left(1+\frac{|K_h|}{ABP}\right)^{1/2}
\ll
\left(1+\frac{|h|}{H}\right)^{1/2}N^{o(1)}.
\tag{7}
\]

Thus on `|h|<=H(log N)^C` it is polylogarithmic. The material frequency count cancels `H^{-1}`; the Fourier tail is negligible by Route125 smooth decay.

The factor

\[
e(K_h/(abn))
\]

and the remaining exact Route125 smooth amplitude must be removed before theorem use so that the pair array remains independent of Irving's modulus `n`. This is legal by the inherited smooth tensor/Mellin separation, or equivalently a uniform multidimensional summation-by-parts implementation, at `N^{o(1)}` cost.

This is a **wording/interface guardrail**, not a failure of G471: G471 already states that the factor is removed by multidimensional partial summation.

The zero frequency is outside this Irving argument and is not reopened.

---

## 6. Exact restored exponents

Write

\[
A=N^x,
\qquad B=N^{1/2-x},
\qquad P=N^\beta.
\]

The two terms of (4) become

\[
PAB^{1/2}=N^{E_1},
\qquad
P^{1/2}A^{5/4}B^{3/2}=N^{E_2},
\]

with

\[
\boxed{
E_1=\beta+\frac14+\frac{x}{2},
}
\tag{8}
\]

and

\[
\boxed{
E_2=\frac\beta2+\frac34-\frac{x}{4}.
}
\tag{9}
\]

Therefore

\[
E_1<1
\iff
x<\frac32-2\beta,
\]

and

\[
E_2<1
\iff
x>2\beta-1.
\]

This proves (1).

The exact cell saving is

\[
\boxed{
\Delta(\beta,x)
=
\min\left\{
\frac{(3/2-2\beta)-x}{2},
\frac{x-(2\beta-1)}{4}
\right\}.
}
\tag{10}
\]

The optimal continuous divisor scale is

\[
\boxed{
x_*=\frac{2(1-\beta)}3,}
\tag{11}
\]

where

\[
\boxed{
\Delta_*(\beta)=\frac{5-8\beta}{12}.
}
\tag{12}
\]

At the hostile upper limit `beta -> 7/12`, this tends to a saving `N^{-1/36}=T^{-1/7}`, stronger than Route200's missing `T^{-1/14-epsilon}`.

---

## 7. Grouping the balanced Type-III variables

The balanced variables are grouped by

\[
n=d\ell k\asymp P.
\]

Their convolution coefficient is divisor/log bounded:

\[
|\eta_n|\le N^{o(1)}.
\tag{13}
\]

Irving's left side already sums absolute values over its modulus `n`, so multiplication by `eta_n` costs only `N^{o(1)}`. No polynomial `d,l,k` family is restored after theorem use.

This is why the Route200 Type-III obstruction can be monetized after reversing the modulus orientation even though every direct binary grouping in the original orientation fails.

---

## 8. Exact complement anatomy

Set

\[
\lambda=2\beta-1,
\qquad
\nu=\frac32-2\beta.
\]

Then

\[
\lambda+\nu=\frac12,
\qquad
2\lambda<\nu
\quad\text{for}\quad \beta<7/12.
\tag{14}
\]

Let squarefree `q~N^{1/2}` have no divisor exponent in `(lambda,nu)`.

Every prime factor is itself a divisor, so its exponent is either `<=lambda` or `>=nu`. There can be at most one `>=nu` prime because `2nu>1/2`.

If there were none, all prime factors would be `<=lambda`. The first partial product whose exponent exceeds `lambda` would then have exponent at most

\[
2\lambda<\nu,
\]

contradicting the no-divisor hypothesis.

Hence there is exactly one large prime `p>=N^nu`, and its complementary residual satisfies `r=q/p<=N^lambda`. Conversely, every such `pr` has no divisor in the open window.

Therefore the exact open-window complement is (3).

With a fixed theorem margin, add the expected two transition collars. At `beta=7/12`, the gap `nu-2lambda` collapses and remains a boundary.

---

## 9. Blind comparison result

After freezing G482's independent provisional result, the following were read:

- G471 RESULT SHA-256:
  `f67830dc522b3d3fbe577ca1b7564736d69650920cb0d5f1a821ee81117725bc`;
- G471 TRACE SHA-256:
  `f6fd09b155f601e9ce749f11d58ac9dee8ef20f549d57c8cf12c2bb0af89f4c9`;
- Route205 SHA-256:
  `633d37c5a1716cc27c5160a4d0b4678296c8f6795d3860d4444871e74c8207fd`.

The independently frozen G482 derivation and G471/Route205 agree on:

- reciprocity orientation;
- exact divisor window;
- exact restored exponents;
- optimal divisor scale and saving;
- proof-level joint-pair extension of Irving 3.2;
- deterministic one-count-mask legality;
- material-frequency/prefactor cancellation;
- Type-III product grouping;
- exact giant-prime/tiny-residual complement anatomy;
- component-vs-whole scope.

No substantive contradiction was found.

---

## 10. Exact checker

`outputs/G482/checker.py` uses rational arithmetic and checks 1,637 beta cells in the open Route200 range.

Output:

```text
G482 beta cells checked: 1637
Irving divisor window and optimized restored exponents: PASS
Exact no-window complement anatomy q=p*r: PASS
Top-collar gap v-2u = 7/2-6beta: PASS
```

---

## 11. Final classification

| claim | G482 hostile verdict |
|---|---|
| additive reciprocity `q=ab -> modulus n=d ell k` | **PASS / independently rederived** |
| Irving Lemma 3.2 primary statement and proof | **PRIMARY CHECKED** |
| exact divisor window `(2beta-1,3/2-2beta)` | **PROVED** |
| restored exponent ledger | **PROVED** |
| arbitrary bounded nonseparable pair coefficient | **PROVED EXTENSION FROM PRIMARY PROOF** |
| deterministic one-count pair mask | **LEGAL** |
| fixed-target numerator handling | **PASS; Irving allows arbitrary positive numerator** |
| full material-frequency restoration | **PASS** |
| Type-III product coefficient cost | **`N^{o(1)}` only** |
| no-window complement anatomy | **PROVED: unique giant prime × tiny residual** |
| G471 / Route205 core candidate | **HOSTILE PASS** |
| whole residual-free U1 | **NOT CLOSED** |
| whole H5 / Goldbach | **OPEN** |

## Bottom line

The post-`9/16` factorable-modulus idea is a genuine new component attachment. Its strength comes from reversing the reciprocal orientation: the previously obstructive balanced Type-III product becomes the averaged modulus, while a factorization of the square-root physical modulus supplies Irving's bilinear variables.

The nonseparable selector is not a loophole: although outside the literal printed statement, Irving's own proof genuinely supports it after the joint-coefficient extension, independently verified here.

The surviving obstruction is sharply localized to the giant-prime/tiny-residual physical-modulus core and transition collars. This does not prove Goldbach.

**Goldbach remains OPEN.**
