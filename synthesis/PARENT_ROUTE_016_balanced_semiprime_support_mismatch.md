# Parent Route 016 — balanced-semiprime support mismatch for modern beyond-BV theorems

Date: 2026-08-28

Status: **[proved literature-hypothesis mismatch / correction to Route015]**. This note withdraws Route015's proposed `57/112` modulus-level / `55/112` H interface. The withdrawal is caused by an omitted support hypothesis in Lichtman's anatomy proposition. It then tests the underlying published dispersion proposition directly against the raw balanced-semiprime modulus weight.

This is not an impossibility theorem for new spectral arguments, and it does not prove Goldbach.

## 1. The omitted hypothesis in the anatomy proposition

Lichtman's Proposition 6.1 is not a factorization theorem for arbitrary squarefree moduli. Its premise is

\[
d=p_1\cdots p_r\in \mathcal D^{\mathrm{well}}(D),
\]

where, with \(p_1\ge\cdots\ge p_r\),

\[
\boxed{
p_1\cdots p_{m-1}p_m^2<D
\qquad\text{for every }m\le r.
}
\tag{1}
\]

Route015 substituted the balanced-semiprime exponent

\[
d=p_1p_2,\qquad p_1,p_2\asymp D^{1/2}
\]

into Lichtman's piecewise anatomy function without enforcing (1). That substitution is outside the theorem's hypotheses.

For a semiprime, the \(m=2\) condition is

\[
p_1p_2^2=d\,p_2<D.
\tag{2}
\]

If \(d\asymp D\), (2) forces

\[
p_2\ll D/d=O(1)
\]

up to the fixed dyadic ratio. In particular a rough balanced semiprime with both factors a positive power of the main parameter is excluded from \(\mathcal D^{\mathrm{well}}(D)\) near the distribution level.

More generally, if \(d=x^\zeta\) and the ambient support level is \(D=x^\vartheta\), a balanced semiprime has \(p_2=x^{\zeta/2}\), so (2) requires

\[
\frac32\zeta<\vartheta.
\tag{3}
\]

Thus balanced semiprimes can lie in the well-factorable support only when their own modulus exponent is at most about two-thirds of the ambient level, not when they occupy the top beyond-square-root dyadic modulus range.

## 2. Withdrawal of the `57/112` / `55/112` number

Route015 evaluated Lichtman's Goldbach anatomy function at

\[
\alpha=1,\qquad \theta=7/32,
\qquad t=\vartheta/2,
\]

and solved the formal self-consistency equation

\[
\vartheta\le \vartheta_1(\vartheta/2),
\]

obtaining

\[
\vartheta\le\frac{57}{112},
\qquad H\ge N^{55/112+\varepsilon}.
\]

The algebra is correct, but the theorem application is not: the balanced semiprime being substituted is not in the required \(\mathcal D^{\mathrm{well}}\) support at that level. Therefore

\[
\boxed{
57/112\text{ and }55/112\text{ are withdrawn as theorem-backed or conditional-interface exponents.}
}
\tag{4}
\]

They may at most be remembered as an out-of-hypothesis formal value of one inequality system; they provide no current Route011 extension.

## 3. Correct large-residue Lichtman black-box level

For triply well-factorable weights, Lichtman's large-residue theorem has level

\[
\vartheta<
\min\left\{
\frac{5-4\theta}{8-6\theta},
\frac{5-\alpha\theta}{8}
\right\}.
\tag{5}
\]

For the Goldbach diagonal \(|a|\asymp x\), take \(\alpha=1\). With Kim--Sarnak \(\theta=7/32\), the two values are

\[
\frac{66}{107}\approx0.61682,
\qquad
\frac{153}{256}\approx0.597656.
\]

Hence the relevant large-residue black-box level is

\[
\boxed{\vartheta<153/256-\varepsilon,}
\tag{6}
\]

not \(66/107\). The latter is the smaller-residue/TWF record branch.

Even (6) does not apply to the raw Route006 balanced-semiprime coefficient: triply well-factorable weights must admit every prescribed three-way level split, while a modulus \(d=pr\) with \(p,r>Q^{1/3}\) cannot be written as three factors all bounded by \(Q^{1/3}\). Thus a TWF weight necessarily vanishes on such a modulus, while the Route006 coefficient does not.

## 4. Direct test of Lichtman's underlying Main Proposition

The failure above might conceivably be only an artifact of the TWF wrapper. Lichtman's underlying Proposition 5.1 (`Well-factorable estimate for convolutions`, labelled `proposition:MainProp` in the TeX source) is more primitive and accepts arbitrary 1-bounded coefficients on three modulus factors.

Write the convolution length in that proposition as

\[
N_1=x^\nu,
\]

and a balanced modulus at total exponent

\[
d=pr\asymp x^\vartheta,
\qquad p,r\asymp x^t,
\qquad t=\vartheta/2.
\tag{7}
\]

Let

\[
Q_1=x^a,\quad Q_2=x^b,\quad Q_3=x^c.
\]

Ignoring only the stated fixed epsilon slack, the Main Proposition requires

\[
a<\nu,
\tag{8}
\]

\[
2\nu+b+2c<1,
\tag{9}
\]

and two further spectral inequalities. For a mismatch it is enough to use (8)--(9).

Because \(d=pr\) has only two polynomial prime factors, the two primes can be placed among the three modulus slots in only three separated ways (or placed together in one slot).

### 4.1 Put the primes in `Q1,Q2`

Then

\[
(a,b,c)=(t,t,0).
\]

Condition (8) demands

\[
\nu>t=\vartheta/2.
\tag{10}
\]

### 4.2 Put the primes in `Q1,Q3`

Then

\[
(a,b,c)=(t,0,t).
\]

Again (8) demands \(\nu>t\), while (9) gives

\[
2\nu+2t<1.
\]

For \(\vartheta>1/2\), these are incompatible because \(\nu>t>1/4\) implies \(2\nu+2t>1\).

### 4.3 Put the primes in `Q2,Q3`

Then

\[
(a,b,c)=(0,t,t),
\]

and (9) requires

\[
\nu<\frac{1-3t}{2}
=\frac12-\frac34\vartheta.
\tag{11}
\]

At the square-root boundary this is \(\nu<1/8\), and it decreases as the modulus level grows.

Placing both primes in `Q2` fails the spectral size inequality because it introduces a `Q2^5` factor with \(5\vartheta>2\) for \(\vartheta>1/2\); placing both in `Q3` already violates (9), and placing both in `Q1` requires \(\nu>\vartheta\), unusable in the standard small-factor prime decomposition.

Therefore the raw two-prime product weight leaves a convolution-length gap

\[
\boxed{
\frac12-\frac34\vartheta
\ \lesssim\ \nu\ \lesssim\ \frac{\vartheta}{2}
}
\tag{12}
\]

which the published Main Proposition cannot cover by any assignment of the two polynomial modulus factors.

For every beyond-square-root level \(\vartheta>1/2\), the canonical Heath--Brown length

\[
\boxed{\nu=1/5}
\tag{13}
\]

lies in this gap: `Q1,Q2` and `Q1,Q3` fail because \(t>1/4>1/5\), while `Q2,Q3` fails because

\[
2/5+3t>2/5+3/4>1.
\]

This matches Maynard's own identification of balanced five-factor \(x^{1/5}\) convolution geometry as a critical obstruction in the uniform-residue large-modulus program.

## 5. Consequence for the moderate-H Route006 block

Take

\[
H=N^\eta,\qquad \eta<1/2,
\qquad d\lesssim N^{1-\eta}.
\]

Every such fixed-power block contains a dangerous squarefree-semiprime subfamily

\[
d=pr,\qquad p,r\asymp N^{(1-\eta)/2},
\qquad \mu(d)=+1.
\tag{14}
\]

After the legitimate Route011 `g,c` truncation, the extra factors are only polylogarithmic and cannot supply a missing positive-power modulus slot.

Current checked theorems therefore give:

- Maynard III Theorem 1.2: arbitrary/growing residue and good logarithmic error, but only a special three-positive-factor geometry in the very thin \(0.499<\eta<0.5\) strip;
- Lichtman large-residue TWF theorem: excellent formal level, but the raw semiprime modulus weight fails TWF support;
- Lichtman underlying Main Proposition: arbitrary product coefficients after a chosen three-factor split, but the balanced two-factor modulus leaves the explicit convolution gap (12), including \(\nu=1/5\);
- hence no published theorem checked here controls the **whole signed Route006 block** on any fixed-power interval \(\eta<1/2\).

This is a theorem-hypothesis mismatch certificate, not a theorem that no future spectral argument can work.

## 6. Revised research target

The next plausible analytic target is no longer a claimed `55/112` endpoint. It is the much more structural missing estimate:

> Prove a large-residue dispersion theorem for the balanced two-factor modulus weight \(d=pr\) that covers the convolution-length gap (12), in particular the \(x^{1/5}\times x^{4/5}\) prime-decomposition geometry, with enough logarithmic saving to survive the Route006 Möbius/log weights and moving endpoints.

Any such theorem must also preserve parity cancellation when the semiprime layer is reassembled with higher \(\Omega(d)\) layers; bounding the negative layer alone is not sufficient.

## 7. Classification

- Route015's `57/112` / `55/112` interface: **withdrawn; out-of-hypothesis substitution**.
- `D^{well}` support exclusion of top-level balanced semiprimes: **proved directly from the support definition**.
- correct Goldbach large-residue TWF level with Kim--Sarnak: **`153/256`, not `66/107`**.
- raw balanced-semiprime weight is TWF: **false by support factorization**.
- direct published Main Proposition covers all balanced two-factor modulus convolution lengths: **false; explicit gap (12)**.
- `nu=1/5` is uncovered for every `vartheta>1/2`: **proved from the first two Main Proposition inequalities**.
- unconditional Route011 extension below `H=N^{1/2}` from the checked modern theorems: **not obtained**.
- Goldbach conjecture: **open**.
