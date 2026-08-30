# G215 RESULT — no-go certificate for giant-prime/cofactor `mu*log -> Lambda`

## Classification

**`proved_lemma / route_negative`**, with a corrected exact identity.

The proposed local collapse

`sum mu(m) log b  ->  Lambda(mb)`

on the G197 giant-prime/cofactor residual is **not valid**. The failure is structural, not a technical logarithmic loss.

Goldbach remains open.

---

## 1. Exact fixed-giant-prime coefficient

Write the squarefree residual modulus as

`a=p m`, `p=P^+(a)`, `P^+(m)<p`, `mu(a)=-mu(m)`,

and set

`z=m b`.

For fixed prime `p`, the fully completed coefficient compatible with `p` remaining the largest prime factor is

\[
F_p(z):=\sum_{mb=z\atop P^+(m)<p}\mu(m)\log b.
\]

Let

\[
S_p(z)=\{q:q\mid z,\ q<p,\ q\ \text{prime}\},\qquad k=|S_p(z)|.
\]

Then exactly

\[
\boxed{
F_p(z)=
\begin{cases}
\log z,&k=0,\\
\log q,&S_p(z)=\{q\},\\
0,&k\ge2.
\end{cases}}
\tag{G215.1}
\]

This follows by expanding over squarefree products of subsets of `S_p(z)`.

Therefore `F_p` is **not** the von Mangoldt function in general. For instance

\[
F_5(77)=\log 77,\qquad \Lambda(77)=0,
\]

and

\[
F_7(22)=\log 2,\qquad \Lambda(22)=0.
\]

The standard convolution is recovered whenever the cutoff is inactive on every divisor of `z`, in particular if

\[
p>P^+(z).
\]

Then `F_p(z)=Lambda(z)`.

**Status:** `proved_lemma`.

---

## 2. Exact exponent split inside the G197 residual

On the symmetric first Route097 corridor let

\[
A=X^t,\qquad B=X^{1-t},\qquad \frac{17}{33}<t<\frac9{17},
\]

and let the giant-prime cofactor have exponent

\[
m=X^{s+o(1)},\qquad 0<s<2t-1.
\]

Then

\[
p=X^{t-s+o(1)},\qquad z=mb=X^{1-t+s+o(1)}.
\]

Hence

\[
\log_X(p/z)=2t-1-2s.
\]

So the residual splits exactly at

\[
\boxed{s=t-\frac12.}
\tag{G215.2}
\]

- If `s<t-1/2`, then `p>z` by a fixed power and the **fully completed** fixed-`p` convolution is `Lambda(z)`.
- If `s>t-1/2`, then `p<z` by a fixed power; the largest-prime restriction can be active on prime factors coming from the dense factor `b`, and there is no uniform `mu*log=Lambda` identity.

Thus even before dyadic truncation is considered, the naive collapse already fails on the upper half of the positive-density giant-prime cofactor band.

**Status:** `proved_lemma`.

---

## 3. Dyadic localization leaves only a short divisor band

For a fixed `(p,z)`, the actual localized G197/Route097 packet does not sum all divisors of `z`.

With sharp shell notation, its divisor set is

\[
\mathcal D_{\rm sel}(p,z)=
\left\{m\mid z:
\begin{array}{l}
P^+(m)<p,\\
m\in I_m,\\
A_0\le pm<A_1,\\
B_0\le z/m<B_1
\end{array}
\right\}.
\]

Equivalently, the selected `m` lie in

\[
I_m\cap[A_0/p,A_1/p)\cap(z/B_1,z/B_0],
\]

a constant-ratio divisor interval.

Define

\[
K_{\mathcal R}(p,z)
:=\sum_{m\in\mathcal D_{\rm sel}(p,z)}\mu(m)\log(z/m).
\]

Let

\[
E_{\rm dyad}(p,z)
:=\sum_{m\mid z\atop P^+(m)<p,\ m\notin\mathcal D_{\rm sel}(p,z)}
\mu(m)\log(z/m)
\]

and

\[
E_{\ge p}(p,z)
:=\sum_{m\mid z\atop P^+(m)\ge p}\mu(m)\log(z/m).
\]

Then the exact identity is

\[
\boxed{
K_{\mathcal R}(p,z)
=\Lambda(z)-E_{\ge p}(p,z)-E_{\rm dyad}(p,z).
}
\tag{G215.3}
\]

For smooth dyadic partitions the same formula holds with the complementary smooth weight in `E_dyad`.

This is the corrected local identity requested by G215.

**Status:** `proved_lemma`.

---

## 4. Exact missing divisor ranges

The two correction terms have different meanings.

### A. Largest-prime/threshold completion

`E_{>=p}` consists of divisors containing a prime `q>=p`.

Moving such a divisor into `a=pm` violates the condition that `p=P^+(a)`. Canonically, that representation belongs to a packet whose largest prime is `q` instead. Thus this correction is another largest-prime anatomy, not a negligible endpoint term.

It is the unavoidable obstruction in the upper half `s>t-1/2`.

### B. Dyadic/cofactor completion

`E_dyad` contains the `p`-smooth divisors omitted because they lie outside the chosen cofactor band or outside the `a~A`, `b~B` factorization box.

In particular, whenever the selected residual band has positive cofactor exponent, `m=1` is missing and contributes

\[
\log z.
\]

In the lower half `s<t-1/2`, the corresponding neighboring factorization is

\[
a'=p,\qquad b'=z,
\]

with

\[
p=X^{t-s}>X^{1/2}.
\]

So even in the one region where the largest-prime cutoff can be completely removed, the dyadic completion immediately imports a prime-modulus-above-square-root packet. This term is not coefficientwise small and is not Maynard-factorable.

Completing all divisors for fixed `(p,z)` moves through

\[
a'=pm',\qquad b'=z/m',\qquad a'b'=pz,
\]

so it necessarily leaves the original localized factorization box.

---

## 5. Global canonical identity: all largest-prime packets give `log-Lambda`

Define the complete canonical largest-prime packet

\[
C(y):=
\sum_{pmb=y\atop p\ \mathrm{prime},\ P^+(m)<p}
\mu(m)\log b.
\]

Every nontrivial squarefree divisor `a|y` has a unique representation

\[
a=p m,\qquad p=P^+(a),
\]

and `mu(m)=-mu(a)`. Therefore

\[
\begin{aligned}
C(y)
&=-\sum_{a\mid y\atop a>1}\mu(a)\log(y/a)\\
&=\boxed{\log y-\Lambda(y)}.
\end{aligned}
\tag{G215.4}
\]

This is the decisive global no-go certificate.

The complete largest-prime/cofactor family itself does **not** become `Lambda`; it is precisely the nontrivial-divisor part of the original Möbius convolution, with the sign inherited from `mu(pm)=-mu(m)`.

Equivalently,

\[
\Lambda(y)=\log y-C(y).
\]

For any selected giant-prime region `R`,

\[
\boxed{
C_R(y)=\log y-\Lambda(y)-C_{R^c}(y).
}
\tag{G215.5}
\]

Thus completing the selected residual to a standard von Mangoldt coefficient requires restoring the entire complementary canonical factorization family. That operation simply reconstructs the original `mu*log` identity; it is not a new simplification.

**Status:** `proved_lemma`.

---

## 6. Why the correction is as hard as the original residual

Three rigorous facts block treatment of the correction as a small truncation error.

1. **Full coefficient size.** The missing `m=1` term has weight `log z~log X`. For composite `z` the completed `Lambda(z)` may be zero, so omitted divisor ranges can cancel the selected band at full logarithmic size.

2. **Hard arithmetic anatomy.** Lower-half completion creates prime moduli `p>X^{1/2+c}`. Upper-half threshold completion reassigns terms to a new larger prime. These are prime/rough largest-prime packets, not sparse endpoint debris.

3. **Global algebra.** Equation (G215.4) shows that after all canonical packets are summed, their total is `log-Lambda`, an object of the same natural size as the original Möbius convolution. The complement is therefore structurally part of the main cancellation mechanism.

A finite check illustrates the scale: for `p=11`, `z=30`, restricting to divisors `m=2,3,5` gives `-6.8023947...`, while the omitted divisors contribute `+6.8023947...`; the completed value is `Lambda(30)=0`. The proof does not depend on this computation.

---

## 7. Primary-source theorem-interface audit

### Maynard

Maynard's primary Proposition `prpstn:Zhang` explicitly sums both modulus-factor families `q_1~Q_1`, `q_2~Q_2`, so an eligible factorable modulus does **not** incur a later factor-family restoration loss.

On the symmetric Route097 corridor, its hypotheses give the small-divisor window

\[
X^{2t-1+\varepsilon}<r<X^{(4-7t)/5-2\varepsilon}.
\]

For the G197 family `a=pm` with `m=X^s`, `s<2t-1`, every divisor of `m` is below the lower endpoint, while every divisor containing the giant prime is far above the window. Hence the residual has no eligible Maynard factorization.

The lower-half `m=1` completion is a prime modulus and likewise has no nontrivial two-factor Maynard decomposition.

### Wright

Wright's primary Theorem `BCimprovement` treats `R` as a fixed parameter in `B(M,N,A;R)`; there is no theorem-level dyadic average over `R`.

Therefore a proof that fixes a polynomial cofactor or giant prime before applying Wright must restore the entire omitted family afterward:

- polynomially many cofactor values;
- about `P/log P` giant primes in a prime dyadic interval.

Triangle restoration loses the full family size; even a hypothetical Cauchy restoration loses its square root, still a fixed power. A fixed-factor slice cannot be silently promoted to the complete residual.

### Consequence for `p x Lambda` interfaces

Even if a theorem controls the completion term involving `p` and `Lambda(z)`, equation (G215.3) leaves the exact corrections `E_{>=p}` and `E_dyad`. Since neither is certified negligible, a theorem for only the completed `p x Lambda` object does not control the original giant-prime packet.

No valid Maynard/FR/Yang/Wright/circle-method match follows from the naive recombination alone.

---

## 8. Final verdict

The giant-prime/cofactor recombination has a valid exact algebraic form, but it is a **no-go for the hoped-for local collapse**.

The correct identities are

\[
\boxed{
K_{\mathcal R}(p,z)
=\Lambda(z)-E_{\ge p}(p,z)-E_{\rm dyad}(p,z)
}
\]

and globally

\[
\boxed{
\sum_{pmb=y\atop P^+(m)<p}\mu(m)\log b
=\log y-\Lambda(y).
}
\]

The missing divisor ranges are exactly:

- divisors with a prime factor `>=p`, which change the canonical largest prime;
- `p`-smooth divisors outside the allowed cofactor band and the correlated `a~A`, `b~B` dyadic interval.

In the lower half `s<t-1/2`, only the second obstruction remains, but its first missing term already produces a prime modulus above square root. In the upper half `s>t-1/2`, both obstructions remain.

Therefore the positive-density non-Maynard residual is **not converted into a standalone `p x Lambda` packet with a small boundary error**. Restoring the missing ranges reconstructs neighboring hard factorization anatomies and, globally, simply returns to the original full Möbius convolution.

**G215 verdict: NO-GO certificate obtained; corrected exact identity proved; no Goldbach closure.**
