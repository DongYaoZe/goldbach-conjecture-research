# G586 PROVISIONAL — blind all-tau exact H4 primitive-collapse audit

Date: 2026-08-31
Durable child: `goldbach-g586-260831`
Logical session: `s_d7513906cf8a1593f22d9736`

## Blind status

This provisional was frozen **before reading `outputs/G581`, Route256, Route259, Route260, or any substantive G581-derived synthesis**. The derivation used only the G586 task statement, protocol, the pre-256 H4 projector definition from Route250, and elementary divisor/Möbius algebra. Route251 was opened only as a pre-256 tau=0 certified reference; its final editorial sentence merely repeats information already present in the G586 task (that a stronger all-tau candidate exists) and contains no formula or proof content from G581. No G581 mathematical content was used.

## Provisional verdict

**PROVISIONAL PASS — proved exact all-tau identity, with no whole-H4 closure.**

Let
\[
\mathcal P_q^{(\tau)}(m)
=\sum_{kE=m\atop (k,q)=1}
\mu(E)\log k\,(k/E)^{i\tau},
\qquad \tau\in\mathbb R,
\tag{P.1}
\]
and on one fixed physical H4 row put
\[
q=Bu,\qquad m=C-qn,
\qquad g=(q,C)=(q,m),
\qquad m=gM>0.
\tag{P.2}
\]
Then pointwise for every fixed target `C`, every positive `q,m`, every real `tau`,
\[
\boxed{
\mathcal P_q^{(\tau)}(gM)
=
1_{\mu(g)\ne0}
1_{(M,g)=1}
\mu(g)g^{-i\tau}
\mathcal P_1^{(\tau)}(M).
}
\tag{P.3}
\]
Equivalently, the left side vanishes **exactly** unless `g` is squarefree and `(M,g)=1`; on that support the entire remaining coprimality condition collapses and the projector becomes independent of the physical modulus except for the explicit factor `mu(g)g^{-i tau}`.

If the physical outer modulus weight contains `mu(q)`, then on its squarefree support `g|q` is automatically squarefree and
\[
\boxed{
\mu(q)\mathcal P_q^{(\tau)}(gM)
=
1_{(M,g)=1}
\mu(q/g)g^{-i\tau}
\mathcal P_1^{(\tau)}(M).
}
\tag{P.4}
\]
Thus the physical Möbius sign is preserved exactly; it is not erased by a positive norm or replaced by an unsigned multiplicity.

At `tau=0`,
\[
\mathcal P_1^{(0)}(M)
=(\mu*\log)(M)=\Lambda(M),
\tag{P.5}
\]
so (P.3) specializes to the certified tau=0 primitive face. For `tau ne 0`, `P_1^(tau)` is **not** Lambda and need not be supported only on prime powers; no prime-only claim is made.

---

## 1. Exact support proof

Since
\[
m=C-qn,
\]
we have the elementary row identity
\[
(q,m)=(q,C)=g.
\tag{P.6}
\]
Consider a nonzero summand on the left side of (P.3):
\[
kE=gM,
\qquad (k,q)=1,
\qquad \mu(E)\ne0.
\]
Because `g|q`, `(k,q)=1` implies `(k,g)=1`. Hence every prime-power contribution of `g` to `gM` must be carried by `E`.

But `mu(E)ne0` forces E squarefree. Therefore:

1. if some `p^2|g`, then E would have to contain `p^2`, impossible;
2. if `p|g` and `p|M`, then `p^2|gM`; again k cannot carry p, so E would have to contain `p^2`, impossible.

Thus every nonzero term forces
\[
\boxed{g\text{ squarefree},\qquad (M,g)=1.}
\tag{P.7}
\]
This is exact support, not an asymptotic deletion.

Conversely, assume (P.7). Every admissible E must contain every prime of g exactly once, so there is a unique factorization
\[
E=gE',
\qquad (E',g)=1,
\qquad kE'=M.
\tag{P.8}
\]
The map
\[
(k,E)\longleftrightarrow(k,E')
\]
is a bijection between nonzero left-side representations and divisors of M satisfying the reduced coprimality condition.

---

## 2. Why the reduced projector is P_1, not merely P_{q/g}

From (P.2) and (P.6),
\[
\gcd(q/g,M)=1.
\tag{P.9}
\]
Indeed
\[
\gcd(q,m)=\gcd(g(q/g),gM)=g\gcd(q/g,M)=g.
\]
Hence every divisor `k|M` automatically obeys
\[
(k,q/g)=1.
\tag{P.10}
\]
On the support (P.7), `(k,g)=1` also holds. Thus the original condition `(k,q)=1` becomes completely vacuous after the `E=gE'` extraction.

This is the exact **primitive collapse**: the residual projector is
\[
\mathcal P_1^{(\tau)}(M),
\]
not a moving-modulus projector.

---

## 3. Exact all-tau phase/sign calculation

On the support (P.7)--(P.8), squarefreeness and coprimality give
\[
\mu(gE')=\mu(g)\mu(E').
\]
Also
\[
(k/(gE'))^{i\tau}
=g^{-i\tau}(k/E')^{i\tau}.
\]
Therefore
\[
\begin{aligned}
\mathcal P_q^{(\tau)}(gM)
&=\sum_{kE'=M}
\mu(gE')\log k\,(k/(gE'))^{i\tau}\\
&=\mu(g)g^{-i\tau}
\sum_{kE'=M}\mu(E')\log k\,(k/E')^{i\tau}\\
&=\mu(g)g^{-i\tau}\mathcal P_1^{(\tau)}(M),
\end{aligned}
\]
which proves (P.3).

The proof is uniform in every real tau. Since `|g^{-i tau}|=1`, the collapse itself introduces no tau-dependent loss. No contour shift, zero-free theorem, or external analytic estimate is used.

---

## 4. Arbitrary smooth factor localizers

The identity is actually coefficient-level and survives arbitrary localizers before any Mellin inversion.

Let `W` be any bounded test function of the factor variables and scales, for example
\[
W\!\left(\frac{k}{K},\frac{E}{E_0},\frac{k/E}{R}\right),
\]
with arbitrary smooth compact support and controlled normalized derivatives. Define
\[
\mathcal P_{q,W}^{(\tau)}(gM)
=\sum_{kE=gM\atop(k,q)=1}
\mu(E)\log k\,(k/E)^{i\tau}
W\!\left(\frac{k}{K},\frac{E}{E_0},\frac{k/E}{R}\right).
\tag{P.11}
\]
Then the same bijection gives exactly
\[
\boxed{
\begin{aligned}
\mathcal P_{q,W}^{(\tau)}(gM)
&=1_{g\,sf}1_{(M,g)=1}\mu(g)g^{-i\tau}\\
&\quad\times
\sum_{kE'=M}\mu(E')\log k\,(k/E')^{i\tau}
W\!\left(
\frac{k}{K},
\frac{E'}{E_0/g},
\frac{k/E'}{gR}
\right).
\end{aligned}
}
\tag{P.12}
\]
Thus:

- the k-scale K is unchanged;
- the physical E-scale rescales exactly as
  \[
  \boxed{E_0\mapsto E_0/g;}
  \]
- a direct ratio scale `R` for `k/E` rescales as
  \[
  \boxed{R\mapsto gR;}
  \]
- in Mellin language the same change is encoded by the exact unit phase `g^{-i tau}`.

No separability of W is required. For a product localizer `W_K(k/K)W_E(E/E_0)` this reduces to the obvious `W_E(E'/(E_0/g))`. Normalized C-infinity seminorms are unchanged after relabeling the scale; there is no hidden positive power of g.

This also handles any finite smooth partition of the k/E factor box: each cell maps bijectively to its rescaled E'/ratio cell, with the same one-count coefficient.

---

## 5. Endpoint audit

The rescaling is exact even when `E_0/g` is near 1 or smaller than a nominal dyadic macroscopic threshold.

- If the rescaled integer support is empty, the corresponding original cell is empty.
- If only `E'=1` survives, it must be retained exactly; it cannot be dropped as a smooth-tail error.
- Boundary equality of a compact support is carried by the same bijection; there is no integration-by-parts boundary term generated by `E=gE'`.
- `k=1` is harmless because `log 1=0`.

Therefore the algebraic identity itself has no fixed-margin/end-point restriction. Any later analytic theorem applied to the rescaled cell may have one, and that later restriction must remain explicit.

---

## 6. Nonunit/gcd audit

There are two different gcd statements and both are exact:

1. `(M,g)>1` forces the projector to vanish by Möbius squarefree support.
2. `(M,q/g)=1` is automatic from `g=(q,m)` and makes the reduced k-coprimality condition vacuous.

No Dirichlet-character orthogonality, unit-residue replacement, or averaging over nonunit classes is used. In particular there is no hidden exceptional-character or principal-density term created by the collapse.

If q itself is squarefree because of the physical outer `mu(q)` support, then g is automatically squarefree; nevertheless retaining `1_{g sf}` in the standalone projector identity is the correct all-q statement.

---

## 7. Prime-power audit

The support mechanism concerns the Möbius factor E, not primality of k or M.

- `p^2|g` kills the projector exactly.
- `p|g` and `p|M` kills it exactly.
- proper prime powers and composites inside M are **not** killed for general tau.
- at `tau=0` only, the unrestricted convolution becomes `Lambda(M)`, which is supported on prime powers, not primes alone.

Thus an eventual H4 application that wants a prime rather than a von-Mangoldt/prime-power term still needs its separately audited prime-power subtraction. The all-tau identity itself does not perform that deletion.

For `tau ne 0`, it would be false to replace `P_1^(tau)(M)` by `Lambda(M)`; this is an explicit guardrail.

---

## 8. Fixed-target and row structure

C is the fixed physical target-dependent parameter. For each physical row q=Bu,
\[
g=(q,C)
\]
is frozen as n varies. Therefore:

- no target averaging is introduced;
- no n-dependent gcd family is created;
- the E-scale rescaling by g is rowwise fixed;
- the outer physical `mu(q)` / kappa sign remains pointwise and one-count.

The proof holds for every fixed adversarial C (and hence fixed adversarial N in the parent H4 geometry) for which the positive physical factorization m=C-qn is in support.

---

## 9. Diagnostic finite check

A transient finite test checked 30,856 combinations with

- `1<=q<45`, `1<=C<65`;
- all small n with `m=C-qn>0`;
- `tau in {0,0.37,-1.1,2.25}`;
- deliberately nontrivial independent k- and E-factor weights.

The exact transformed identity using `E=gE'` had maximum floating error about `3.18e-15`; every support-forbidden case had zero projector; a separate scan through `q<100,C<120` found zero failures of `(q/g,M)=1`.

This is diagnostic only. Sections 1--3 are the proof.

---

## 10. Provisional classification and scope

**Claim status: `proved_lemma`.** Equation (P.3), its weighted form (P.12), squarefree-g/(M,g)=1 support, and the physical outer-sign form (P.4) are exact elementary identities.

What this would certify if G581 agrees after unblinding: the proposed all-tau primitive-collapse **component/reduction** is hostile-certified at the algebraic and localizer interface.

What it does **not** prove:

- no whole H4 deletion;
- no estimate for the surviving fixed-target `P_1^(tau)(M)` correlation;
- no automatic prime-only replacement for tau not equal to 0;
- no endpoint theorem beyond whatever later analytic input actually supplies;
- no Goldbach proof.

\[
\boxed{\text{Goldbach remains OPEN.}}
\]
