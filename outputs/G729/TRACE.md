# G729 TRACE — H4 common-discriminant linked-reflection Liouville attack

Date: 2026-09-01
Durable child: `goldbach-g729-260831`
Logical session: `s_ebd542b94bdd3f54ea20c749`

## T00 — protocol, fences, and source status

Read `00_RESEARCH_PROTOCOL.md` and `tasks/G729.md` before substantive work. G729 is not STRICT BLIND. No unfinished sibling RESULT was used as certified evidence. At the time of the sibling check, G727/G728/G730/G731 had no RESULT.md. Frozen G708 was used after validating its `RESULT.sha256`; hostile-certified Route345/Route331/Route329 ancestry and strict-blind G685 were also read.

Hard constraints retained throughout: fixed adversarial even N; no target averaging; no Lean/lake; no push; no reuse of a physical sign after positivity; only G729-owned writes under `outputs/G729`.

Frozen/project input hashes checked:

```text
d76b1e6d9966d6664f689048d2e0ff0d8448c9305d2b0b7df06528b2c2419994  outputs/G708/RESULT.md
b8e386ca3ad1c1644e97aa4ce9c7d4a1ef0b451792cbee59b96f83b38b271963  outputs/G685/RESULT.md
```

Classification: protocol / provenance.

---

## T01 — certified primitive starting point

Use the hostile-certified ordinary-H4 cleanup and the frozen G708 factor switch. For one hard target-gcd state, after same-side gcd peeling write

\[
E=gX,\quad E'=gX',\quad n=hY,\quad n'=hY',\qquad r=ghs,
\]

with

\[
X'-X=ahs,\qquad Y'-Y=-kgs,
\]

\[
kgX+ahY=kgX'+ahY'=c_2,
\]

and primitive determinant

\[
XY'-X'Y=-c_2s.
\]

The exact physical four-endpoint sign is

\[
\mu(E)\mu(E')\mu(n)\mu(n')
=\lambda(M)\lambda(M+c_2s),\qquad M:=XY'=\frac{En'}{gh}.
\]

The natural unsaved scale on one target-gcd state is

\[
\mathfrak S_{d,e}\asymp \frac{Y^2}{d^2eK}=\frac Ke T^2,
\qquad T\asymp \frac{Y}{dK}.
\]

The hard primitive determinant parameter s is macroscopic after Route331's thin-determinant deletion; all same-side and cross gcds may be confined to fixed-log size after the certified incidence cleanups.

G708 defines

\[
P:=akgh,\qquad C_-:=c_2-Ps,\qquad C_+:=c_2+Ps,
\]

and a common discriminant root

\[
z=kgX-ahY'
\]

with

\[
C_- -z=2ahY',\quad C_-+z=2kgX,
\]

\[
C_+ -z=2ahY,\quad C_++z=2kgX'.
\]

Hence

\[
(c_2-Ps)^2-4PM=z^2
\]

and

\[
\lambda(M)\lambda(M+c_2s)
=
\lambda(C_--z)\lambda(C_-+z)\lambda(C_+-z)\lambda(C_++z).
\]

Classification: hostile-certified/frozen input plus exact algebra rechecked below.

---

## T02 — new exact reflection-autocorrelation compression

Set

\[
\boxed{\mathcal T:=2c_2}
\]

and define the fixed-target Liouville reflection sequence

\[
\boxed{R_{\mathcal T}(x):=\lambda(x)\lambda(\mathcal T-x)}
\]

for the positive physical arguments in the packet. Put

\[
\boxed{x:=C_- -z},\qquad \boxed{H:=2Ps}.
\]

Then the four G708 arguments become exactly

\[
C_- -z=x,
\]

\[
C_+ -z=x+H,
\]

\[
C_+ +z=\mathcal T-x,
\]

\[
C_- +z=\mathcal T-x-H.
\]

Therefore

\[
\boxed{
\lambda(M)\lambda(M+c_2s)
=R_{\mathcal T}(x)R_{\mathcal T}(x+2Ps).
}
\tag{729.1}
\]

Equivalently, since Liouville is completely multiplicative,

\[
R_{\mathcal T}(x)=\lambda\bigl(x(\mathcal T-x)\bigr).
\]

Thus the common-discriminant four-Liouville packet is not merely “two linked reflection pairs”: it is the ordinary additive autocorrelation of one fixed-target reflection sequence.

This is an exact sign identity. No positive norm, Cauchy step, target average, or theorem is used.

Classification: **proved_lemma / new structural compression**.

---

## T03 — the common root lattice turns s into the literal autocorrelation shift

Parameterize the fixed target line independently of `s` by

\[
X_t=X_0+ah\,t,\qquad Y_t=Y_0-kg\,t,
\qquad kgX_t+ahY_t=c_2.
\]

One unit step changes the G708 root coordinate by exactly

\[
\boxed{z\mapsto z+2akgh=z+2P.}
\tag{729.2}
\]

Define the `s`-independent root-lattice coordinate

\[
x_t:=2ahY_t=x_0-2Pt.
\]

Then

\[
2c_2-x_t=2kgX_t
\]

and complete multiplicativity gives

\[
R_{2c_2}(x_t)
=\lambda(2ahY_t)\lambda(2kgX_t)
=\lambda(P)\lambda(X_t)\lambda(Y_t).
\]

The determinant pair consists of the two target-line points `t` and `t+s`. Therefore, with

\[
\boxed{B(t):=R_{2c_2}(x_0-2Pt),}
\]

the fixed factor `lambda(P)` squares out and the arithmetic sign is exactly

\[
\boxed{B(t)B(t+s).}
\tag{729.3}
\]

Reversing the fibre orientation replaces `s` by `-s`.

This is a Toeplitz/autocorrelation coordinate. The physical Fourier-overlap/localizer/root-number coefficient remains a weight `K_phys(t,s)` and is not discarded.

`CHECKER.py` verifies (729.1)--(729.3), the discriminant identities, and the root step on a large finite family. The finite check is diagnostic only; the proof is the algebra above.

Classification: **proved_lemma / new theorem-facing coordinate**.

---

## T04 — exact no-free-lunch for root/shift density alone

Equation (729.3) identifies a precise limitation of “average over the common root” arguments.

If the arithmetic nature of B is forgotten and only the existence of many t- and s-values is used, no cancellation follows. Indeed the same geometry is valid for an arbitrary bounded sequence `b(t)`, and the constant sequence `b(t)=1` saturates every positive overlap count. With translation-invariant triangular weights the full autocorrelation sum is a Fejer/Parseval energy; with the actual physical weight it is still false that the number of root or shift states alone forces cancellation.

This does **not** claim that the true Liouville sequence has no cancellation. It proves only that a successful argument must use at least one of:

1. arithmetic of `R_T` / the original Liouville factors;
2. a genuinely signed outer physical coefficient before it is destroyed by a norm;
3. a theorem controlling the weighted autocorrelation family itself.

In particular, the square-discriminant selector is not a probabilistic sparse event. G708 already proved it is exactly the one-count encoding of the original populated determinant tuples.

Classification: **proved architecture no-go**, not an impossibility theorem for H4.

---

## T05 — entropy decrement cannot be transplanted to the compressed sequence for free

The reflection sequence is target-dependent and nonmultiplicative. For a prime p and positive `pn<T`, because all values are ±1,

\[
\frac{R_{\mathcal T}(pn)}{R_{\mathcal T}(n)}
=R_{\mathcal T}(pn)R_{\mathcal T}(n)
=-\lambda(\mathcal T-pn)\lambda(\mathcal T-n).
\tag{729.4}
\]

Thus multiplication of the input by a small prime does not produce a local prime phase. It produces another hard two-Liouville affine correlation. Trying to run Tao's entropy-decrement mechanism directly on `B(t)` therefore reintroduces the missing arithmetic correlation at the first multiplicativity step.

This is distinct from Tao's theorem for the original Liouville function, whose entropy decrement exploits multiplicativity of the input multiplicative functions and fixed affine data. G729 does not assert that entropy decrement can never be adapted with new ideas; it rules out treating `R_T` as if it were a new multiplicative sequence.

`CHECKER.py` verifies (729.4) and gives an explicit direct nonmultiplicativity witness.

Classification: **proved algebraic no-go for the naive compressed-sequence entropy step**.

---

## T06 — expanding back to lambda explains the MRT/Menon mismatch exactly

Expanding the autocorrelation gives

\[
R_{\mathcal T}(x)R_{\mathcal T}(x+H)
=
\lambda(x)\lambda(x+H)
\lambda(\mathcal T-x-H)\lambda(\mathcal T-x).
\tag{729.5}
\]

On the primitive t-coordinate the same sign is

\[
\lambda(X_t)\lambda(X_{t+s})
\lambda(Y_t)\lambda(Y_{t+s}),
\tag{729.6}
\]

up to fixed completely multiplicative coefficient factors that square out in the four-fold product.

Two natural attempts now have exact failures.

### Attempt A: apply k=2 averaged Chowla to B

This would require B itself to be a multiplicative sequence (or to fit the theorem's distinguished multiplicative slot). T05 shows it is not.

### Attempt B: keep the four lambda factors

MRT/Menon average independent additive shifts over a complete shift box. Here one scalar s drives two linked endpoint shifts with different physical dilations. Restricting an absolute-value theorem on an ambient independent shift box to this one-dimensional linked line gives no density gain. In the affine MRT formulation, the coefficient parameter A must cover the actual physical affine slopes; the printed estimate pays `A^2`. The H4 slopes include macroscopic factors, so this is a polynomial loss, not a fixed logarithmic loss.

Therefore the common-discriminant coordinate does not create a literal MRT/Menon theorem attachment. It makes the mismatch easier to state: the desired theorem is averaged Chowla for the **derived reflection sequence on a moving macroscopic lattice**, not ordinary averaged Chowla for lambda on a complete shift box.

Classification: source-interface no-go; no external theorem used positively.

---

## T07 — primary source audit

No external theorem is used positively to prove a fixed-log H4 estimate. The new identities T02--T05 are elementary and exact. The following primary sources were read directly to test attachments.

### T07.1 Menon 2026

Siddarth Menon, *Improved Bounds for Multiplicative Functions in Almost All Short Intervals*, arXiv:2607.15574v1. Local author TeX:

`outputs/G690/sources/menon_src/MAIN.tex`

SHA-256:

`8ad390a70b1c2a64a9363e46517538bfef56d4a95e179d4fa39a02c87ae6ae4b`.

Theorem `thm:improved_avg_chowla` states for `X>=H>=10`

\[
\frac1{H^{k-1}}\sum_{h_2,\dots,h_k\le H}
\left|\frac1X\sum_{n\le X}\lambda(n)\lambda(n+h_2)\cdots\lambda(n+h_k)\right|
\]

\[
\ll k\left(\frac{\log\log H}{\log H}+\frac{(\log\log X)^2}{\log X}\right).
\]

This has enough numerical logarithmic strength in a perfect complete-shift match, but it does not accept the target-dependent sequence B or the moving root progression. The paper itself says the method essentially reaches its `1/log H` threshold.

### T07.2 Matomaki--Radziwill--Tao 2015

Primary author TeX:

`outputs/G112/sources/mrt_chowla/Chowla.tex`

SHA-256:

`b2149e24446e3dc653bb646b25d44e2c7c955fd8b3ba1a9b720fa9166ca95c6e`.

Theorem `elliott-thm` allows affine coefficients `a_j<=A` and intercepts `b_j<=AX`, with only one multiplicative slot required, but the estimate has an explicit `A^2` factor and averages independent additive shifts. Neither pair compression nor the four-factor expansion removes the G729 mismatch described in T06.

### T07.3 Tao--Teravainen 2026

Primary TeX:

`outputs/G690/sources/tao_teravainen_2512.01739v2_main.tex`

SHA-256:

`66eb00d6506974a42db872c26f6e4673eed0a4d5ab68b552c86a38d2f1bc3292`.

Theorem `thm:correlation` is a natural two-point multiplicative correlation theorem outside a small exceptional set of scales, with the progression modulus and shifts restricted to a small power of its logarithmic parameter. Its displayed affine Liouville consequence has polylogarithmic affine data. G729 has a fixed adversarial Goldbach scale and a moving macroscopic root-lattice step, so no direct attachment exists.

### T07.4 Mangerel fixed-target reflection

Alexander P. Mangerel, *On a Goldbach-type problem for the Liouville function*. Local primary TeX:

`outputs/G690/sources/mangerel_src/LGConjV5.tex`

SHA-256:

`08663fe3ad83b624608c6dd49485baa17db67356114e3024ea5e9d9f242a5ef5`.

The main theorem proves only

\[
\left|\sum_{n<N}\lambda(n)\lambda(N-n)\right|<N-1
\]

for all sufficiently large N. The paper explicitly discusses the stronger desired form `N-g(N)`. Strict non-extremality on the full reflection interval gives no fixed negative power of log and no control on a prescribed macroscopic root progression.

### T07.5 Teravainen 2024 — polynomial Liouville / 99% Elliott

Joni Teravainen, *On the Liouville function at polynomial arguments*, Amer. J. Math. 146 (2024), arXiv:2010.07924; published primary PDF directly inspected via the American Journal of Mathematics preprint server.

Theorem 2.6 gives a 99%-Elliott bound for fixed affine forms, with the non-extremality constant `delta` explicitly depending on the affine coefficients `a_i,h_i` and the root-of-unity order q. Section 5 states that these affine parameters are regarded as fixed and constants may depend on them. Corollary 2.7 gives positive lower density for values of multiplicative functions at a fixed polynomial factoring over Q.

Conceptually,

\[
R_{\mathcal T}(x)=\lambda(x(\mathcal T-x))
\]

is exactly a reducible quadratic polynomial value. But here `mathcal T=2c_2` grows with the fixed adversarial Goldbach target, and the physical sample length/root lattice is of the same target scale. A theorem whose constants and asymptotic threshold may depend on the fixed polynomial does not yield a uniform estimate at `x~mathcal T`, and certainly not the required fixed negative power of `log N` on the sparse root lattice.

The paper's own entropy-decrement Lemma 5.1 likewise fixes all affine coefficients before the asymptotic limit. Therefore this is a useful conceptual near-match, not a G729 estimate.

Classification of T07: **literature-interface audit / no positive H4 theorem insertion**.

---

## T08 — why pretentious decomposition across outer states does not yet close the packet

Liouville is uniformly nonpretentious in the theorem interfaces above, but the compressed sequence B is not multiplicative. Applying pretentious distance to the original four lambda factors returns to the growing affine coefficients and linked-shift family of T06.

One may average the final theorem over all physical outer states; that is genuinely weaker than pointwise control of every sparse progression. However, the complete `(outer,t,s)` count already equals the natural mean-square scale. There is no latent density gain merely from calling those states an average. A future theorem may exploit retained kappa/root-number/Mobius signs across those states, but G729 found no current source theorem whose hypotheses preserve those signs while controlling the reflection autocorrelation.

Classification: exact normalization / current-method no-go; no impossibility theorem.

---

## T09 — sharpened successor theorem

For one cleaned hard physical state omega, define

\[
\mathcal T_\omega:=2c_{2,\omega},\qquad
P_\omega:=a_\omega k_\omega g_\omega h_\omega,
\]

choose the exact legal root residue `x_{0,omega}`, and put

\[
\boxed{
B_\omega(t):=
\lambda(x_{0,\omega}-2P_\omega t)
\lambda(\mathcal T_\omega-x_{0,\omega}+2P_\omega t).
}
\tag{729.7}
\]

The exact hard arithmetic sign is `B_omega(t)B_omega(t+s)`. Let `K_omega(t,s)` denote the actual inherited Fourier-overlap/localizer/kappa/root-number/one-count coefficient, with every certified selector retained.

A sufficient new theorem is not pointwise Chowla on each sparse progression. It is the aggregate weighted reflection-autocorrelation estimate: for some fixed `delta>0`,

\[
\boxed{
\sum_{\omega\in\Omega_{\rm H4}(d,e)}
\sum_{t,s\ne0}
B_\omega(t)B_\omega(t+s)\mathcal K_\omega(t,s)
\ll
\mathfrak S_{d,e}(\log N)^{-\delta},
}
\tag{729.8}
\]

with the already-certified thin determinant/gcd/ratio pieces removed and the fixed-log restoration budget reserved. An even weaker formulation may sum (729.8) over the hard `(d,e)` states before taking the final absolute value, if the actual parent architecture retains those outer signs.

This theorem is strictly more specialized than generic four-point Chowla and avoids requiring control of every individual Route345 sparse progression. But it is also genuinely stronger than current averaged Chowla: its base sequence is the target-dependent fixed-reflection sequence restricted to a moving macroscopic root lattice.

Status: **OPEN successor theorem**.

---

## T10 — finite diagnostics

`outputs/G729/CHECKER.py` is stdlib-only. Final clean run:

```text
PASS common-discriminant reflection-autocorrelation cases=124848
PASS root-lattice Toeplitz step cases=62208
PASS reflection multiplicative-ratio identity cases=5391
NONMULTIPLICATIVE witness T,p,n,R(pn),R(p)R(n)= (20, 2, 1, 1, -1)
```

The initial exhaustive checker was unnecessarily slow and hit the tool timeout before producing output; it was replaced by an algebraically identical bounded/sieved diagnostic. No mathematical conclusion relies on finite computation.

---

## T11 — claim ledger

| Claim | Status |
|---|---|
| Route345 primitive two-Liouville packet | hostile-certified input |
| G708 common square-discriminant factor switch | frozen one-child structural input, independently algebra-checked |
| reflection-autocorrelation identity (729.1) | **proved_lemma / new** |
| root-lattice shift normalization (729.2)--(729.3) | **proved_lemma / new** |
| root/shift count alone forces cancellation | **NO; exact architecture no-go** |
| compressed reflection sequence is multiplicative | **NO; refuted algebraically** |
| naive entropy decrement on B closes H4 | **NO black-box attachment** |
| Menon/MRT complete averaged Chowla closes G729 | **NO: linked line / moving lattice / coefficient mismatch** |
| TT 2026 closes G729 | **NO: small data + exceptional-scale mismatch** |
| Mangerel fixed reflection gives fixed log | **NO: strict non-extremality only** |
| Teravainen polynomial Liouville is uniform in growing target polynomial | **NO: delta/threshold depend on fixed affine data** |
| aggregate reflection-autocorrelation theorem (729.8) | **OPEN** |
| whole H4 | **OPEN** |
| binary Goldbach | **OPEN** |

No whole-route closure is claimed.

---

## T12 — parent-facing conclusion

G729's clean advance is the exact compression

\[
\boxed{
\lambda(M)\lambda(M+c_2s)
=R_{2c_2}(x)R_{2c_2}(x+2akghs),
\qquad R_T(x)=\lambda(x)\lambda(T-x),
}
\]

and, after dividing by the exact common-root step `2akgh`, the sign is simply

\[
\boxed{B(t)B(t+s).}
\]

This removes the appearance of a four-independent-factor problem: the H4 common-discriminant survivor is an autocorrelation of a single fixed-target reflection sequence on a moving macroscopic lattice.

The same compression also explains why standard tools do not close it. The new base sequence is nonmultiplicative, so entropy decrement/pretentiousness cannot be transplanted for free; expanding it back to lambda returns the linked growing-affine four-factor family; complete averaged Chowla does not preserve the moving root selector; fixed-polynomial 99%-Elliott is not uniform in the adversarial target polynomial.

The next honest target is therefore (729.8), preferably attacked using arithmetic cancellation across the complete physical outer family before any extra positive norm.

**H4 remains OPEN. Goldbach remains OPEN.**





