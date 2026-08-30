# G180 RESULT — Chapman–Mudgal determinant counting does not control the Route090 high-high second moment

Date: 2026-08-30  
Durable child: `goldbach-g180-260829`  
Logical session: `s_1975135d50297cb869bb303f`

## Executive verdict

**NO-MATCH.** Chapman–Mudgal, arXiv:2605.15434v1, does not yield the Route090 diagonal-order second moment on any nonempty relative-open beyond-root factor box, either as a black-box determinant count or through the paper's special Ramanujan-sum physical-space mechanism.

The exact determinant reduction exists and is cleaner than a heuristic analogy. If

\[
ba_1+dc_1=N,\qquad ba_2+dc_2=N,
\]

put

\[
\Delta_{12}:=a_1c_2-a_2c_1.
\]

Then exactly

\[
\boxed{b\Delta_{12}=N(c_2-c_1),\qquad d\Delta_{12}=N(a_1-a_2).}
\tag{G180.1}
\]

Writing `g=(b,d)`, `b=gb_0`, `d=gd_0`, `(b_0,d_0)=1`, every pair has

\[
a_1-a_2=d_0k,\qquad c_1-c_2=-b_0k,
\]

and hence

\[
\boxed{\Delta_{12}=\frac Ng\,k.}
\tag{G180.2}
\]

Thus a fixed `(g,k)` really does produce a determinant equation for the quadruple `(a_1,c_2,a_2,c_1)`.

However, three independent obstructions are fatal.

1. **The square-root-cancellation symmetry is on the wrong sign geometry.** The Route quadruple has all four variables positive and satisfies the **difference-type** equation
   \[
   a_1c_2-a_2c_1=\Delta_{12}.
   \]
   In Chapman–Mudgal's proof of Theorem 1.3, when the determinant target is `X^2+Delta`, the positive difference-type solutions are first shown to be sparse; the Ramanujan-sum Lemma 8.1 is then applied to the **additive-type** positive equation. The almost-complete residue interval `|I_u|=u+O(|Delta|/(dX))` which creates the square-root error therefore does not occur in the Route090 positive determinant subfamily.

2. **Even ignoring the sign mismatch, `h_det=X^2+O(X)` hits only an endpoint-thin set of Route difference parameters.** If `X` is a common Chapman–Mudgal radius containing `a_i\asymp A` and `c_i\asymp C`, then necessarily
   \[
   X\asymp \max(A,C).
   \]
   The Route determinant scale is at most `AC`. Hence the special condition `|\Delta_{12}-X^2|\ll X` can occur at power scale only when `A\asymp C`; if `|\log_N A-\log_N C|` is bounded below, then `AC=o(X^2)` and the special regime is empty. Thus it cannot contain a relative-open two-dimensional exponent box. On the balanced line, (G180.2) turns the special window into
   \[
   \left|k-\frac{gX^2}{N}\right|\ll \frac{gX}{N}.
   \tag{G180.3}
   \]
   But `g\le\min(B,D)` and, for the coordinate paired with `X`, `BX\ll N` or `DX\ll N`; hence `gX/N=O(1)`. So the square-root window contains only `O(1)` integer `k` values. In a genuine beyond-root box the lattice length is
   \[
   T_g\asymp \frac{Ng}{BD},
   \]
   which is a positive power for the dominant small-`g` layers. The bulk `\asymp T_g` off-diagonal shifts remain untouched. The special `k` values, when they exist, lie at the extremal-displacement scale and are already an endpoint-thin portion of the pair overlap.

3. **The determinant count loses exactly the power that Route090 needs.** For fixed `g` there are `\ll BD/g^2` short-factor pairs and a fixed admissible displacement `k` leaves `O(T_g)` base points. Hence the native unweighted Route pair count at one `k` is
   \[
   \frac{BD}{g^2}T_g\asymp \frac Ng.
   \tag{G180.4}
   \]
   In the balanced case `A\asymp C\asymp X`, Chapman–Mudgal's full determinant surface at one determinant has a main term of order `X^2`. But
   \[
   X^2\asymp \frac Ng\,T_g
   \tag{G180.5}
   \]
   on the same scale. Thus forgetting the common-slope/fixed-target constraints and applying a full determinant count enlarges the one-`k` family by a factor `T_g`—**exactly the full lattice-length factor that G169 showed Route090 must save**. Summing over the `\asymp T_g` displacement values therefore cannot produce diagonal order.

There is a further parity/weight obstruction before one can try to use the Chapman–Mudgal error term instead of its main term. Expanding the Route090 second moment gives the signed coefficient

\[
\mu(a_1)\mu(c_1)\mu(a_2)\mu(c_2)
\]

with smooth weights. Chapman–Mudgal counts unweighted lattice points. Their physical-space argument begins by counting an ordinary arithmetic progression exactly by interval length plus sawtooth errors, and the special Lemma 8.1 completes an **unweighted** interval to a complete residue system before invoking Ramanujan sums. Inserting the four Möbius factors turns that inner progression into a weighted affine Möbius correlation; the Ramanujan completion disappears. Taking absolute values discards the Möbius signs and returns to the trivial Route scale `N^2/(BD)`.

Consequently no theorem in arXiv:2605.15434 supplies a positive G180 factor box. The required replacement theorem would have to preserve the slope/fixed-target incidence and the four Möbius weights and prove diagonal-order dispersion directly, rather than count the ambient determinant surface.

Goldbach remains open.

---

## 1. Route090 normalization and exact lattice

On a smooth high-high box

\[
a\asymp A,\quad c\asymp C,\quad b\asymp B,\quad d\asymp D,
\qquad AB\asymp CD\asymp N,
\]

Route090 writes

\[
AC=N^{1+\delta},\qquad BD=N^{1-\delta},\qquad \delta>0,
\]

and seeks

\[
\boxed{
\sum_{b\asymp B}\sum_{d\asymp D}|M_{b,d}(N)|^2
\ll N(\log N)^C,
}
\tag{1.1}
\]

where

\[
M_{b,d}(N)=\sum_{ba+dc=N}\mu(a)\mu(c)W_{b,d}(a,c).
\]

Fix `b,d`, put `g=(b,d)`, and assume `g|N`. Write

\[
b=gb_0,\qquad d=gd_0,\qquad (b_0,d_0)=1.
\]

After division by `g`, one particular solution `(a_*,c_*)` generates every integer solution by

\[
a=a_*+d_0t,\qquad c=c_*-b_0t.
\tag{1.2}
\]

The active smooth `t` interval has length

\[
T_g\asymp \min(A/d_0,C/b_0)\asymp \frac{Ng}{BD}.
\tag{1.3}
\]

For a fixed gcd layer, the number of `(b,d)` pairs is `\ll BD/g^2`. Thus the second-moment diagonal is

\[
\frac{BD}{g^2}T_g\ll \frac Ng,
\]

and summing `g|N` gives `N\log^{O(1)}N`. The trivial full second moment instead gives

\[
\frac{BD}{g^2}T_g^2\asymp \frac{N^2}{BD}
\tag{1.4}
\]

per relevant layer up to divisor/logarithmic factors. With `BD=N^{1-\delta}`, this is `N^{1+\delta+o(1)}`. Therefore a genuine power box needs essentially one entire factor `T_1\asymp N^\delta` of cancellation in the dominant primitive layer.

---

## 2. Exact determinant/divisibility identities

Take two solutions with the same `(b,d)`:

\[
ba_1+dc_1=N,\qquad ba_2+dc_2=N.
\tag{2.1}
\]

Multiplying the first equation by `c_2`, the second by `c_1`, and subtracting gives

\[
b(a_1c_2-a_2c_1)=N(c_2-c_1).
\tag{2.2}
\]

Multiplying the first by `a_2`, the second by `a_1`, and subtracting gives

\[
d(c_1a_2-c_2a_1)=N(a_2-a_1),
\]

which is equivalently

\[
d(a_1c_2-a_2c_1)=N(a_1-a_2).
\tag{2.3}
\]

These are exactly the identities proposed in the packet; no sign correction is needed with the convention

\[
\Delta_{12}=a_1c_2-a_2c_1.
\]

Subtracting (2.1) also gives

\[
b_0(a_1-a_2)+d_0(c_1-c_2)=0.
\]

Therefore for a unique integer `k`,

\[
a_1-a_2=d_0k,\qquad c_1-c_2=-b_0k.
\tag{2.4}
\]

Substitution in (2.2) or (2.3) yields

\[
\Delta_{12}=\frac Ng k.
\tag{2.5}
\]

Conversely, when `\Delta_{12}\ne0`, the common short coefficients are reconstructed from the ordered quadruple by

\[
\boxed{
 b=\frac{N(c_2-c_1)}{\Delta_{12}},\qquad
 d=\frac{N(a_1-a_2)}{\Delta_{12}}.
}
\tag{2.6}
\]

Thus integrality, positivity, dyadic support `b\asymp B,d\asymp D`, and the common-target condition are strong extra incidence restrictions inside the ambient determinant surface. Chapman–Mudgal's `T(h,X)` does not impose them.

The diagonal `k=0` corresponds to `\Delta_{12}=0`; G180 concerns the off-diagonal `k\ne0`.

---

## 3. Exact Chapman–Mudgal theorem shape

Primary source: Jonathan Chapman and Akshat Mudgal, *Counting solutions to the quadratic determinant equation*, arXiv:2605.15434v1, 14 May 2026.

For

\[
T(H,X)=\#\{\mathbf x\in[-X,X]^4\cap\mathbb Z^4:Q(\mathbf x)=H\},
\]

where `Q` is the split determinant form, Theorem 1.1 proves

\[
T(H,X)=\sigma_\infty(H/X^2)\,\mathfrak S_H X^2
+O_\varepsilon(X^{3/2+\varepsilon}).
\tag{3.1}
\]

Theorem 1.3 writes `Delta=H-X^2` and proves

\[
T(H,X)=\left(\frac8{\zeta(2)}-4\right)
\left(\sum_{r\mid H}\frac1r\right)X^2
+O_\varepsilon\!\left(X^{1+\varepsilon}+X^\varepsilon|\Delta|\right).
\tag{3.2}
\]

Hence the advertised square-root error is obtained when

\[
H=X^2+O(X).
\tag{3.3}
\]

The proof mechanism matters. The paper splits signed solutions into positive **additive-type** equations and positive **difference-type** equations. In Section 8, for `H=X^2+Delta`, the difference-type contribution is bounded first by an elementary divisor argument. The proof then says it suffices to estimate additive-type solutions. For those additive solutions, the sawtooth cross-section for each modulus `u` has an interval `I_u` satisfying

\[
|I_u|=u+O\!\left(\frac{|\Delta|}{dX}\right).
\tag{3.4}
\]

Lemma 8.1 adds/removes the short discrepancy to make `I_u` a complete interval modulo `u`; the complete exponential sum becomes a Ramanujan sum. This is the source of the `X^{1+\varepsilon}` error.

This is not a general determinant-surface cancellation principle. It is an endpoint symmetry of an unweighted additive-type positive lattice count in a common sharp cube.

---

## 4. Sign geometry: Route090 lands in the part Section 8 discards, not the Ramanujan part

For `k>0`, (2.5) is

\[
a_1c_2-a_2c_1=\frac Ngk>0,
\qquad a_1,a_2,c_1,c_2>0.
\tag{4.1}
\]

This is exactly a positive **difference-type** determinant equation. If `k<0`, swapping the ordered pair changes the sign and returns to (4.1). Thus orientation does not turn the Route family into the positive additive-type equation on which Lemma 8.1 operates.

This distinction is structural, not cosmetic. In Chapman–Mudgal's `H=X^2+Delta` geometry, a positive difference of two products near the maximal common-box product is an endpoint configuration; it is sparse. The nontrivial complete-residue symmetry appears only after the sign decomposition has moved to the positive additive equation.

Therefore the key G180 hope—reuse the same Ramanujan-sum physical-space mechanism on the Route determinant pairs—fails before any epsilon bookkeeping.

---

## 5. Common radius and exponent geometry

Write

\[
A=N^\alpha,\qquad C=N^\gamma,
\qquad s=\alpha+\gamma=1+\delta,
\qquad m=\max(\alpha,\gamma).
\]

Any direct use of Chapman–Mudgal must choose a common radius satisfying

\[
X\gg \max(A,C)=N^m.
\tag{5.1}
\]

On the Route family the determinant support from (2.5) and (1.3) is

\[
|\Delta_{12}|\ll \frac Ng T_g
\asymp \frac{N^2}{BD}
\asymp AC=N^s
\tag{5.2}
\]

up to the fixed smooth/product-share constants.

The square-root regime requires a determinant of size `X^2\asymp N^{2m}`. Since `s\le2m`, equality at exponent level is possible only when

\[
s=2m\iff \alpha=\gamma.
\tag{5.3}
\]

If, say, `\alpha\ge\gamma+\eta` for fixed `\eta>0`, then

\[
\frac{AC}{X^2}\ll N^{-\eta},
\]

so every Route determinant has

\[
|\Delta_{12}-X^2|\asymp X^2.
\]

The special error term in (3.2) then degenerates to `O(X^{2+\varepsilon})`; there is no square-root phenomenon.

Accordingly the special Chapman–Mudgal geometry can at most meet a thin balanced locus `A\asymp C`. It cannot certify a relative-open factor-exponent box beyond the Route094 boundary.

---

## 6. Even on the balanced locus, the special determinant window contains only O(1) lattice shifts

Assume `A\asymp C\asymp X`. Then `B,D\asymp N/X` up to product-share constants and

\[
T_g\asymp \frac{Ng}{BD}\asymp \frac{gX^2}{N}.
\tag{6.1}
\]

By (2.5), the condition `\Delta_{12}=X^2+O(X)` becomes

\[
\frac Ng k=X^2+O(X),
\]

or

\[
k=\frac{gX^2}{N}+O\!\left(\frac{gX}{N}\right).
\tag{6.2}
\]

Because `g\le\min(B,D)\ll N/X`,

\[
\frac{gX}{N}=O(1).
\tag{6.3}
\]

Hence there are only `O(1)` integer displacements `k` in the entire Chapman–Mudgal square-root window. For the primitive layer `g=1` and every high-high exponent `X=N^t` with `t<1`, the window width is actually `N^{t-1}=o(1)`.

By contrast, a genuine beyond-root symmetric box has

\[
t>1/2,\qquad \delta=2t-1>0,
\qquad T_1\asymp N^{2t-1}=N^\delta.
\tag{6.4}
\]

Thus `N^\delta` off-diagonal displacement values must be controlled, while the special determinant symmetry can see at most a bounded number. The center in (6.2) is itself of order `T_g`; therefore those values are at the extremal-displacement scale of the one-dimensional Route lattice. They do not represent the bulk of the second moment.

No epsilon choice changes this support mismatch.

---

## 7. The precise normalization loss from forgetting `(b,d)`

The cleanest quantitative no-match certificate comes from counting at a fixed displacement.

For a fixed gcd `g`, there are at most

\[
\ll \frac{BD}{g^2}
\]

pairs `(b,d)` in the dyadic box. For one admissible `k`, each such pair has at most `O(T_g)` choices of the base lattice point. Therefore the native unweighted Route pair family at fixed `(g,k)` has size

\[
\ll \frac{BD}{g^2}T_g
\asymp \frac Ng.
\tag{7.1}
\]

This is already diagonal order per displacement family.

Now drop the reconstruction restrictions (2.6) and count every determinant quadruple in a common radius `X`. In the balanced case Chapman–Mudgal's main term has size

\[
\asymp X^2.
\tag{7.2}
\]

But by (6.1),

\[
X^2\asymp \frac Ng T_g.
\tag{7.3}
\]

Thus the ambient determinant surface is larger than the native fixed-`k` Route family by the factor

\[
\boxed{T_g.}
\tag{7.4}
\]

That is exactly the missing Route090 power. G169 independently found that summing all shifts trivially produces `N^2/(BD)` and diagonal order requires saving one complete lattice length `T_g`. The Chapman–Mudgal embedding discards the slope/incidence information and immediately pays back that entire factor.

The identities (2.6) explain geometrically where the factor went: an arbitrary determinant solution ranges over many rational slopes, while a Route pair must reconstruct the one short slope `(b,d)` and must hit the same fixed target `N` twice.

---

## 8. Möbius weights prevent use of the determinant asymptotic error

One might try to answer the previous objection by saying that only the Chapman–Mudgal **error** `X^{3/2+\varepsilon}` or `X^{1+\varepsilon}` is needed, not the positive `X^2` main. There is no valid subtraction that permits this.

The Route second moment is

\[
\sum_{b,d}\sum_{a_1,c_1,a_2,c_2}
\mu(a_1)\mu(c_1)\mu(a_2)\mu(c_2)
W(a_1,c_1,a_2,c_2)
\mathbf 1_{ba_i+dc_i=N}.
\tag{8.1}
\]

Chapman–Mudgal proves an asymptotic for

\[
\sum_{x_1,x_2,x_3,x_4}1_{Q(x)=H},
\]

not for (8.1). Its `X^2` main is the local-density main of an auxiliary **unweighted determinant surface**. It is not one of Route085's original Goldbach zero-mode/global-major terms, and there is no identity that subtracts it from the four-Möbius second moment.

The physical-space proof makes the same issue visible earlier. For fixed primitive `u,v`, Chapman–Mudgal counts the number of unweighted coefficient pairs in an interval/arithmetic progression, writing

\[
\#\{s\in[U,V]\}=(V-U)+\text{sawtooth terms}.
\]

In the special regime an interval of length `u+O(\sigma)` is completed modulo `u`, and the complete exponential sum is a Ramanujan sum. If the Route four-Möbius coefficient is inserted, the inner sum is instead a weighted affine Möbius correlation. It is no longer a complete Ramanujan sum, even if the underlying set of residue classes is complete.

Therefore:

- keeping signs gives an unproved Möbius cancellation problem;
- taking absolute values erases the four signs and returns to the trivial `N^2/(BD)` scale;
- subtracting the Chapman–Mudgal geometric main is not licensed.

This is the parity/weight version of the normalization obstruction.

---

## 9. Generic Theorem 1.1 also gives no box

Away from `H=X^2`, Theorem 1.1 supplies the unweighted asymptotic (3.1) with error `X^{3/2+\varepsilon}`. This does not help G180 because its positive main `\asymp X^2` remains.

For example, on the symmetric beyond-root line

\[
A=C=X=N^t,\qquad t>1/2,
\]

one has

\[
X^2=N^{2t}=N^{1+\delta}.
\]

For any fixed `\delta>0`, even choosing `\varepsilon=\delta/100` leaves the determinant main at `N^{1+\delta}`. The Route090 target is only `N\log^C N`. No epsilon propagation can turn an unweighted `X^2` main into diagonal order.

The special Theorem 1.3 does not repair this: the full signed-cube count still has an `X^2` main, while the positive difference-type subfamily corresponding to Route090 is merely an endpoint-sparse piece and does not inherit Lemma 8.1's additive Ramanujan cancellation.

Hence the task packet's conditional epsilon audit is **not triggered**: no theorem produces a positive factor box to which an `\varepsilon(\delta)` can be legally attached.

---

## 10. gcd, support, multiplicity, and endpoint audit

### External gcd

The Route gcd is `g=(b,d)|N`; it changes the determinant spacing to `(N/g)\mathbb Z` and the lattice length to `T_g\asymp Ng/(BD)`. Chapman–Mudgal's internal gcd decompositions concern determinant variables and do not replace this external layer. Summing `g|N` is harmless only after a bound of order `N/g` per layer is obtained; the ambient determinant main does not have that normalization.

### Primitivity

The Route variables `a_i,c_i` need not form primitive pairs. The Möbius weights make each nonzero variable squarefree when it contributes, but do not impose pairwise coprimality. Chapman–Mudgal counts all gcd patterns, so this is not an obstacle to a crude upper bound; it is an additional incompatibility if one tries to identify exact singular-series mains with the signed Route sum.

### Signs and positivity

The second moment is globally nonnegative, but its off-diagonal expansion has signed four-Möbius coefficients. The determinant equation for positive Route variables is difference-type. The special physical-space cancellation in Section 8 is additive-type.

### Smooth/dyadic support

Chapman–Mudgal's theorem is a common sharp cube. Route090 uses separate smooth dyadic shells and short-factor-dependent weights. Enlarging a shell to the common cube is legal only for a positive upper count and loses the thin incidence information. It cannot be used to preserve Möbius cancellation.

### Coefficient multiplicity

For `\Delta_{12}\ne0`, equation (2.6) reconstructs at most one `(b,d)` from an ordered determinant quadruple. Most ambient determinant quadruples do not reconstruct positive integral `b,d` in the desired dyadic ranges. The Chapman–Mudgal main counts them anyway. This discarded arithmetic incidence is the source of the factor `T_g` in Section 7.

---

## 11. No nonempty beyond-root box

Combining Sections 4–10 gives a stronger negative statement than “the theorem hypotheses look different.”

**Proposition (G180 no-match certificate).** Let a Route090 factor box satisfy

\[
AB\asymp CD\asymp N,\qquad AC=N^{1+\delta+o(1)},\qquad \delta>0.
\]

No application of Chapman–Mudgal Theorem 1.1 or Theorem 1.3, and no direct reuse of the Section 8 Ramanujan-completion mechanism as presently proved, yields

\[
\sum_{b\asymp B,d\asymp D}|M_{b,d}(N)|^2
\ll N(\log N)^C
\]

uniformly for every fixed admissible target `N` on any relative-open factor-exponent region.

Proof certificate:

1. the exact determinant is `(N/g)k`;
2. a common radius is `X\asymp\max(A,C)`;
3. `H\approx X^2` is power-compatible only on the balanced locus `A\asymp C`, not an open exponent box;
4. on that locus the `O(X)` determinant window corresponds to only `O(1)` displacement values, versus `T_g` required shifts;
5. the Route positive determinant subfamily is difference-type, whereas the Ramanujan mechanism is applied to additive-type solutions;
6. the full unweighted determinant surface at one shift is larger than the native Route incidence family by the exact missing factor `T_g`;
7. the four Möbius weights prevent subtracting the ambient determinant main or using the unweighted complete-residue sum.

The remaining bulk off-diagonal therefore stays at the G169 trivial normalization `N^2/(BD)` absent genuinely new input.

---

## 12. Sharpened theorem shape that would actually move Route090

A useful determinant-flavoured theorem would need to retain, rather than discard, the thin incidence conditions. One acceptable schematic form is the Route090 target itself:

\[
\sum_{\substack{b\asymp B,d\asymp D\\(b,d)\mid N}}
\left|
\sum_{ba+dc=N}\mu(a)\mu(c)W_{b,d}(a,c)
\right|^2
\ll N(\log N)^C.
\tag{12.1}
\]

In determinant variables, an equivalent useful theorem would have to control a signed sum over

\[
\Delta=a_1c_2-a_2c_1,
\]

while simultaneously imposing

\[
\frac{N(c_2-c_1)}{\Delta}\asymp B,
\qquad
\frac{N(a_1-a_2)}{\Delta}\asymp D,
\]

with both ratios positive integers, the same fixed target `N`, the dyadic/smooth supports, the external gcd layers, and the coefficient

\[
\mu(a_1)\mu(c_1)\mu(a_2)\mu(c_2).
\]

A physical-space analogue of Chapman–Mudgal would additionally need a cancellation statement for **Möbius-weighted complete residue intervals**, uniformly through the full `|k|\ll T_g` family, not just determinant targets within `O(X)` of `X^2`.

That would be a genuinely new parity/dispersion theorem. The current Chapman–Mudgal paper does not contain it.

---

## 13. Parent-safe promotion

Safe conclusion for synthesis:

> For two Route090 solutions with the same short pair `(b,d)`, the exact determinant identity is `a_1c_2-a_2c_1=(N/g)k`, where `g=(b,d)` and `k` is the one-dimensional lattice displacement. This gives a genuine determinant reformulation but not a Chapman–Mudgal attachment. A common determinant radius is `X=max(A,C)`, so the special `H=X^2+O(X)` regime is power-compatible only on the balanced factor locus and maps to at most `O(1)` extremal displacement values because `gX/N=O(1)`. More decisively, the Route quadruple is a positive difference-type determinant solution, while Chapman–Mudgal's Section 8 Ramanujan completion acts on additive-type solutions after the difference-type part is bounded separately. Dropping the fixed-slope/common-target conditions and applying the full determinant count gives an `X^2` main; in the balanced box this equals `(N/g)T_g`, a factor `T_g` larger than the native fixed-shift Route count `N/g`, exactly the missing Route090 lattice-length saving. The four Möbius weights also destroy the unweighted complete-residue/Ramanujan step. Hence no relative-open beyond-root box is covered by arXiv:2605.15434.

No Goldbach claim is made.

---

## 14. Source provenance

Directly read:

1. `00_RESEARCH_PROTOCOL.md`, SHA-256 `67fac6d6ac80dd8ba8158a0b240474d182701bcbe4b7fbc4e40ee5d4687e7ad3`.
2. `tasks/G180.md`.
3. Routes 088–094, in particular Route090 SHA-256 `7a01b322984d3dd808ff9b10e51e7f050031274813b412c5ed9716b9a79f0f2b` and Route094 SHA-256 `a13092bd1874f27eb0cc92c85f6f5d2c4167cc35493330597b47695a3e91524f`.
4. G165–G169; in particular G169 `RESULT.md` SHA-256 `609be6eff28b0e6ba3056bf9b2b75dba28d99ea7a5101ab34607059db59ab92a`.
5. Jonathan Chapman and Akshat Mudgal, *Counting solutions to the quadratic determinant equation*, arXiv:2605.15434v1 (14 May 2026), directly read from the primary arXiv HTML source `https://arxiv.org/html/2605.15434`; especially Theorems 1.1 and 1.3, the proof outline, Sections 3, 4, 6, and Section 8 / Lemma 8.1.

No Lean/lake command was run. No push was performed. All G180-owned writes are under `outputs/G180/`.
