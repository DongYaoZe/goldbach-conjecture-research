# G836 RESULT — C4 swapped-target light-cone factorization of the ordinary H4 core

Date: 2026-09-01
Durable child: `goldbach-g836-260901`
Logical session: `s_85419d22d6de56597681dd61`

## Executive verdict

\[
\boxed{\textbf{NEW EXACT C4 TARGET-LINE / LIGHT-CONE REPARAMETERIZATION; NO FIXED-LOG H4 CLOSURE.}}
\]

G836 attacks the certified ordinary H4 square-discriminant/two-Liouville survivor by an algebraic route which does **not** use Salié completion, unary theta projection, or the fixed-target reflection packaging as an analytic input.

The main structural result is that, after the hostile-certified C4 cross-gcd factorization, the hard packet is exactly a pair of **swapped fixed-target affine Möbius representations**. Put

\[
\alpha:=kg,\qquad \beta:=ah,
\qquad (\alpha,\beta)=1,
\tag{836.1}
\]

and use the certified C4 anatomy

\[
E=gpA,\qquad E'=gqB,\qquad n=hqC,\qquad n'=hpD,
\tag{836.2}
\]

where the displayed factors are squarefree with the inherited pairwise coprimalities. Then the two physical endpoint equations are simply

\[
\boxed{\alpha pA+\beta qC=c_2,}
\tag{836.3}
\]

\[
\boxed{\alpha qB+\beta pD=c_2.}
\tag{836.4}
\]

Conversely, on the inherited C4 support, any legal pair of representations (836.3)--(836.4) automatically reconstructs the primitive determinant. Indeed

\[
\alpha(qB-pA)+\beta(pD-qC)=0,
\]

so coprimality in (836.1) forces

\[
\boxed{
s=\frac{qB-pA}{\beta}
=-\frac{pD-qC}{\alpha}\in\mathbb Z.
}
\tag{836.5}
\]

Hence

\[
X'=X+\beta s,\qquad Y'=Y-\alpha s,
\]

and the determinant follows identically:

\[
\boxed{XY'-X'Y=-c_2s.}
\tag{836.6}
\]

Thus the primitive determinant is not an extra nonlinear selector in this coordinate; it is the difference between two ordinary points on the same target line.

The four physical Möbius signs also tensorize exactly:

\[
\boxed{
\mu(E)\mu(E')\mu(n)\mu(n')
=
\bigl[\mu(A)\mu(C)\bigr]
\bigl[\mu(B)\mu(D)\bigr].
}
\tag{836.7}
\]

Equivalently, since

\[
M=p^2AD,\qquad M+c_2s=q^2BC,
\]

one recovers the certified two-Liouville packet as

\[
\lambda(M)\lambda(M+c_2s)
=\mu(A)\mu(C)\mu(B)\mu(D).
\tag{836.8}
\]

The second new exact feature is a **sum/difference linearization of the square-discriminant variables**. Choose one integral base solution

\[
\alpha X_0+\beta Y_0=c_2.
\]

All integral target-line points are

\[
X_v=X_0+\beta v,\qquad Y_v=Y_0-\alpha v.
\tag{836.9}
\]

Let the first endpoint be `v` and the second be `v'`. Then

\[
\boxed{s=v'-v.}
\tag{836.10}
\]

If `P=\alpha\beta=akgh` and

\[
z:=\alpha X_v-\beta Y_{v'},
\qquad z_0:=\alpha X_0-\beta Y_0,
\]

then

\[
\boxed{z=z_0+P(v+v').}
\tag{836.11}
\]

Thus the primitive determinant is the **difference coordinate**, while the G708/G715 discriminant root is the **sum coordinate**. The square equation becomes an identity:

\[
\boxed{
(c_2-Ps)^2-4P(X_vY_{v'})=z^2.
}
\tag{836.12}
\]

No square detector is needed to describe the populated set.

The C4 divisibility data sharpen this further. Since `(pq,\alpha\beta)=1` on the certified support, the conditions

\[
p\mid X_v,\qquad q\mid Y_v
\]

select one residue `v=v_{p,q}` modulo `pq`, while

\[
q\mid X_{v'},\qquad p\mid Y_{v'}
\]

select one residue `v'=v_{q,p}` modulo `pq`. Hence

\[
v=v_{p,q}+pq\,t,
\qquad
v'=v_{q,p}+pq\,u,
\tag{836.13}
\]

and for exact constants `A_0,B_0,C_0,D_0`,

\[
A=A_0+\beta q\,t,
\qquad
C=C_0-\alpha p\,t,
\tag{836.14}
\]

\[
B=B_0+\beta p\,u,
\qquad
D=D_0-\alpha q\,u.
\tag{836.15}
\]

Consequently

\[
\boxed{
s=\sigma_{p,q}+pq(u-t),}
\tag{836.16}
\]

\[
\boxed{
z=\zeta_{p,q}+Ppq(t+u).}
\tag{836.17}
\]

This is an exact lattice light-cone transform. Up to the inherited parity/residue conditions, `(s,z)` is the linear sum/difference image of `(t,u)`; there is no hidden divisor-function or square-root multiplicity.

The resulting ordinary H4 arithmetic is therefore best viewed, on a fixed cleaned outer state, as a weighted cross-Gram form

\[
\boxed{
\sum_{p,q}\sum_{t,u}
F_{p,q}(t)F_{q,p}(u)\,
\mathcal K^{\rm phys}_{p,q}(t,u),
}
\tag{836.18}
\]

where

\[
F_{p,q}(t)
=
\mu(A_0+\beta q t)
\mu(C_0-\alpha p t)
\tag{836.19}
\]

on the exact legal support, and `K_phys` retains every squarefree, exact-gcd, target-sieve, one-count, kappa/root-number and Fourier/localizer selector. The second endpoint is the same construction with `p,q` swapped.

This is genuinely different theorem-facing geometry from the Salié/theta pipeline: the square root is no longer detected spectrally; it is an output coordinate. It is also more specific than merely rewriting the packet as the G729 reflection sequence: the new content is the C4 **swapped target-representation factorization**, the exact sign tensorization, and the `(t,u) -> (s,z)` light-cone map.

However, no logarithmic saving follows automatically. Each factor `F_{p,q}` is itself a fixed-adversarial-target two-Möbius affine representation sequence

\[
\alpha pA+\beta qC=c_2.
\]

The easiest Fourier attempt has the wrong normalization. If a physical target-line box contains `J` legal parameter steps, then its ambient one-variable lengths satisfy schematically

\[
U\asymp \beta qJ,
\qquad
V\asymp \alpha pJ.
\]

Parseval alone gives the critical bound

\[
\sqrt{UV}\asymp J\sqrt{Ppq},
\tag{836.20}
\]

rather than `J` times a negative power of `log N`. Even granting the inherited classical uniform one-variable Möbius/Davenport estimate for one factor, the placement

\[
\|M_A\|_\infty\|M_C\|_1
\]

costs an additional `\sqrt J`-scale factor:

\[
\ll_B
\beta q\,J\sqrt{\alpha pJ}\,L^{-B},
\tag{836.21}
\]

so no fixed logarithmic exponent absorbs the macroscopic loss. This is the same sign-budget obstruction in a new coordinate: one-variable Fourier pseudorandomness is not a two-variable fixed-target covariance theorem.

A second tempting algebraic shortcut also fails cleanly. Before the H4 ratio cell is frozen, the exact integrated divisor coefficient has the form

\[
\mu(E)\log k\,
F_m\!\left(\log\frac{k}{E}\right),
\qquad m=kE.
\]

If the ratio localizer were removed and the **complete** factorization `E|m` restored, then

\[
\boxed{
\sum_{E\mid m}\mu(E)\log\frac mE=\Lambda(m).
}
\tag{836.22}
\]

Thus complete Möbius-divisor recombination does not create a new cancellation theorem; it simply undoes the H4 factorization and returns the original von Mangoldt/prime coefficient. Inside one strict balanced H4 ratio cell the divisor sum is truncated by the physical localizer, so (836.22) cannot be applied as a cancellation identity there.

Therefore G836 proves a real exact reparameterization but **not** an H4 estimate. The narrow successor is a fixed-target **swapped affine-Möbius cross-Gram theorem**: for some fixed `delta>0`, uniformly in every cleaned adversarial target state,

\[
\boxed{
\sum_{\omega}\sum_{p,q,t,u}
F_{\omega;p,q}(t)F_{\omega;q,p}(u)
\mathcal K^{\rm phys}_{\omega;p,q}(t,u)
\ll
\frac{Y^2}{d^2eK}(\log N)^{-\delta},
}
\tag{836.23}
\]

with the already-certified small-gcd / macroscopic-determinant restrictions and all physical signs retained. The theorem is allowed to exploit cancellation across the full internal outer-state family `(\alpha,\beta,p,q)` while keeping the Goldbach target fixed. It is strictly weaker than proving a pointwise Chowla theorem for every individual target-line sequence.

No audited current theorem supplies (836.23). In particular, frozen G731/G164 already certify the relevant quantifier obstruction for pointwise fixed-target two-Möbius correlations; G836 uses those only as inherited literature comparison, not as a positive analytic input.

\[
\boxed{\textbf{H4 remains OPEN. Binary Goldbach remains OPEN.}}
\]

---

## 1. Certified starting point

Use the hostile-certified ordinary H4 packet after target-ratio, same-side gcd, cross-gcd, and primitive-determinant cleanup. On one fixed target-gcd state `(d,e)`, retain

\[
g=(E,E'),\qquad h=(n,n'),\qquad (g,h)=1,
\qquad r=ghs,
\]

\[
E=gX,\quad E'=gX',\quad n=hY,\quad n'=hY',
\]

\[
X'-X=ahs,
\qquad
Y'-Y=-kgs,
\]

and

\[
kgX+ahY=kgX'+ahY'=c_2.
\tag{1.1}
\]

The exact primitive determinant is

\[
XY'-X'Y=-c_2s.
\tag{1.2}
\]

The natural unsaved scale is

\[
\mathfrak S_{d,e}\asymp\frac{Y^2}{d^2eK}.
\tag{1.3}
\]

All target-sieve, target-coprime, squarefree, one-count, localizer, kappa/root-number and Fourier-overlap factors remain present.

Frozen G685 gives the exact C4 cross-gcd anatomy. With

\[
p=(E,n'),\qquad q=(E',n),
\]

one has pairwise-coprime squarefree residual factors with (836.2). In particular

\[
X=pA,\quad X'=qB,\quad Y=qC,\quad Y'=pD.
\tag{1.4}
\]

Large `p,q` are already arbitrary-log incidence-negligible before signs are spent; G836 never triangle-restores an uncontrolled cross-gcd family.

Frozen G780 supplies the inherited primitive coprimality

\[
(kg,ah)=1,
\]

which is (836.1).

---

## 2. Swapped fixed-target representation theorem

Substituting (1.4) into the two endpoint equations (1.1) gives (836.3)--(836.4) directly.

Subtract them:

\[
\alpha(qB-pA)+\beta(pD-qC)=0.
\tag{2.1}
\]

Since `(alpha,beta)=1`, equation (2.1) implies

\[
\beta\mid qB-pA,
\qquad
\alpha\mid pD-qC.
\]

Defining `s` by (836.5) gives

\[
qB-pA=\beta s,
\qquad
pD-qC=-\alpha s.
\tag{2.2}
\]

These are exactly

\[
X'-X=ahs,
\qquad
Y'-Y=-kgs.
\]

Then

\[
\begin{aligned}
XY'-X'Y
&=X(Y-\alpha s)-(X+\beta s)Y\\
&=-s(\alpha X+\beta Y)\\
&=-c_2s,
\end{aligned}
\]

proving (836.6).

### Converse / one-count statement

Conversely, suppose a pair `(A,C)` and `(B,D)` satisfies (836.3)--(836.4) together with the inherited C4 squarefree/coprimality/support masks. Define `X=pA`, `Y=qC`, `X'=qB`, `Y'=pD`, and define `s` by (836.5). Then the endpoint increments and determinant are forced as above. Restoring

\[
E=gX,\quad E'=gX',\quad n=hY,\quad n'=hY',\quad r=ghs
\]

recovers at most one physical primitive tuple after the inherited positivity/dyadic/one-count selectors are applied.

Thus the C4 pair of target representations is an exact reparameterization of the primitive packet, not an ambient enlargement.

**Classification:** `proved_lemma / new G836 formulation`.

---

## 3. Exact sign tensorization

From (836.2) and the certified pairwise coprimalities,

\[
\mu(E)=\mu(g)\mu(p)\mu(A),
\]

\[
\mu(E')=\mu(g)\mu(q)\mu(B),
\]

\[
\mu(n)=\mu(h)\mu(q)\mu(C),
\]

\[
\mu(n')=\mu(h)\mu(p)\mu(D).
\]

Every one of `g,h,p,q` occurs exactly twice, so its sign squares to `1`. Therefore (836.7) follows.

The same C4 factorization gives

\[
M=XY'=p^2AD,
\qquad
M+c_2s=X'Y=q^2BC,
\]

and complete multiplicativity of Liouville yields (836.8).

The important point is chronological: no sign was discarded to obtain this factorization. The four original endpoint Möbius signs have merely been regrouped into two target-line endpoint signs.

**Classification:** `proved_lemma / exact sign-preserving tensorization`.

---

## 4. Light-cone linearization of `(s,z)`

Fix one integral solution `(X0,Y0)` to

\[
\alpha X+\beta Y=c_2.
\]

Because `(alpha,beta)=1`, all integral solutions are (836.9).

Let

\[
(X,Y)=(X_v,Y_v),
\qquad
(X',Y')=(X_{v'},Y_{v'}).
\]

The endpoint difference equations immediately give

\[
X'-X=\beta(v'-v),
\]

so comparison with `X'-X=beta s` proves (836.10).

Now define the G708/G715 root using one coordinate from each endpoint:

\[
z=\alpha X_v-\beta Y_{v'}.
\]

Then

\[
\begin{aligned}
z
&=\alpha(X_0+\beta v)-\beta(Y_0-\alpha v')\\
&=(\alpha X_0-\beta Y_0)+\alpha\beta(v+v'),
\end{aligned}
\]

which is (836.11).

Moreover

\[
\alpha X_v+\beta Y_{v'}
=c_2-P(v'-v)
=c_2-Ps.
\]

Hence

\[
\begin{aligned}
(c_2-Ps)^2-z^2
&=(\alpha X_v+\beta Y_{v'})^2
 -(\alpha X_v-\beta Y_{v'})^2\\
&=4\alpha\beta X_vY_{v'}\\
&=4PM,
\end{aligned}
\]

proving (836.12).

The square-discriminant equation is therefore the image of an ordinary linear target-line pair under sum/difference coordinates. This does **not** make the physical family sparse or small; it explains exactly why every populated tuple lies on a square.

**Classification:** `proved_lemma / new light-cone interpretation`.

---

## 5. C4 residue classes and explicit two-parameter affine forms

For the first endpoint, C4 requires

\[
p\mid X_v,\qquad q\mid Y_v.
\]

Because `(p,beta)=1`, the first congruence selects one `v mod p`; because `(q,alpha)=1`, the second selects one `v mod q`. Since `(p,q)=1`, CRT gives one residue

\[
v\equiv v_{p,q}\pmod{pq}.
\tag{5.1}
\]

Similarly the second endpoint conditions

\[
q\mid X_{v'},\qquad p\mid Y_{v'}
\]

select one residue

\[
v'\equiv v_{q,p}\pmod{pq}.
\tag{5.2}
\]

Writing (836.13), division by `p,q` gives (836.14)--(836.15). In particular

\[
\alpha pA_t+\beta qC_t=c_2
\]

for every integer `t`, and

\[
\alpha qB_u+\beta pD_u=c_2
\]

for every integer `u`.

Equations (836.16)--(836.17) follow by substitution into (836.10)--(836.11).

The linear map from `(t,u)` to the variable parts of `(s,z)` has matrix

\[
pq
\begin{pmatrix}
-1&1\\
P&P
\end{pmatrix},
\]

with nonzero determinant `-2P(pq)^2`. Hence on the inherited integer residue/parity lattice the map has no hidden multiplicity: legal `(s,z)` determines at most one `(t,u)`.

This is the cleanest G836 statement of what the square-discriminant root is doing physically.

**Classification:** `proved_lemma / exact CRT + linear algebra`.

---

## 6. The resulting arithmetic object

Define on the first target-line residue

\[
F_{p,q}(t)
:=
\mu(A_0+\beta qt)
\mu(C_0-\alpha pt),
\tag{6.1}
\]

and on the swapped residue

\[
F_{q,p}(u)
:=
\mu(B_0+\beta pu)
\mu(D_0-\alpha qu).
\tag{6.2}
\]

These formulas are interpreted with the exact squarefree/coprimality/support masks; values outside physical support are zero.

Then the arithmetic sign in the ordinary H4 pair is exactly

\[
F_{p,q}(t)F_{q,p}(u).
\tag{6.3}
\]

The physical determinant restriction is a restriction on `u-t`, while the discriminant root is a linear function of `u+t`. The Fourier-overlap/localizer coefficient remains an arbitrary **physical** function of both endpoint states; G836 never assumes it factors.

Therefore the correct theorem-facing object is (836.18), not the naked product of two independent sums.

When a populated `p=q` layer occurs, the swapped pair is the same coefficient geometry. In particular the `p=q=1` specialization has no built-in antisymmetric sign under endpoint swap: it becomes an autocorrelation of one fixed-target affine two-Möbius sequence. Hence no universal `p<->q` antisymmetry can be invoked to remove the hard channel.

**Classification:** exact reorganization; no analytic saving claimed.

---

## 7. No-go 1: one-variable additive Fourier cancellation loses the target-line scale

Ignore the extra physical kernel for the moment and consider one dyadic target-line representation

\[
S=\sum_{\alpha pA+\beta qC=c_2}\mu(A)\mu(C)V(A,C).
\]

Even for `V=1`, detecting the equation by a unit-circle integral gives a product of two one-variable Möbius exponential sums.

Suppose the legal target-line segment has `J` parameter values. Since one step changes

\[
A\mapsto A+\beta q,
\qquad
C\mapsto C-\alpha p,
\]

the ambient interval lengths are

\[
U\asymp \beta qJ,
\qquad
V_0\asymp \alpha pJ.
\tag{7.1}
\]

Cauchy/Parseval gives only

\[
|S|\lesssim\sqrt{UV_0}
\asymp J\sqrt{Ppq},
\]

which has no cancellation relative to `J`.

More aggressively, grant the inherited classical one-variable uniform Möbius Fourier estimate

\[
\|M_A\|_\infty\ll_B U L^{-B}
\]

for every fixed `B`. Pairing it with

\[
\|M_C\|_1\le\|M_C\|_2\asymp V_0^{1/2}
\]

gives (836.21). Relative to the natural `J` scale this loses a factor containing `J^{1/2}`. Since the ordinary H4 target-line is macroscopic, no fixed logarithmic exponent can pay that power loss.

This does not prove that the true two-Möbius sum is large. It proves only that **one-variable Fourier pseudorandomness plus a positive norm is insufficient**.

The actual H4 kernel in (836.18) makes the interface harder, not easier, unless its signed structure is exploited before positivity.

**Classification:** `proved normalization no-go for the naive Fourier/Davenport placement`.

---

## 8. No-go 2: complete divisor recombination only returns von Mangoldt

The integrated primitive projector identity used earlier in the H4 program shows that one physical factorization `m=kE` carries the divisor coefficient

\[
\mu(E)\log k
F_m\!\left(\log\frac{k}{E}\right).
\tag{8.1}
\]

A tempting G836 idea is to fix the complementary target variable and use

\[
kE=c_2-an
\]

to sum the Möbius sign over factor pairs `(k,E)`.

If one sums **all** factor pairs and removes the ratio localization, then exactly

\[
\sum_{E\mid m}\mu(E)\log(m/E)=\Lambda(m).
\tag{8.2}
\]

Thus the complete divisor sum is not small; it reconstructs the prime weight that the convolution had decomposed.

On a strict balanced H4 cell, however, the factor `F_m(log(k/E))` selects only a compact ratio window. The divisor sum is therefore incomplete, so (8.2) cannot be used to annihilate it. Summing enough cells to restore (8.2) simply reverses the H4 decomposition and returns the original prime-side problem.

This rules out the most direct “Möbius divisor sum equals zero” shortcut without making an impossibility claim about more sophisticated cross-cell recombination.

**Classification:** `exact algebraic no-go for complete divisor recombination as a new H4 saving`.

---

## 9. Literature interface

G836 does not use any external theorem positively to prove a logarithmic saving. All promoted statements in Sections 2--8 are exact algebra or normalization consequences of frozen project inputs.

For comparison only:

- frozen G731 records that current polynomial/affine Liouville theorems do not give a coefficient-height-uniform theorem for the prescribed moving H4 target line;
- frozen G164 records that current strong arbitrary-sequence Möbius shift machinery can produce almost-all-target reflection cancellation, but not the one prescribed adversarial target;
- frozen G729/G730 show analogous fixed-target and linked-AP mismatches in the reflection/divisor-pair coordinates.

G836 therefore does not promote any new literature attachment. Its contribution is to state a new exact internal theorem interface on which a future fixed-target aggregate theorem could act.

---

## 10. Sharp successor theorem

Let `Omega_C4(d,e)` be the exact cleaned ordinary-H4 outer family, including the hostile-certified bounds on `g,h,p,q`, the macroscopic primitive determinant condition, and every physical target/localizer/one-count/root-number selector.

For each `omega` define

\[
\alpha_\omega=k_\omega g_\omega,
\qquad
\beta_\omega=a_\omega h_\omega,
\]

and the exact target-line sequences (6.1)--(6.2).

A sufficient theorem is: for some fixed `delta>0`, uniformly for every fixed adversarial even target and every hard `(d,e)` state,

\[
\boxed{
\sum_{\omega\in\Omega_{C4}(d,e)}
\sum_{p,q}\sum_{t,u}
F_{\omega;p,q}(t)F_{\omega;q,p}(u)
\mathcal K^{\rm phys}_{\omega;p,q}(t,u)
\ll
\mathfrak S_{d,e}L^{-\delta}.
}
\tag{10.1}
\]

The theorem may exploit cancellation across all internal `(k,a,g,h,p,q)` states before the final absolute value. It must not average the Goldbach target itself.

This target is weaker than demanding pointwise cancellation in each individual representation sum

\[
\sum_t\mu(A_0+\beta qt)\mu(C_0-\alpha pt),
\]

and it is independent of any Salié/theta/root-modulus transform.

**Status:** OPEN.

---

## 11. Diagnostic checker

`outputs/G836/checker.py` is dependency-free and verifies the new identities on populated squarefree toy packets satisfying the exact gcd anatomy. Final run:

```text
PASS C4 swapped-target factorization cases=35000
PASS sign tensorization cases=35000
PASS light-cone sum/difference coordinate cases=35000
PASS endpoint residue-class linearization cases=35000
ALL_G836_DIAGNOSTIC_CHECKS_PASSED
```

The finite checks are diagnostic only; Sections 2--5 contain direct proofs.

---

## 12. Claim classification

| Claim | G836 status |
|---|---|
| hostile-certified primitive H4/C4 packet | **frozen input** |
| two swapped fixed-target equations (836.3)--(836.4) | **proved_lemma / new formulation** |
| primitive `s` forced by the two target representations | **proved_lemma / new** |
| determinant follows automatically from the paired target lines | **proved_lemma** |
| four physical Möbius signs tensorize as endpoint-pair signs | **proved_lemma / new organization** |
| G708 square root is the affine sum coordinate while `s` is the difference coordinate | **proved_lemma / new light-cone interpretation** |
| C4 divisibilities select one endpoint residue modulo `pq` | **proved_lemma** |
| `(t,u)->(s,z)` has hidden divisor/root multiplicity | **NO; exact injective lattice map after inherited residues** |
| square-discriminant rarity alone yields H4 saving | **NO; it is automatic in target-line coordinates** |
| `p<->q` swapping supplies a universal antisymmetric cancellation | **NO; populated diagonal layers have no such sign law** |
| one-variable Davenport/Fourier + positive norm closes the target-line pair | **NO; macroscopic normalization loss** |
| complete Möbius divisor recombination closes a balanced H4 cell | **NO; complete sum reconstructs `Lambda`, cell sum is truncated** |
| swapped affine-Möbius cross-Gram theorem (10.1) | **OPEN / narrow successor** |
| fixed negative logarithmic H4 saving | **NOT PROVED** |
| whole H4 | **OPEN** |
| binary Goldbach | **OPEN** |

---

## 13. Provenance

Project/frozen inputs directly read and hash-checked:

```text
96a07a8aa961424a5fcb8588c0745b688e83e8c88821cdd78935f8a74ecabfb5  tasks/G836.md
67fac6d6ac80dd8ba8158a0b240474d182701bcbe4b7fbc4e40ee5d4687e7ad3  00_RESEARCH_PROTOCOL.md
0ebdfd066249c817a8a0d604bc82edad2061eb19c4256133d3fcf8f1aa2a1b7b  outputs/G647/RESULT.md
b8e386ca3ad1c1644e97aa4ce9c7d4a1ef0b451792cbee59b96f83b38b271963  outputs/G685/RESULT.md
d76b1e6d9966d6664f689048d2e0ff0d8448c9305d2b0b7df06528b2c2419994  outputs/G708/RESULT.md
4d88f10bf5e6268e0f63c38baa7d038935fbc772b26ad41493af535121ee1f9f  outputs/G715/RESULT.md
61e1009321ffe551cd949ca92fcf39cf7012969d9e9170e25489d61a4ce55370  outputs/G729/RESULT.md
c6ad037cb7b321cbddc8bcbb208f5529c79c45968c5cf3e3912564135be35f33  outputs/G730/RESULT.md
1819d293b4e2eb86446c01cceb36429a42fc124daee7a5e60b3ac717c7d8d006  outputs/G731/RESULT.md
6f7591d3bc152e12a28cab769496471ab4d630b76e09652dcdf333bd0574de54  outputs/G780/RESULT.md
0e25f6c2862ab2b9732bf2bcc0d54576f2c0762915451630f471e3ca0e66eb41  outputs/G781/RESULT.md
```

At the start of G836, sibling tasks G833/G834/G835 had no output directories and were therefore not used as certified evidence.

No external theorem is used positively for a G836 saving. No target averaging is introduced. No Lean/lake command was used. No push was performed. All G836 writes are confined to `outputs/G836`.

## Parent-facing conclusion

G836 finds a genuinely ordinary algebraic coordinate beneath the square-discriminant presentation.

After the C4 cross-gcd split, the hard H4 tuple is exactly two swapped representations of the same fixed target:

\[
\boxed{
\alpha pA+\beta qC=c_2,
\qquad
\alpha qB+\beta pD=c_2.
}
\]

The primitive determinant is forced by their difference, the discriminant root is their affine sum coordinate, and the full four-Möbius sign tensorizes into the product of the two endpoint representation signs. In exact target-line parameters `(t,u)`,

\[
\boxed{
s=\sigma+pq(u-t),
\qquad
z=\zeta+Ppq(t+u).}
\]

So the perfect-square condition is not the essential nonlinear difficulty; it is an automatic light-cone identity for two ordinary target-line points.

The arithmetic difficulty that remains is sharper: a fixed-adversarial-target cross-Gram of two swapped affine two-Möbius sequences, with the physical H4 kernel still attached. One-variable Fourier/Davenport cancellation loses the macroscopic target-line scale, while complete divisor recombination merely reconstructs the original von Mangoldt coefficient.

This is a useful reorganization and a new theorem target, but not a logarithmic estimate.

\[
\boxed{\textbf{No H4 closure. Goldbach remains OPEN.}}
\]
