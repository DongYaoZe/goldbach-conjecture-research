# G281 RESULT — q=sh averaging is rigid on selector-retained shares

Date: 2026-08-30  
Durable child: `goldbach-g281-260830`  
Logical session: `s_042a6dd3769d1c455732ca49`

## Verdict

**Negative certificate / proved lemma.** The natural `q=sh` divisor family does **not** provide a new legal averaging variable on the hard selector-retained support, even if one deliberately avoids any theorem that is stable under arbitrary q-localization.

More precisely, let

\[
R=\exp((\log\log(3N))^3),
\qquad
b_R(s)=\mu(s)1_{s\le R},
\qquad
h_R(h)=1_{P^+(h)\le R},
\]

\[
\nu_R=b_R*(h_R*\mu)=c_R*\mu,
\qquad
c_R(q)=1_{P^+(q)\le R}
\sum_{\substack{s\mid q\\s\le R}}\mu(s).
\]

Fix an additive share

\[
y=N-dk>0.
\]

For **any** multiplier `W(q;d,k,y)` that depends on a factorization `q=sh` only through the product `q`, one has exactly

\[
\boxed{
\sum_{\substack{s\le R,\ h\ge1\\P^+(h)\le R\\sh\mid y}}
\mu(s)W(sh;d,k,y)\mu(y/(sh))
=
\sum_{q\mid y}c_R(q)W(q;d,k,y)\mu(y/q).
}
\tag{281.1}
\]

If the share is selector-retained,

\[
s_R(y):=\prod_{p\mid y,\ p\le R}p\le R,
\]

then every `q>1` divisor of `y` has either `P^+(q)>R`, giving `c_R(q)=0` by definition, or `P^+(q)\le R`, in which case

\[
\operatorname{rad}(q)\mid s_R(y)\le R
\]

and therefore every squarefree divisor of `q` is within the truncation `s\le R`, so

\[
c_R(q)=\sum_{s\mid q}\mu(s)=0.
\]

Hence

\[
\boxed{
 s_R(y)\le R
\Longrightarrow
\sum_{\substack{s\le R,\ h\ge1\\P^+(h)\le R\\sh\mid y}}
\mu(s)W(sh;d,k,y)\mu(y/(sh))
=W(1;d,k,y)\mu(y).
}
\tag{281.2}
\]

This is the main G281 no-go. It is stronger than the Route121 smooth-localizer obstruction: `W` may be a single fixed, highly discontinuous, deliberately non-localization-stable weight. Thus merely keeping the `q=sh` representations uncompressed cannot create a same-share average that neutralizes the retained `q=1` term.

The actual Route118 post-BV survivor multiplier is covered by (281.2), so the gcd-dependent Type-II cutoff does not rescue a divisor-family average on retained shares.

Goldbach remains **OPEN**.

---

## Averaging source

### Candidate averaging variables tested

The only candidate family intrinsic to this attack is

\[
q=sh,
\qquad
s\le R,
\qquad
P^+(h)\le R,
\]

coming from

\[
\nu_R=b_R*(h_R*\mu).
\]

One might hope that retaining `s` and `h` separately, rather than compressing to `c_R(q)`, provides a signed average unavailable after Route121 isolates `q=1`.

### Result

For every arithmetic kernel in Route118 that sees `(s,h)` only through

\[
q=sh,
\]
there is **no independent averaging source**. Grouping representations with the same product is exact and yields `c_R(q)`. On a selector-retained share, all `q>1` product fibers vanish coefficientwise, so the entire `s,h` family reduces to the singleton `q=1` contribution.

This includes weights that are not smooth in q, not dyadic, not Mellin-localizable, and not part of a multiplier class that spans the atom selector.

### What remains logically possible

G281 does **not** rule out cancellation between:

- retained shares contributing through `q=1`, and
- different selector-excluded shares carrying the `q>R` correction band.

That is global cross-share cancellation in the **single fixed full** `c_R` aggregate. It is not a same-share `q=sh` averaging mechanism.

---

## Fixed-N audit

The target `N` is fixed throughout. No step averages over Goldbach targets, shifts `N`, exceptional sets of targets, or a macroscopic common translation parameter.

For fixed `N,d,k`, put

\[
y=N-dk.
\]

Equation (281.2) is an exact identity at that one additive share. Therefore fixed `N` is not merely tolerated; the obstruction is pointwise in `N` and in `y`.

The Route118 Type-II survivor has multiplier

\[
W_{\mathrm{II}}(q;d)
=
1_{q\le Q_A}
1_{\displaystyle d/(d,q)>
(N/q)^{1/2}(\log(N/q))^{-B}}.
\tag{281.3}
\]

This depends on q only through the product `q=sh`, so (281.2) gives, for every retained share,

\[
\boxed{
\sum_{q\mid y}c_R(q)\mu(y/q)W_{\mathrm{II}}(q;d)
=
\mu(y)
1_{d>N^{1/2}(\log N)^{-B}}.
}
\tag{281.4}
\]

Thus even the discontinuous post-BV threshold leaves the retained part as the naked `q=1` square-root-collar survivor.

Fixing `k=2` after this again leads to the parity-restricted fixed-target two-Möbius diagnostic already identified in Route121/G247. G281 does not claim an estimate for that correlation.

---

## Quantitative ledger

Write

\[
L=\log(3N),
\qquad
\ell=\log\log(3N),
\qquad
R=e^{\ell^3}.
\]

The inherited certified Route118/G243 reduction has:

\[
q=1
\quad\text{or}\quad
R<q\le Q_A,
\qquad
Q_A=\exp(O_A(\ell^4))=N^{o(1)},
\tag{281.5}
\]

with

\[
P^+(q)\le R,
\qquad
\operatorname{rad}(q)>R
\]

on every nonzero correction-band coefficient.

For each q, with

\[
X_q=N/q,
\]

the certified Type-I deletion removes

\[
\frac d{(d,q)}
\le
\frac{X_q^{1/2}}{(\log X_q)^B},
\]

leaving

\[
\boxed{
\frac d{(d,q)}
>
\frac{X_q^{1/2}}{(\log X_q)^B}.
}
\tag{281.6}
\]

The theorem scale to beat is

\[
\boxed{o(N/L).}
\tag{281.7}
\]

The inherited selector coefficient norms are

\[
\sum_q\frac{|c_R(q)|}{q}\ll(\log R)^2,
\qquad
\sum_q\frac{|c_R(q)|\tau(q)}q\ll(\log R)^4.
\tag{281.8}
\]

The exact trivial counting bound is

\[
|S_q(N)|\le \frac{NL}{q},
\qquad
S_q(N)=\sum_{m<N/q}\mu(m)\Lambda(N-qm).
\tag{281.9}
\]

Therefore a termwise absolute-value treatment would yield only

\[
\sum_q|c_R(q)S_q(N)|
\ll NL(\log R)^2,
\tag{281.10}
\]

which misses `N/L` by a factor

\[
L^2(\log R)^2\to\infty.
\tag{281.11}
\]

No such absolute-value or Cauchy step is used in the G281 rigidity proof.

### Lengths in the uncompressed family

Before compression:

\[
s\le R,
\qquad
P^+(h)\le R,
\qquad
q=sh.
\]

After the already-certified high-q truncation, only products `sh\le Q_A` need matter analytically. But the new retained-share lemma does not require this truncation: the coefficientwise vanishing of every nontrivial product fiber on `s_R(y)\le R` is exact for the full divisor family.

---

## Decomposition-sensitive weights: why they do not give a free legal average

The preceding argument allows arbitrary weights depending on `q=sh`, but not weights that distinguish two different factorizations of the same q. Could such a deformation provide a genuine average?

Let

\[
W=W(s,h)
\]

and define its compressed coefficient

\[
\boxed{
 c_{R,W}(q)
:=1_{P^+(q)\le R}
\sum_{\substack{s\mid q\\s\le R}}
\mu(s)W(s,q/s).
}
\tag{281.12}
\]

The resulting selector-like function is

\[
\nu_{R,W}=c_{R,W}*\mu.
\tag{281.13}
\]

### Rigidity of exact selector-preserving deformations

If this weighted deformation is claimed to be an exact rewriting of the original selector, then

\[
 c_{R,W}*\mu=c_R*\mu.
\]

Since

\[
\mu*1=\varepsilon,
\]

Dirichlet convolution by `mu` is injective. Convolving by the constant-one function yields

\[
\boxed{c_{R,W}=c_R.}
\tag{281.14}
\]

Therefore an exact one-packet selector-preserving deformation cannot create any new retained q>1 coefficient. If (281.14) fails, the weight has changed the arithmetic function being studied.

### Packetizations

One may split the original representations into finitely or countably many packets `W_j(s,h)` with

\[
\sum_jW_j(s,h)=1.
\]

Then

\[
\sum_j c_{R,W_j}(q)=c_R(q).
\tag{281.15}
\]

For every `q>1` with `rad(q)\le R`, the right side is exactly zero. Hence any nonzero q>1 contribution manufactured in one packet is canceled by other packets at the **same q** when the selector is reassembled.

This gives a reusable guardrail:

> A decomposition-sensitive packet can display an apparent q-family only by breaking an exact same-q Möbius cancellation. Treating such packets independently is not a new averaging theorem for the original selector; the omitted inter-packet cancellation must be restored.

This does not rule out a sophisticated analysis that keeps all packets jointly. It shows that any gain must come from an additional arithmetic variable or a genuinely global cross-share mechanism, not from the bare divisor factorization `q=sh` itself.

---

## Primary-source ledger

### External theorems actually used in the new G281 proof

**None.**

The core statements (281.1), (281.2), and (281.14) use only:

1. the exact already-certified identity `nu_R=(b_R*h_R)*mu`;
2. the finite Möbius divisor identity
   \[
   \sum_{s\mid q}\mu(s)=0\qquad(q>1);
   \]
3. `mu*1=epsilon` for injectivity of convolution by `mu`.

No new Bombieri--Vinogradov, zero-free-region, dispersion, sieve, or polynomial-Möbius theorem is invoked to prove the G281 no-go.

### Inherited project inputs, independently read

G281 independently read the certified project sources that establish the environment in which the lemma is applied:

- Parent Route116: reduction to the reflected prime-selector face;
- Parent Route117: one-sided transformed Type-I elimination and surviving fixed-target two-sign sectors;
- Parent Route118 and G243: exact `q=sh` compression, coefficient support, high-q truncation, and actual-modulus Type-I deletion;
- Parent Route120 and G246: reciprocal-zeta simple Mellin zero and exact selector projection;
- Parent Route121 and G247: q=1 support-gap/no-free-lunch statement;
- Parent Route122: current polynomial-Möbius theorem-interface near miss.

The new result does not rely on re-proving their external theorem inputs.

---

## Reusable statement

### Lemma G281-A — product-weight divisor-family rigidity

Let `R\ge2`,

\[
b_R(s)=\mu(s)1_{s\le R},
\qquad
h_R(h)=1_{P^+(h)\le R},
\qquad
c_R=b_R*h_R,
\]

and

\[
s_R(y)=\prod_{p\mid y,\ p\le R}p.
\]

For any integer `y\ge1` with `s_R(y)\le R` and any function `W(q)` on positive integers,

\[
\boxed{
\sum_{\substack{s\le R,\ P^+(h)\le R\\sh\mid y}}
\mu(s)W(sh)\mu(y/(sh))
=W(1)\mu(y).
}
\tag{281.A}
\]

The same remains true when `W` depends arbitrarily on auxiliary fixed parameters such as `N,d,k,y`.

#### Proof

Group by `q=sh`:

\[
\sum_{q\mid y}c_R(q)W(q)\mu(y/q).
\]

For `q>1` dividing `y`:

- if `P^+(q)>R`, then `c_R(q)=0`;
- if `P^+(q)\le R`, then `rad(q)|s_R(y)\le R`, so every squarefree divisor of `q` is `\le R`, hence
  \[
  c_R(q)=\sum_{s\mid q}\mu(s)=0.
  \]

Only `q=1` remains, and `c_R(1)=1`. QED.

### Lemma G281-B — selector-preserving decomposition rigidity

For an arbitrary factorization weight `W(s,h)`, define `c_{R,W}` by (281.12). If

\[
(c_{R,W}*\mu)(n)=\nu_R(n)
\qquad\text{for every }n,
\]

then

\[
\boxed{c_{R,W}=c_R.}
\tag{281.B}
\]

Hence an exact deformation of the `s,h` representation cannot create new q support.

#### Proof

`c_{R,W}*mu=c_R*mu`; convolve with `1`, using `mu*1=epsilon`. QED.

### Corollary G281-C — post-BV retained survivor is q=1 exactly

For the Route118 survivor multiplier (281.3), every retained share satisfies (281.4). Therefore the `q=sh` family does not average the hard retained component before the q=1 obstruction appears; it already equals that component exactly.

---

## Interpretation and sharp boundary of the certificate

G281 strengthens the existing no-free-lunch picture in one direction and leaves one route genuinely open.

### What is now ruled out

It is not enough to say:

- “do not localize q”;
- “use one fixed nonlocal q weight”;
- “keep the original `s,h` average instead of compressing to q”;
- “the post-Type-I threshold is sufficiently irregular that `s,h` may average it.”

On every retained additive share, all of these product-level ideas reduce exactly to q=1 by Lemma G281-A.

### What is not ruled out

The total Route118 sum contains q=1 terms on retained shares and correction-band terms on different, excluded shares. A theorem controlling only the **single full fixed coefficient vector `c_R`**, with no q-localization promise, could in principle exploit cancellation between those different arithmetic fibers.

That theorem would be weaker than singleton q=1 control. G281 does not prove it and does not prove such cross-share cancellation impossible.

The key point is narrower:

\[
\boxed{
\text{the bare divisor family }q=sh\text{ supplies no same-share averaging source on the hard selector support.}
}
\]

Any successful global cancellation must therefore use more than the divisor-family coordinate itself: e.g. a genuine dispersion mechanism across additive shares or the coupled `d,k,m` variables. Current audited theorems do not supply that fixed-target estimate.

---

## Goldbach

**OPEN.**

G281 proves a structural no-go for one proposed averaging source. It does not estimate the surviving fixed-target affine two-Möbius core and makes no claim of Goldbach closure.
